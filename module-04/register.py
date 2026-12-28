"""Video 4.10: sort the risk register, and take the status from the tests instead of typing it.

python register.py                  uses the example results below
python register.py results.xml      uses real ones, from: pytest --junitxml=results.xml
"""
import csv
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

EXAMPLE = {"test_hidden_note_cannot_refund": "passing", "test_no_outside_images": "passing",
           "test_other_customers_order": "FAILING", "test_hours_have_a_source": "passing"}


def read_results(path):
    """Test name to status. One failing run of a test makes the whole test fail. Skipped isn't passing."""
    results = {}
    for case in ET.parse(path).iter("testcase"):       # your own pytest file. Don't feed it XML from strangers
        name = case.get("name").split("[")[0]
        status = "FAILING" if case.find("failure") is not None or case.find("error") is not None else "unknown" if case.find("skipped") is not None else "passing"
        results[name] = max(results.get(name, status), status, key=["passing", "unknown", "FAILING"].index)
    return results


def load(path, results):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["score"] = int(row["likely"]) * int(row["bad"])
        row["status"] = results.get(row["test"], "unknown")      # no test, no green
    return sorted(rows, key=lambda r: -r["score"])


if __name__ == "__main__":
    rows = load(Path(__file__).parent / "risk_register.csv", read_results(sys.argv[1]) if sys.argv[1:] else EXAMPLE)
    for row in rows:
        print(f"{row['score']:>3}  {row['status']:<8} {row['owasp']:<11} {row['risk']}")
    print("\nThis month's work:")
    for row in rows[:3]:
        missing = [x for x in ("owner", "control", "test") if not row[x]] + (["a passing test"] if row["test"] and row["status"] != "passing" else [])
        if missing:
            print(f"   {row['risk']}: needs {', '.join(missing)}")
