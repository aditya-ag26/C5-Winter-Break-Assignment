"""TODO 10: forget me across every layer, with a read-back (elfdesk/forget.py)."""

from langchain_core.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.store.memory import InMemoryStore

import elfdesk.forget as forget
from elfdesk.config import redis_client
from elfdesk.sack import sack_key
from elfdesk.sessions import threads_key, token_key


def fake_forget_user(store, user):
    """Stand-in for TODO 7b, so this test checks TODO 10 only."""
    items = store.search((user,), limit=1000)
    for item in items:
        store.delete(item.namespace, item.key)
    return len(items)


def setup_user(monkeypatch, user):
    monkeypatch.setattr(forget, "forget_user", fake_forget_user)
    monkeypatch.setattr(forget, "load_memories", lambda store, u: store.search((u,), limit=1000))
    monkeypatch.setattr(forget, "list_threads", lambda u: ["chat_1", "chat_2"])
    saver, store = InMemorySaver(), InMemoryStore()
    g = StateGraph(MessagesState)
    g.add_node("n", lambda s: {})
    g.add_edge(START, "n")
    graph = g.compile(checkpointer=saver)
    for t in ("chat_1", "chat_2", "chat_other_user"):
        graph.invoke({"messages": [HumanMessage("hi")]}, {"configurable": {"thread_id": t}})
    store.put((user, "people"), "maya", {"name": "Maya"})
    store.put((user, "preferences"), "budget", {"value": "1500"})
    store.put(("someone_else", "people"), "omar", {"name": "Omar"})
    redis_client.zadd(threads_key(user), {"chat_1": 1, "chat_2": 2})
    redis_client.hset(sack_key(user), "TOY-101|Maya", 1)
    redis_client.set(token_key(f"tok_{user}"), user, ex=60)
    return saver, store


def test_everything_is_deleted(monkeypatch, user_id):
    saver, store = setup_user(monkeypatch, user_id)
    out = forget.forget_everything(user_id, f"tok_{user_id}", saver, store)
    assert out["deleted"] == {"memories": 2, "threads": 2, "redis_keys": 3}
    assert store.search((user_id,)) == []
    assert saver.get_tuple({"configurable": {"thread_id": "chat_1"}}) is None
    assert redis_client.exists(threads_key(user_id), sack_key(user_id), token_key(f"tok_{user_id}")) == 0


def test_read_back_and_others_untouched(monkeypatch, user_id):
    saver, store = setup_user(monkeypatch, user_id)
    out = forget.forget_everything(user_id, f"tok_{user_id}", saver, store)
    assert out["left"] == {"memories": 0, "checkpoints": 0, "redis_keys": 0}
    assert out["forgotten"] is True
    assert store.get(("someone_else", "people"), "omar") is not None, "Never delete another user's memories."
    assert saver.get_tuple({"configurable": {"thread_id": "chat_other_user"}}) is not None, "Only this user's chats."


def test_read_back_reports_leftovers(monkeypatch, user_id):
    saver, store = setup_user(monkeypatch, user_id)
    monkeypatch.setattr(saver, "delete_thread", lambda t: None)  # A broken delete: the read-back must notice.
    out = forget.forget_everything(user_id, f"tok_{user_id}", saver, store)
    assert out["left"]["checkpoints"] == 2
    assert out["forgotten"] is False
