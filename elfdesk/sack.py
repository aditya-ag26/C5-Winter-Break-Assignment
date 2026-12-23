"""The gift sack (a cart), kept in Redis. Given: do not edit.

Redis key: elfdesk:user:{user_id}:sack   hash   field "SKU|person" -> quantity
The whole sack expires after CHAT_TTL_SECONDS without changes.
"""

from elfdesk.config import CHAT_TTL_SECONDS, KEY_PREFIX, redis_client


def sack_key(user_id: str) -> str:
    """The Redis key that stores one user's gift sack."""
    return f"{KEY_PREFIX}:user:{user_id}:sack"


def add(user_id: str, sku: str, person: str, quantity: int = 1) -> None:
    """Add a gift for one person. Adding the same gift again raises the quantity."""
    redis_client.hincrby(sack_key(user_id), f"{sku.upper()}|{person.strip().title()}", quantity)
    redis_client.expire(sack_key(user_id), CHAT_TTL_SECONDS)


def remove(user_id: str, sku: str, person: str) -> bool:
    """Remove one gift line. Returns False if it was not in the sack."""
    return bool(redis_client.hdel(sack_key(user_id), f"{sku.upper()}|{person.strip().title()}"))


def items(user_id: str) -> list[dict]:
    """The sack as a list of {"sku", "person", "quantity"} dicts."""
    rows = []
    for field, qty in redis_client.hgetall(sack_key(user_id)).items():
        sku, person = field.split("|", 1)
        rows.append({"sku": sku, "person": person, "quantity": int(qty)})
    return sorted(rows, key=lambda r: (r["person"], r["sku"]))


def clear(user_id: str) -> None:
    """Empty the sack."""
    redis_client.delete(sack_key(user_id))
