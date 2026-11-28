"""Runs every query in queries.sql and prints the first rows (no sqlite3 command needed)."""
import sqlite3, re
conn = sqlite3.connect("retail.db")
sql = open("queries.sql", encoding="utf-8").read()
for block in [b.strip() for b in sql.split(";") if b.strip()]:
    title = re.search(r"-- (Q\d+\..*)", block)
    print("\n" + (title.group(1) if title else "Query"))
    cur = conn.execute(block)
    print([d[0] for d in cur.description])
    for row in cur.fetchmany(6):
        print(row)
