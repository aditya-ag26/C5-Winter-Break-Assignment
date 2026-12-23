"""Create the tables, load the gift catalogue and the demo data. Given.

Run: python -m scripts.seed     (safe to run again)

Loads:
- Postgres: the gift catalogue, past orders for Holly and Ivy, and the order history of
            40 other shop customers (made the same way on every machine)
- Redis:    a gift sack for Holly
Long-term memories are loaded separately, after TODO 6: python -m scripts.seed_memories
"""

import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

from elfdesk import sack
from elfdesk.data import DEMO_ORDERS, DEMO_SACK, GIFTS
from elfdesk.db import pool

with pool.connection() as conn:
    schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
    for statement in schema.split(";"):  # One statement per call.
        if any(line.strip() and not line.strip().startswith("--") for line in statement.splitlines()):
            conn.execute(statement)

    with conn.transaction():
        for row in GIFTS:
            conn.execute(
                """INSERT INTO gifts (sku, name, category, price, min_age, max_age, tags)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)
                   ON CONFLICT (sku) DO UPDATE SET name = EXCLUDED.name, category = EXCLUDED.category,
                     price = EXCLUDED.price, min_age = EXCLUDED.min_age, max_age = EXCLUDED.max_age, tags = EXCLUDED.tags""",
                row,
            )

    # Past orders: only added once per demo user.
    for user_id, orders in DEMO_ORDERS.items():
        if conn.execute("SELECT 1 FROM orders WHERE user_id = %s", (user_id,)).fetchone():
            continue
        with conn.transaction():
            for lines in orders:
                order_id = conn.execute(
                    "INSERT INTO orders (user_id) VALUES (%s) RETURNING order_id", (user_id,)).fetchone()["order_id"]
                for sku, person, qty in lines:
                    conn.execute("""INSERT INTO order_items (order_id, sku, person, quantity, price)
                                    SELECT %s, sku, %s, %s, price FROM gifts WHERE sku = %s""",
                                 (order_id, person, qty, sku))
                conn.execute("""UPDATE orders SET total = (SELECT SUM(quantity * price) FROM order_items
                                WHERE order_id = %s) WHERE order_id = %s""", (order_id, order_id))

    # Order history of 40 other customers, so the orders table looks like a real shop's.
    # A fixed random seed makes the same rows on every machine.
    if not conn.execute("SELECT 1 FROM orders WHERE user_id = 'customer_001'").fetchone():
        rng = random.Random(2026)
        names = ["Aanya", "Rohan", "Meera", "Kabir", "Isha", "Arjun", "Zoya", "Dev", "Tara", "Vihaan", "Anika", "Neel"]
        now = datetime.now(timezone.utc)
        with conn.transaction():
            for c in range(1, 41):
                for _ in range(rng.randint(2, 8)):
                    when = now - timedelta(days=rng.randint(1, 90), minutes=rng.randint(0, 1440))
                    order_id = conn.execute("INSERT INTO orders (user_id, created_at) VALUES (%s, %s) RETURNING order_id",
                                            (f"customer_{c:03d}", when)).fetchone()["order_id"]
                    for gift in rng.sample(GIFTS, rng.randint(1, 4)):
                        conn.execute("INSERT INTO order_items (order_id, sku, person, quantity, price) VALUES (%s, %s, %s, %s, %s)",
                                     (order_id, gift[0], rng.choice(names), rng.choice([1, 1, 1, 2]), gift[3]))
                    conn.execute("""UPDATE orders SET total = (SELECT SUM(quantity * price) FROM order_items
                                    WHERE order_id = %s) WHERE order_id = %s""", (order_id, order_id))

    gifts = conn.execute("SELECT count(*) AS n FROM gifts").fetchone()["n"]
    orders = conn.execute("SELECT count(*) AS n FROM orders WHERE user_id NOT LIKE 'user\\_test%%'").fetchone()["n"]
    n_lines = conn.execute("SELECT count(*) AS n FROM order_items").fetchone()["n"]

# The gift sack lives in Redis. Refilled on every run.
for user_id, lines in DEMO_SACK.items():
    sack.clear(user_id)
    for sku, person, qty in lines:
        sack.add(user_id, sku, person, qty)

print(f"Tables ready. Gifts: {gifts}. Orders: {orders} ({n_lines} lines). Holly's sack: {len(sack.items('user_holly'))} gifts.")
print("Demo sign-ins: noel@example.com (empty), holly@example.com (has history), ivy@example.com")
