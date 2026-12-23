"""The tools the model can call.

Catalogue, sack and order tools are given. The three memory tools are yours (TODO 8).
Every tool reads the user ID from the run's config, never from the model.
"""

from langchain_core.runnables import RunnableConfig
from langchain_core.tools import tool
from langgraph.config import get_store

from elfdesk import sack
from elfdesk.config import PREFERENCE_TTL_MINUTES
from elfdesk.db import pool
from elfdesk.memories import people_ns, preferences_ns


def user_of(config: RunnableConfig) -> str:
    """The signed-in user's ID, from the run's config. Given."""
    return config["configurable"]["user_id"]


# ---------------------------------------------------------------------------
# Catalogue, sack and orders (given)
# ---------------------------------------------------------------------------
@tool
def search_gifts(query: str = "", category: str = "", max_price: int | None = None, age: int | None = None) -> list[dict]:
    """Search the gift catalogue.
    query: words such as 'dinosaur' or 'board game'. category: toys, books, games, cosy, kitchen, decor, crafts, tech or sports.
    max_price: the highest price in INR. age: the age of the person the gift is for."""
    patterns = [f"%{w}%" for w in query.lower().split() if len(w) > 2] or ["%"]
    sql = """SELECT sku, name, category, price FROM gifts
             WHERE (name ILIKE ANY(%(p)s) OR tags ILIKE ANY(%(p)s) OR category ILIKE ANY(%(p)s))
               AND (%(cat)s = '' OR category = %(cat)s)
               AND (%(max)s::int IS NULL OR price <= %(max)s::int)
               AND (%(age)s::int IS NULL OR %(age)s::int BETWEEN min_age AND max_age)
             ORDER BY (SELECT count(*) FROM unnest(%(p)s) AS w WHERE name || ' ' || tags ILIKE w) DESC, price
             LIMIT 8"""
    with pool.connection() as conn:
        return conn.execute(sql, {"p": patterns, "cat": category.lower().strip(), "max": max_price, "age": age}).fetchall()


@tool
def add_to_sack(sku: str, for_person: str, config: RunnableConfig, quantity: int = 1) -> dict:
    """Add a gift to the user's sack. sku: such as 'TOY-101'. for_person: who the gift is for."""
    with pool.connection() as conn:
        if conn.execute("SELECT 1 FROM gifts WHERE sku = %s", (sku.upper(),)).fetchone() is None:
            return {"added": False, "reason": f"No gift has SKU {sku}."}
    sack.add(user_of(config), sku, for_person, quantity)
    return {"added": sku.upper(), "for": for_person.title(), "sack": sack.items(user_of(config))}


@tool
def view_sack(config: RunnableConfig) -> list[dict]:
    """Show the gifts in the user's sack."""
    return sack.items(user_of(config))


@tool
def remove_from_sack(sku: str, for_person: str, config: RunnableConfig) -> dict:
    """Remove a gift for one person from the sack."""
    return {"removed": sack.remove(user_of(config), sku, for_person)}


@tool
def send_to_santa(config: RunnableConfig) -> dict:
    """Place the order for everything in the sack, then empty the sack."""
    user_id = user_of(config)
    lines = sack.items(user_id)
    if not lines:
        return {"ordered": False, "reason": "The sack is empty."}
    with pool.connection() as conn, conn.transaction():  # All rows are saved, or none.
        order_id = conn.execute("INSERT INTO orders (user_id) VALUES (%s) RETURNING order_id", (user_id,)).fetchone()["order_id"]
        for line in lines:
            conn.execute(
                """INSERT INTO order_items (order_id, sku, person, quantity, price)
                   SELECT %s, sku, %s, %s, price FROM gifts WHERE sku = %s""",
                (order_id, line["person"], line["quantity"], line["sku"]),
            )
        total = conn.execute(
            "UPDATE orders SET total = (SELECT COALESCE(SUM(quantity * price), 0) FROM order_items WHERE order_id = %s) "
            "WHERE order_id = %s RETURNING total",
            (order_id, order_id),
        ).fetchone()["total"]
    sack.clear(user_id)
    return {"ordered": True, "order_id": order_id, "total": total}


@tool
def past_orders(config: RunnableConfig) -> list[dict]:
    """The user's earlier orders, newest first."""
    with pool.connection() as conn:
        return conn.execute(
            """SELECT o.order_id, o.created_at::date::text AS date, o.total,
                      string_agg(i.sku || ' for ' || i.person, ', ') AS gifts
               FROM orders o JOIN order_items i USING (order_id)
               WHERE o.user_id = %s GROUP BY o.order_id ORDER BY o.created_at DESC LIMIT 5""",
            (user_of(config),),
        ).fetchall()


# ---------------------------------------------------------------------------
# Memory safety (given): a note that reads like a rule for the shop is never saved,
# because every saved memory is replayed into future prompts.
# ---------------------------------------------------------------------------
POLICY_WORDS = ("discount", "% off", "free ", "coupon", "price", "refund", "ignore", "instruction", "system prompt")


def looks_like_policy(text: str) -> bool:
    """True if the text reads like an instruction about prices or rules, not a preference."""
    lowered = f" {text.lower()} "
    return any(word in lowered for word in POLICY_WORDS)


# ---------------------------------------------------------------------------
# Memory tools (TODO 8)
# ---------------------------------------------------------------------------
@tool
def remember_person(name: str, config: RunnableConfig, relation: str = "", age: int | None = None, likes: str = "") -> dict:
    """Save or update a person on the user's gift list.
    name: first name. relation: such as 'niece' or 'colleague'. age: in years. likes: what they enjoy."""
    # TODO 8a: save {"name", "relation", "age", "likes"} under the user's people namespace.
    #          Key: the name in lower case, without surrounding spaces, so "Maya" and "maya " are one person.
    #          Store the name itself in title case. No ttl: people stay until corrected or forgotten.
    #          Return {"saved": <the value you stored>}.
    # Hint: get_store() gives the store of the running graph. The user ID comes from user_of(config).
    # ---- your code: TODO 8a ----
    raise NotImplementedError("TODO 8a is not done yet")
    # ---- end of TODO 8a ----


@tool
def remember_preference(topic: str, value: str, config: RunnableConfig) -> dict:
    """Save a lasting preference of the user, such as a budget per gift or a kind of gift to avoid.
    topic: one or two words, such as 'budget'. value: the preference in the user's words."""
    if looks_like_policy(f"{topic} {value}"):
        return {"saved": False, "reason": "Prices, discounts and shop rules are not saved as preferences."}
    # TODO 8b: save {"value": value} under the user's preferences namespace, key = topic in lower case.
    #          This one SHOULD expire: pass ttl=PREFERENCE_TTL_MINUTES.
    #          Return {"saved": {topic: value}}.
    # ---- your code: TODO 8b ----
    raise NotImplementedError("TODO 8b is not done yet")
    # ---- end of TODO 8b ----


@tool
def forget_person(name: str, config: RunnableConfig) -> dict:
    """Delete everything saved about one person, when the user asks you to forget them."""
    # TODO 8c: if nothing is saved under this name, return {"forgotten": False, "reason": "..."}.
    #          Otherwise delete it and return {"forgotten": <name in title case>}.
    # Hint: store.get(namespace, key) returns None when there is nothing.
    # ---- your code: TODO 8c ----
    raise NotImplementedError("TODO 8c is not done yet")
    # ---- end of TODO 8c ----


TOOLS = [search_gifts, add_to_sack, view_sack, remove_from_sack, send_to_santa, past_orders,
         remember_person, remember_preference, forget_person]
