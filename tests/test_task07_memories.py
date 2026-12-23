"""TODO 7: loading and deleting long-term memories (elfdesk/memories.py)."""

from langgraph.store.memory import InMemoryStore

from elfdesk.config import MEMORY_LIMIT
from elfdesk.memories import forget_user, load_memories, people_ns, preferences_ns


def filled_store(user: str) -> InMemoryStore:
    s = InMemoryStore()
    s.put(people_ns(user), "zara", {"name": "Zara", "age": 30})
    s.put(people_ns(user), "maya", {"name": "Maya", "age": 7})
    s.put(preferences_ns(user), "budget", {"value": "under 1500"})
    return s


def test_people_first_sorted_then_preferences():
    out = load_memories(filled_store("u1"), "u1")
    assert [(m["kind"], m["key"]) for m in out] == [("people", "maya"), ("people", "zara"), ("preferences", "budget")]
    assert out[0]["value"] == {"name": "Maya", "age": 7}


def test_a_person_is_never_dropped_behind_many_preferences():
    s = filled_store("u1")
    for i in range(MEMORY_LIMIT + 5):
        s.put(preferences_ns("u1"), f"pref_{i:02d}", {"value": f"note {i}"})
    out = load_memories(s, "u1")
    assert {"maya", "zara"} <= {m["key"] for m in out if m["kind"] == "people"}
    assert sum(m["kind"] == "preferences" for m in out) <= MEMORY_LIMIT


def test_users_are_isolated():
    s = filled_store("u1")
    s.put(people_ns("u2"), "omar", {"name": "Omar"})
    assert [m["key"] for m in load_memories(s, "u2")] == ["omar"]
    assert load_memories(s, "nobody") == []


def test_forget_user_deletes_everything_and_counts():
    s = filled_store("u1")
    for i in range(130):  # More than one search page.
        s.put(preferences_ns("u1"), f"p{i}", {"value": "x"})
    s.put(people_ns("u2"), "omar", {"name": "Omar"})
    assert forget_user(s, "u1") == 133
    assert load_memories(s, "u1") == []
    assert [m["key"] for m in load_memories(s, "u2")] == ["omar"], "Only this user's memories may be deleted."
