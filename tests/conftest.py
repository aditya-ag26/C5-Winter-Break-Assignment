"""Shared test helpers. Given: do not edit.

The tests never call the real model, so they cost no credits. They use your
Redis (REDIS_URL) and Postgres (DATABASE_URL) from .env, write only keys and rows
for test users (user_test_...), and delete them afterwards.
"""

import os
import uuid

import pytest
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langgraph.store.memory import InMemoryStore
from pydantic import Field

# Tests never call OpenRouter, so a placeholder key is enough when .env has none.
os.environ.setdefault("OPENROUTER_API_KEY", "test-key-not-used")


class ScriptedModel(BaseChatModel):
    """A fake chat model: returns the replies it is given, in order, and records every prompt."""

    replies: list = Field(default_factory=list)
    prompts: list = Field(default_factory=list)

    @property
    def _llm_type(self) -> str:
        return "scripted"

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        self.prompts.append(list(messages))
        reply = self.replies.pop(0) if self.replies else AIMessage("Done.")
        return ChatResult(generations=[ChatGeneration(message=reply)])

    def bind_tools(self, tools, **kwargs):
        return self


def tool_call(tool_name: str, **args) -> AIMessage:
    """An AI message that asks for one tool."""
    return AIMessage("", tool_calls=[{"name": tool_name, "args": args, "id": f"call_{uuid.uuid4().hex[:8]}"}])


class SpyStore(InMemoryStore):
    """An in-memory store that remembers the ttl passed to each put (InMemoryStore cannot expire items)."""

    def __init__(self):
        super().__init__()
        self.ttls = {}

    def put(self, namespace, key, value, index=None, *, ttl=None):
        self.ttls[(tuple(namespace), key)] = ttl
        return super().put(namespace, key, value, index=index)


@pytest.fixture
def user_id():
    """A fresh test user. Its Redis keys are deleted after the test."""
    uid = f"user_test_{uuid.uuid4().hex[:8]}"
    yield uid
    from elfdesk.config import KEY_PREFIX, redis_client

    for key in redis_client.scan_iter(match=f"{KEY_PREFIX}:user:{uid}:*"):
        redis_client.delete(key)


@pytest.fixture
def scripted():
    return ScriptedModel


@pytest.fixture
def spy_store():
    return SpyStore()
