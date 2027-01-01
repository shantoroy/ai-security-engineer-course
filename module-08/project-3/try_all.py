"""The whole guard in one go.  Run: python try_all.py   (it needs no server and no model)"""
from auth import A, B, bearer, guard, mint

good = mint(B)
text, mark = good.split(".")
rows = [("finance token  at finance", bearer(good)),
        ("docs token     at finance", bearer(mint(A))),
        ("no token       at finance", {}),
        ("old token      at finance", bearer(mint(B, seconds=-1))),
        ("changed token  at finance", bearer(f"{text}.{'0' if mark[0] != '0' else '1'}{mark[1:]}")),
        ("finance token  from http://evil.test", {**bearer(good), "Origin": "http://evil.test"}),
        ("finance token  from http://localhost:3000", {**bearer(good), "Origin": "http://localhost:3000"})]
for name, headers in rows:
    print(f"{name:42}", guard(headers, me=B))
