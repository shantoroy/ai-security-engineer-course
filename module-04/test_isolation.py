"""Video 4.8: two test companies, one secret. Run it on every release.  Run: pytest test_isolation.py"""
from search import ROWS, Session, risky, safe

A, B = Session("A", {"staff"}), Session("B", {"sales"})
SECRET = ROWS[0]                                     # belongs to company B


def test_company_a_never_gets_company_b_rows():
    found = safe(A, SECRET["vector"], top_k=len(ROWS))
    assert found
    assert not [t for t in found if t.startswith("B's")]


def test_company_b_can_still_find_its_own():
    assert safe(B, SECRET["vector"])[0] == SECRET["text"]


def test_groups_count_inside_one_company():
    assert "A's severance offers" not in safe(A, (0.79, 0.21), top_k=len(ROWS))


def test_no_groups_means_no_rows():
    assert safe(Session("A", set()), SECRET["vector"]) == []


def test_filtering_afterwards_also_loses_good_results():
    assert risky(A, SECRET["vector"]) == []
    assert "A's contract terms: 30 days notice" in safe(A, SECRET["vector"])
