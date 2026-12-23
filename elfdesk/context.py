"""Context control: what the model sees on each call.

- trim_for_model: send only the newest messages that fit the token budget.
  The saved thread does not change.
- summarise: a graph node that folds old messages into a running summary and
  deletes them from the saved thread.
"""

from langchain_core.messages import RemoveMessage, SystemMessage, trim_messages
from langchain_core.messages.utils import count_tokens_approximately

from elfdesk.config import KEEP_LAST, MAX_CONTEXT_TOKENS, llm
from elfdesk.prompts import SUMMARY_PROMPT


def trim_for_model(messages: list) -> list:
    """Return the newest messages that fit MAX_CONTEXT_TOKENS, as a valid history."""
    # TODO 4: use trim_messages to keep the LAST messages that fit MAX_CONTEXT_TOKENS.
    #         Count tokens with count_tokens_approximately.
    #         The result must start on a human message and end on a human or tool message,
    #         so a tool result is never left without the request that asked for it.
    # ---- your code: TODO 4 ----
    raise NotImplementedError("TODO 4 is not done yet")
    # ---- end of TODO 4 ----
    if trimmed:
        return trimmed
    # One turn is bigger than the whole budget: keep that turn, from its question. (Given.)
    last_human = max(i for i, m in enumerate(messages) if m.type == "human")
    return messages[last_human:]


def cut_point(messages: list, keep_last: int = KEEP_LAST) -> int:
    """Index of the first message to keep word for word. Given.

    The cut moves back to a human message, so a tool request and its result are never split.
    """
    target = max(len(messages) - keep_last, 0)
    for i in range(target, -1, -1):
        if messages[i].type == "human":
            return i
    return 0


def as_text(messages: list) -> str:
    """Write messages as a plain transcript for the summary prompt. Given."""
    lines = []
    for m in messages:
        if m.type == "ai" and m.tool_calls:
            lines.append("assistant used tools: " + ", ".join(c["name"] for c in m.tool_calls))
        elif m.type == "tool":
            lines.append(f"tool result: {str(m.content)[:600]}")
        else:
            lines.append(f"{'user' if m.type == 'human' else 'assistant'}: {m.content}")
    return "\n".join(lines)


def summarise(state: dict) -> dict:
    """Graph node: fold the older messages into the summary, then delete them from the thread."""
    messages = state["messages"]
    cut = cut_point(messages)
    if cut == 0:
        return {}
    old = messages[:cut]
    notes = state.get("summary", "")
    request = (f"Current notes:\n{notes}\n\n" if notes else "") + f"New messages:\n{as_text(old)}"
    summary = llm.invoke([SystemMessage(SUMMARY_PROMPT), ("human", request)]).content

    # TODO 5: return a state update that (1) sets "summary" to the new summary and
    #         (2) deletes every message in `old` from the saved thread.
    # Hint: the add_messages reducer deletes a message when it receives RemoveMessage(id=...).
    # ---- your code: TODO 5 ----
    raise NotImplementedError("TODO 5 is not done yet")
    # ---- end of TODO 5 ----


def summary_message(summary: str) -> list:
    """The summary as a system message, or [] if there is none yet. Given."""
    if not summary:
        return []
    return [SystemMessage(f"Notes from earlier in this chat (trust these facts):\n{summary}")]
