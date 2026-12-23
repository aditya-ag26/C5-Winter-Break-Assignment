"""TODO 5: the summarise node (elfdesk/context.py)."""

from langchain_core.messages import AIMessage, HumanMessage, RemoveMessage

import elfdesk.context as context


class FakeLLM:
    def __init__(self):
        self.calls = 0

    def invoke(self, messages):
        self.calls += 1
        return AIMessage("- Maya, 7, likes dinosaurs")


def thread(n_turns: int) -> list:
    msgs = []
    for i in range(n_turns):
        msgs += [HumanMessage(f"q{i}", id=f"h{i}"), AIMessage(f"a{i}", id=f"a{i}")]
    return msgs


def test_returns_summary_and_removes_old_messages(monkeypatch):
    monkeypatch.setattr(context, "llm", FakeLLM())
    msgs = thread(10)
    update = context.summarise({"messages": msgs})
    cut = context.cut_point(msgs)
    assert update["summary"] == "- Maya, 7, likes dinosaurs"
    removed = update["messages"]
    assert all(isinstance(m, RemoveMessage) for m in removed), "Delete with RemoveMessage."
    assert [m.id for m in removed] == [m.id for m in msgs[:cut]], "Remove exactly the messages before the cut."


def test_summary_replaces_on_second_run(monkeypatch):
    fake = FakeLLM()
    monkeypatch.setattr(context, "llm", fake)
    assert context.summarise({"messages": [HumanMessage("hi", id="h")]}) == {}, "Too short: nothing to summarise."
    msgs = thread(12)
    update = context.summarise({"messages": msgs, "summary": "- older notes"})
    assert fake.calls == 1 and update["summary"] == "- Maya, 7, likes dinosaurs"
    assert len(update["messages"]) == context.cut_point(msgs)


def test_reducer_really_deletes(monkeypatch):
    from langgraph.graph.message import add_messages

    monkeypatch.setattr(context, "llm", FakeLLM())
    msgs = thread(10)
    update = context.summarise({"messages": msgs})
    kept = add_messages(msgs, update["messages"])
    assert [m.id for m in kept] == [m.id for m in msgs[context.cut_point(msgs):]]
