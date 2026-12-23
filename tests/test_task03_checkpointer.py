"""TODO 3: the Redis checkpointer with TTL (elfdesk/checkpointer.py). Needs Redis 8."""

import uuid

import pytest
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.checkpoint.redis import RedisSaver
from langgraph.graph import START, MessagesState, StateGraph

from elfdesk.checkpointer import make_checkpointer
from elfdesk.config import CHECKPOINT_TTL_MINUTES, redis_client


@pytest.fixture(scope="module")
def saver():
    return make_checkpointer()


def echo_graph(saver):
    g = StateGraph(MessagesState)
    g.add_node("echo", lambda s: {"messages": [AIMessage(f"echo {len(s['messages'])}")]})
    g.add_edge(START, "echo")
    return g.compile(checkpointer=saver)


def test_is_a_redis_saver_with_ttl(saver):
    assert isinstance(saver, RedisSaver)
    assert saver.ttl_config, "Pass a ttl dict to RedisSaver."
    assert saver.ttl_config.get("default_ttl") == CHECKPOINT_TTL_MINUTES
    assert saver.ttl_config.get("refresh_on_read") is True


def test_thread_survives_between_calls(saver):
    graph, thread = echo_graph(saver), f"thread_test_{uuid.uuid4().hex[:8]}"
    config = {"configurable": {"thread_id": thread}}
    try:
        graph.invoke({"messages": [HumanMessage("one")]}, config)
        result = graph.invoke({"messages": [HumanMessage("two")]}, config)
        assert [m.content for m in result["messages"]] == ["one", "echo 1", "two", "echo 3"]
        other = graph.invoke({"messages": [HumanMessage("hi")]}, {"configurable": {"thread_id": thread + "_b"}})
        assert len(other["messages"]) == 2, "A different thread_id must start empty."
    finally:
        saver.delete_thread(thread)
        saver.delete_thread(thread + "_b")


def test_checkpoint_keys_expire(saver):
    graph, thread = echo_graph(saver), f"thread_test_{uuid.uuid4().hex[:8]}"
    try:
        graph.invoke({"messages": [HumanMessage("hello")]}, {"configurable": {"thread_id": thread}})
        keys = list(redis_client.scan_iter(match=f"*{thread}*", count=1000))
        assert keys, "No checkpoint keys were written."
        ttls = [redis_client.ttl(k) for k in keys]
        assert all(0 < t <= CHECKPOINT_TTL_MINUTES * 60 for t in ttls), f"Every checkpoint key must expire (ttls: {ttls})."
    finally:
        saver.delete_thread(thread)
