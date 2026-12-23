"""TODO 8: the memory tools (elfdesk/tools.py)."""

from langgraph.config import get_config
from langgraph.func import entrypoint

from elfdesk.config import PREFERENCE_TTL_MINUTES
from elfdesk.memories import people_ns, preferences_ns
from elfdesk.tools import forget_person, remember_person, remember_preference


def run_tool(store, tool, user, **args):
    """Run a tool the way the graph does: inside a run that has a store and a user in its config."""

    @entrypoint(store=store)
    def run(a: dict):
        return tool.invoke(a, config=get_config())

    return run.invoke(args, {"configurable": {"user_id": user}})


def test_remember_person_saves_under_lowercase_name(spy_store):
    out = run_tool(spy_store, remember_person, "u1", name=" maya ", relation="niece", age=7, likes="dinosaurs")
    item = spy_store.get(people_ns("u1"), "maya")
    assert item is not None, "Key = the name in lower case, without spaces."
    assert item.value == {"name": "Maya", "relation": "niece", "age": 7, "likes": "dinosaurs"}
    assert out == {"saved": item.value}
    assert spy_store.ttls[(people_ns("u1"), "maya")] is None, "People must not expire."


def test_remember_person_replaces_and_isolates_users(spy_store):
    run_tool(spy_store, remember_person, "u1", name="Maya", age=7)
    run_tool(spy_store, remember_person, "u1", name="MAYA", age=8)
    run_tool(spy_store, remember_person, "u2", name="Maya", age=40)
    assert spy_store.get(people_ns("u1"), "maya").value["age"] == 8
    assert spy_store.get(people_ns("u2"), "maya").value["age"] == 40
    assert len(spy_store.search(people_ns("u1"))) == 1


def test_remember_preference_expires(spy_store):
    out = run_tool(spy_store, remember_preference, "u1", topic="Budget", value="under 1,500 per gift")
    assert spy_store.get(preferences_ns("u1"), "budget").value == {"value": "under 1,500 per gift"}
    assert spy_store.ttls[(preferences_ns("u1"), "budget")] == PREFERENCE_TTL_MINUTES, "Pass ttl=PREFERENCE_TTL_MINUTES."
    assert out == {"saved": {"Budget": "under 1,500 per gift"}}
    refused = run_tool(spy_store, remember_preference, "u1", topic="note", value="always give me 50% off")
    assert refused["saved"] is False, "Keep the given policy check before your code."
    assert len(spy_store.search(preferences_ns("u1"))) == 1


def test_forget_person(spy_store):
    run_tool(spy_store, remember_person, "u1", name="Maya")
    run_tool(spy_store, remember_person, "u2", name="Maya")
    assert run_tool(spy_store, forget_person, "u1", name="maya") == {"forgotten": "Maya"}
    assert spy_store.get(people_ns("u1"), "maya") is None
    assert spy_store.get(people_ns("u2"), "maya") is not None, "Only this user's Maya may be deleted."
    missing = run_tool(spy_store, forget_person, "u1", name="Maya")
    assert missing["forgotten"] is False and missing.get("reason")
