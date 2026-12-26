"""Video 1.1: a parameterized query keeps code and data in separate lanes."""
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, surname TEXT)")
db.execute("INSERT INTO customers (surname) VALUES ('Rivera')")


def table_exists(name):
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (name,)).fetchone() is not None


def find_customer(surname):
    # 1. the shape is fixed first
    sql = "SELECT * FROM customers WHERE surname = ?"
    # 2. the input is bound later, as a value
    return db.execute(sql, (surname,)).fetchall()


attack = "x'; DROP TABLE customers; --"

print("Normal search:", find_customer("Rivera"))
print("Attack search:", find_customer(attack), "(it is just a strange surname)")

# 3. and a test can prove it
assert table_exists("customers")
print("The customers table is still there.")
