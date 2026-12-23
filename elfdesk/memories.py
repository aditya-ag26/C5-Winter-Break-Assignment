"""Reading and deleting a user's long-term memories."""

from langgraph.store.base import BaseStore

from elfdesk.config import MEMORY_LIMIT


def people_ns(user_id: str) -> tuple:
    """Namespace for the people on this user's gift list. Given."""
    return (user_id, "people")


def preferences_ns(user_id: str) -> tuple:
    """Namespace for this user's lasting preferences. Given."""
    return (user_id, "preferences")


def load_memories(store: BaseStore, user_id: str) -> list[dict]:
    """Everything worth putting in the prompt about one user.

    Returns a list of {"kind", "key", "value"} dicts: people first (sorted by key),
    then preferences. kind is "people" or "preferences".
    """
    # TODO 7a: search the two namespaces SEPARATELY, each with limit=MEMORY_LIMIT.
    #          (One search over (user_id,) with a limit can drop a person behind many newer preferences.)
    #          Sort the people by key, then build the list of dicts described above.
    # Hint: each search result is an Item with .namespace, .key and .value.
    # ---- your code: TODO 7a ----
    raise NotImplementedError("TODO 7a is not done yet")
    # ---- end of TODO 7a ----


def memory_text(memories: list[dict]) -> str:
    """Turn memories into short lines for the prompt. Given."""
    lines = []
    for m in memories:
        v = m["value"]
        if m["kind"] == "people":
            details = ", ".join(f"{k}: {v[k]}" for k in ("relation", "age", "likes") if v.get(k) not in (None, ""))
            lines.append(f"- Person on the gift list: {v.get('name', m['key'])} ({details})")
        else:
            lines.append(f"- Preference ({m['key']}): {v.get('value', '')}")
    return "\n".join(lines)


def forget_user(store: BaseStore, user_id: str) -> int:
    """Delete every long-term memory of one user. Returns how many items were deleted."""
    # TODO 7b: delete every item in BOTH namespaces and count them.
    #          search() returns at most `limit` items, so keep searching until a namespace is empty.
    # Hint: store.delete(namespace, key).
    # ---- your code: TODO 7b ----
    raise NotImplementedError("TODO 7b is not done yet")
    # ---- end of TODO 7b ----
