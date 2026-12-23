"""The LangGraph agent.

    START -> agent -> (tools -> agent)* -> [summarise] -> END

- The checkpointer saves the thread (messages + summary) after every step.
- The store holds what the agent knows about the user across every chat.
- Each turn, the agent sends: system prompt, long-term memories, the summary, a trimmed thread.
"""

from typing import Literal

from langchain_core.messages import SystemMessage
from langchain_core.runnables import RunnableConfig
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode
from langgraph.store.base import BaseStore

from elfdesk.config import SUMMARY_AFTER, llm
from elfdesk.context import summarise, summary_message, trim_for_model
from elfdesk.memories import load_memories, memory_text
from elfdesk.prompts import MEMORY_HEADER, SYSTEM_PROMPT
from elfdesk.tools import TOOLS


class State(MessagesState):
    """The messages, plus a running summary of the messages that were deleted. Given."""

    summary: str


def memory_message(store: BaseStore, user_id: str) -> list:
    """The user's long-term memories as one system message, or [] if there are none. Given."""
    text = memory_text(load_memories(store, user_id))
    return [SystemMessage(f"{MEMORY_HEADER}\n{text}")] if text else []


def build_prompt(state: State, user_id: str, store: BaseStore) -> list:
    """Everything the model sees on one call, in order."""
    # TODO 9a: return one list, in this order:
    #          1. SystemMessage(SYSTEM_PROMPT)
    #          2. the long-term memories (memory_message)
    #          3. the running summary (summary_message; the state may have no "summary" yet)
    #          4. the thread, trimmed with trim_for_model
    # Why this order: the fixed prompt first, then the facts, then the conversation.
    # ---- your code: TODO 9a ----
    raise NotImplementedError("TODO 9a is not done yet")
    # ---- end of TODO 9a ----


def make_agent(model):
    """The agent node, calling `model`. Given."""

    def agent(state: State, config: RunnableConfig, *, store: BaseStore) -> dict:
        prompt = build_prompt(state, config["configurable"]["user_id"], store)
        return {"messages": [model.invoke(prompt)]}

    return agent


def after_agent(state: State) -> Literal["tools", "summarise", "__end__"]:
    """Run tools if the model asked for any; otherwise summarise a long thread, then stop. Given."""
    if state["messages"][-1].tool_calls:
        return "tools"
    if len(state["messages"]) > SUMMARY_AFTER:
        return "summarise"
    return END


def build_graph(checkpointer, store, model=None):
    """Assemble the graph and compile it with a checkpointer (one chat) and a store (the user)."""
    model = model or llm.bind_tools(TOOLS)
    graph = StateGraph(State)
    graph.add_node("agent", make_agent(model))
    graph.add_node("tools", ToolNode(TOOLS))
    graph.add_node("summarise", summarise)
    graph.add_edge(START, "agent")
    graph.add_conditional_edges("agent", after_agent)
    graph.add_edge("tools", "agent")
    graph.add_edge("summarise", END)
    # TODO 9b: compile the graph so it saves every chat AND can use the long-term store.
    # ---- your code: TODO 9b ----
    raise NotImplementedError("TODO 9b is not done yet")
    # ---- end of TODO 9b ----
