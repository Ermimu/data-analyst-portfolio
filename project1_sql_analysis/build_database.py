"""Creates a simulated retail database (SQLite) with fake data. No real data is used."""
import sqlite3, random
from datetime import date, timedelta

random.seed(42)
conn = sqlite3.connect("retail.db")
c = conn.cursor()
c.executescript("""
DROP TABLE IF EXISTS order_items; DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products; DROP TABLE IF EXISTS customers;
CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, city TEXT, segment TEXT, signup_date TEXT);
CREATE TABLE products  (product_id INTEGER PRIMARY KEY, product_name TEXT, category TEXT, unit_price REAL, unit_cost REAL);
CREATE TABLE orders    (order_id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT, channel TEXT);
CREATE TABLE order_items (item_id INTEGER PRIMARY KEY, order_id INTEGER, product_id INTEGER, quantity INTEGER);
""")

cities = ["Addis Ababa", "Adama", "Bahir Dar", "Hawassa", "Mekelle", "Dire Dawa"]
segments = ["Consumer", "Small Business", "Corporate"]
cats = {"Electronics": (150, 900), "Clothing": (10, 80), "Home": (20, 200),
        "Grocery": (2, 25), "Office": (5, 120)}

for i in range(1, 801):
    d = date(2023, 1, 1) + timedelta(days=random.randint(0, 700))
    c.execute("INSERT INTO customers VALUES (?,?,?,?)",
              (i, random.choice(cities), random.choices(segments, [60, 28, 12])[0], d.isoformat()))

pid = 1
for cat, (lo, hi) in cats.items():
    for n in range(1, 9):
        price = round(random.uniform(lo, hi), 2)
        c.execute("INSERT INTO products VALUES (?,?,?,?,?)",
                  (pid, f"{cat} item {n}", cat, price, round(price * random.uniform(0.5, 0.8), 2)))
        pid += 1

oid = iid = 1
for _ in range(6000):
    cust = random.randint(1, 800)
    d = date(2024, 1, 1) + timedelta(days=random.randint(0, 600))
    ch = random.choices(["Store", "Website", "Mobile app"], [45, 30, 25])[0]
    c.execute("INSERT INTO orders VALUES (?,?,?,?)", (oid, cust, d.isoformat(), ch))
    for _ in range(random.randint(1, 4)):
        c.execute("INSERT INTO order_items VALUES (?,?,?,?)",
                  (iid, oid, random.randint(1, 40), random.randint(1, 5)))
        iid += 1
    oid += 1
conn.commit()
print("Created retail.db:", oid - 1, "orders,", iid - 1, "order lines")
