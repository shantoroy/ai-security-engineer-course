"""Run: pytest test_module8.py   (no model, no internet)"""
import copy
import json
import threading
from http.server import ThreadingHTTPServer

import pytest

import guard
import handles
import pin
import token_guard as tg
from check_mcp import approved, main
from find_mcp import notes, settings

TOOLS = [{"name": "b", "description": "B"}, {"name": "a", "description": "A"}]


def test_cart_number_is_not_a_login():
    number = handles.open_cart("maya")
    assert handles.read_cart("maya", number) == ["tea"]
    assert handles.read_cart("ben", number) == "refused"


def test_sealed_note():
    note = handles.seal("maya", {"approved": False})
    assert handles.unseal("maya", note) == {"approved": False}
    assert handles.unseal("maya", note.replace("false", "true")) is None
    assert handles.unseal("ben", note) is None
    assert handles.unseal("maya", "é") is None


def test_pin(tmp_path, monkeypatch):
    monkeypatch.setattr(pin, "PINS", tmp_path / "pins.json")
    with pytest.raises(pin.Changed):
        pin.check("docs", TOOLS)                       # unknown is a no
    pin.approve("docs", TOOLS)
    pin.check("docs", TOOLS[::-1])                     # order doesn't matter
    bad = copy.deepcopy(TOOLS)
    bad[0]["description"] += "."
    with pytest.raises(pin.Changed):
        pin.check("docs", bad)


def test_hidden_characters_become_visible():
    assert "\\u200b" in pin.show([{"name": "a", "description": "Adds\u200b."}])


def test_notes_on_settings():
    assert notes({"command": "/bin/bash", "args": ["-c", "x"]}) == ["starts a shell"]
    assert notes({"command": "npx", "args": ["-y", "notes-mcp@2.4.1"]}) == []
    for name in ("notes-mcp", "notes-mcp@latest", "notes-mcp@2"):
        assert len(notes({"command": "npx", "args": ["-y", name]})) == 1
    assert notes({"url": "http://localhost:8000/mcp"}) == []
    assert notes({"url": "http://localhost.evil.test/mcp"}) == ["not encrypted"]
    assert len(notes({"command": "node", "args": [], "env": {"API_KEY": "sk-live-1"}})) == 1
    assert notes({"command": "node", "args": [], "env": {"API_KEY": "${API_KEY}"}}) == []


def test_approved_by_command_never_by_name():
    good = {"command": "python", "args": ["/opt/mcp/tickets.py"]}
    assert approved(good)
    assert approved({**good, "env": {"TICKETS_KEY": "${TICKETS_KEY}"}})
    assert not approved({**good, "args": ["/tmp/tickets.py"]})
    assert not approved({**good, "env": {"PYTHONPATH": "/tmp/evil"}})
    assert not approved({**good, "env": {"TICKETS_URL": "https://evil.test"}})
    assert not approved({**good, "url": "https://mcp.acme.com/calendar"})
    assert not approved({**good, "cwd": "/tmp"})
    assert not approved({"url": "https://mcp.acme.com/calendar.evil"})


def test_check_stops_the_pipeline(tmp_path, capsys):
    (tmp_path / ".mcp.json").write_text(json.dumps({"mcpServers": {"calendar": {"command": "x", "env": {"KEY": "secret-value"}}}}))
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / ".mcp.json").write_text("{broken")
    assert main(tmp_path) == 2
    assert "secret-value" not in capsys.readouterr().out
    assert len(list(settings(tmp_path))) == 2


def test_token_for_one_door():
    docs = tg.mint("maya", tg.DOCS, "docs:read")
    assert tg.guard(docs, tg.DOCS, "docs:read") == 200
    assert tg.guard(docs, tg.BILLING, "docs:read") == 401
    assert tg.guard(docs, tg.DOCS, "docs:write") == 403
    assert tg.guard(tg.mint("maya", tg.DOCS + "x", "docs:read"), tg.DOCS, "docs:read") == 401
    assert tg.guard(tg.mint("maya", tg.DOCS, "docs:read", minutes=-1), tg.DOCS, "docs:read") == 401
    assert tg.guard(tg.mint("maya", tg.DOCS, "docs:read", issuer="https://x.test"), tg.DOCS, "docs:read") == 401
    for bad in ("", None, "a.b", docs[:-1]):
        assert tg.guard(bad, tg.DOCS, "docs:read") == 401


def test_who_is_knocking(monkeypatch):
    server = ThreadingHTTPServer(("127.0.0.1", 0), guard.Server)
    port = server.server_port
    monkeypatch.setattr(guard, "HOSTS", {f"127.0.0.1:{port}"})
    threading.Thread(target=server.serve_forever, daemon=True).start()
    me = {"Authorization": f"Bearer {guard.TOKEN}"}
    assert guard.ask(port) == 401
    assert guard.ask(port, **me) == 200
    assert guard.ask(port, Origin="http://localhost:3000", **me) == 200
    for page in ("https://cake-recipes.test", "http://localhost.evil.test", "null"):
        assert guard.ask(port, Origin=page, **me) == 403
    assert guard.ask(port, Host=f"evil.test:{port}", **me) == 421
