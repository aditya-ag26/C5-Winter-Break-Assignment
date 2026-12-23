"""TODO 9: the prompt and the compiled graph (elfdesk/graph.py)."""

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore

import elfdesk.graph as g
from elfdesk.prompts import SYSTEM_PROMPT


def isolate(monkeypatch):
    """Replace the helpers from other TODOs with simple stand-ins, so this test checks TODO 9 only."""
    monkeypatch.setattr(g, "memory_message", lambda store, user: [SystemMessage(f"MEMORIES OF {user}")])
    monkeypatch.setattr(g, "trim_for_model", lambda msgs: msgs[-2:])


def test_prompt_order(monkeypatch):
    isolate(monkeypatch)
    msgs = [HumanMessage("a"), AIMessage("b"), HumanMessage("c")]
    prompt = g.build_prompt({"messages": msgs, "summary": "- Maya is 7"}, "u1", InMemoryStore())
    assert prompt[0].content == SYSTEM_PROMPT, "1. the system prompt"
    assert prompt[1].content == "MEMORIES OF u1", "2. the long-term memories"
    assert "Maya is 7" in prompt[2].content, "3. the summary"
    assert [m.content for m in prompt[3:]] == ["b", "c"], "4. the TRIMMED thread"


def test_prompt_without_summary_or_memories(monkeypatch):
    isolate(monkeypatch)
    monkeypatch.setattr(g, "memory_message", lambda store, user: [])
    prompt = g.build_prompt({"messages": [HumanMessage("hi")]}, "u1", InMemoryStore())
    assert [type(m).__name__ for m in prompt] == ["SystemMessage", "HumanMessage"]


def test_compiled_with_checkpointer_and_store(monkeypatch, scripted):
    isolate(monkeypatch)
    saver, store = InMemorySaver(), InMemoryStore()
    graph = g.build_graph(saver, store, model=scripted(replies=[AIMessage("one"), AIMessage("two"), AIMessage("three")]))
    assert graph.checkpointer is saver, "Compile with the checkpointer."
    assert graph.store is store, "Compile with the store."
    cfg = {"configurable": {"thread_id": "t1", "user_id": "u1"}}
    graph.invoke({"messages": [HumanMessage("hi")]}, cfg)
    out = graph.invoke({"messages": [HumanMessage("again")]}, cfg)
    assert [m.content for m in out["messages"]] == ["hi", "one", "again", "two"]
    other = graph.invoke({"messages": [HumanMessage("new")]}, {"configurable": {"thread_id": "t2", "user_id": "u1"}})
    assert len(other["messages"]) == 2
