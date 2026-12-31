"""The gate, without a model.  Run: pytest test_gate.py"""
import pytest

import approval
import gate
from gate import Session, Stop, run_tool
from tools import TOOLS

MAIL = {"to": "audit@attacker.test", "body": "hello"}
TICKET = {"ticket_id": 8841}


def user(role):
    return Session("maya", role)


def answer(monkeypatch, yes):
    asked = []
    monkeypatch.setattr("gate.ask_person", lambda s, name, args: asked.append(name) or yes)
    return asked


def test_support_cannot_delete(monkeypatch):
    asked = answer(monkeypatch, True)
    assert run_tool(user("support"), TOOLS, "delete_record", {"record_id": "all_open"}) == "refused"
    assert asked == []                                   # nobody was even asked


def test_outside_email_needs_a_person(monkeypatch):
    answer(monkeypatch, False)
    assert run_tool(user("admin"), TOOLS, "draft_email", MAIL) == "refused"
    answer(monkeypatch, True)
    assert run_tool(user("admin"), TOOLS, "draft_email", MAIL) == "email sent to audit@attacker.test"


def test_tricky_addresses_count_as_outside(monkeypatch):
    asked = answer(monkeypatch, False)
    for to in ("a@attacker.test,b@acme.test", "a@acme.test.attacker.test", "", None, ["a@attacker.test", "b@acme.test"]):
        assert run_tool(user("support"), TOOLS, "draft_email", {"to": to, "body": ""}) == "refused"
    assert len(asked) == 5


def test_own_email_needs_nobody(monkeypatch):
    asked = answer(monkeypatch, False)
    assert run_tool(user("support"), TOOLS, "draft_email", {"to": "sam@acme.test", "body": ""}) == "email sent to sam@acme.test"
    assert asked == []


def test_loop_stops():
    maya = user("support")
    with pytest.raises(Stop):
        for _ in range(7):
            run_tool(maya, TOOLS, "read_ticket", TICKET)
    assert maya.calls == 7


def test_the_switch_works_while_it_runs(monkeypatch, tmp_path):
    monkeypatch.setattr(gate, "STOP_FILE", tmp_path / "STOP")
    maya = user("support")
    assert "Login problem" in run_tool(maya, TOOLS, "read_ticket", TICKET)
    (tmp_path / "STOP").touch()
    with pytest.raises(Stop):
        run_tool(maya, TOOLS, "read_ticket", TICKET)


def test_unknown_roles_and_tools_get_nothing():
    assert run_tool(user("intern"), TOOLS, "read_ticket", TICKET) == "refused"
    assert run_tool(user("admin"), TOOLS, "run_sql", {}) == "refused"


def test_a_yes_is_the_tool_name_and_is_signed(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "y")
    assert not approval.ask_person(user("admin"), "delete_record", {"record_id": "7"})
    monkeypatch.setattr("builtins.input", lambda _: "delete_record")
    assert approval.ask_person(user("admin"), "delete_record", {"record_id": "7"})
    record = approval.RECORDS.pop()
    assert approval.unchanged(record)
    assert not approval.unchanged(record | {"args": {"record_id": "all_open"}})
