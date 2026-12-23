"""TODO 4: trimming what the model sees (elfdesk/context.py)."""

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.messages.utils import count_tokens_approximately

from elfdesk.config import MAX_CONTEXT_TOKENS
from elfdesk.context import trim_for_model


def long_thread(turns: int = MAX_CONTEXT_TOKENS // 50 + 10) -> list:
    msgs = []
    for i in range(turns):
        msgs.append(HumanMessage(f"Question {i}: " + "gift ideas please " * 10, id=f"h{i}"))
        msgs.append(AIMessage("", tool_calls=[{"name": "search_gifts", "args": {"query": "toy"}, "id": f"c{i}"}], id=f"a{i}"))
        msgs.append(ToolMessage("[results] " + "TOY-101 Wooden train set 1499 " * 8, tool_call_id=f"c{i}", id=f"t{i}"))
        msgs.append(AIMessage(f"Answer {i}: " + "here are some ideas " * 10, id=f"r{i}"))
    msgs.append(HumanMessage("Latest question", id="last"))
    return msgs


def test_fits_the_budget_and_keeps_the_newest():
    msgs = long_thread()
    out = trim_for_model(msgs)
    assert count_tokens_approximately(out) <= MAX_CONTEXT_TOKENS
    assert out[-1].id == "last", "The newest message must always be kept."
    assert len(out) < len(msgs)


def test_valid_history_shape():
    out = trim_for_model(long_thread())
    assert out[0].type == "human", "The trimmed list must start on a human message."
    assert out[-1].type in ("human", "tool")
    ids = [m.id for m in out]
    assert ids == sorted(ids, key=[m.id for m in long_thread()].index), "Keep the original order."


def test_short_thread_unchanged_and_input_not_modified():
    msgs = [HumanMessage("hi", id="1"), AIMessage("hello", id="2"), HumanMessage("gifts?", id="3")]
    before = list(msgs)
    assert [m.id for m in trim_for_model(msgs)] == ["1", "2", "3"]
    assert msgs == before, "Trimming must not change the saved thread."
