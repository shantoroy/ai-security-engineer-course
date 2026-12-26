"""Video 1.5, principle 2: permissions live in code, not in the prompt.

The model may ask for any record it likes. This function decides.
"""
from dataclasses import dataclass


@dataclass
class Session:
    user: str


class PermissionDenied(Exception):
    pass


# Made-up data standing in for your database and permission system.
RECORDS = {"rec-1": "Old draft", "rec-2": "Payroll"}
MAY_DELETE = {("sam", "rec-1")}
APPROVED = set()
AUDIT = []


def can(user, action, record_id):
    return action == "delete" and (user, record_id) in MAY_DELETE


def approved(user, record_id):
    return (user, record_id) in APPROVED


def request_approval(record_id):
    return f"waiting for a person to approve deleting {record_id}"


def delete_record(record_id: str, session: Session):
    user = session.user        # not from the model

    if not can(user, "delete", record_id):
        raise PermissionDenied()

    if not approved(user, record_id):
        return request_approval(record_id)

    del RECORDS[record_id]
    AUDIT.append((user, "delete", record_id))
    return f"deleted {record_id}"


if __name__ == "__main__":
    sam = Session(user="sam")

    try:
        delete_record("rec-2", sam)
    except PermissionDenied:
        print("rec-2: refused, Sam has no permission")
    assert "rec-2" in RECORDS

    print("rec-1:", delete_record("rec-1", sam))
    assert "rec-1" in RECORDS

    APPROVED.add(("sam", "rec-1"))      # a person says yes
    print("rec-1:", delete_record("rec-1", sam))
    assert "rec-1" not in RECORDS
    print("audit log:", AUDIT)
