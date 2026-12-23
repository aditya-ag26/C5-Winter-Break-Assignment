"""The whole system: API + Redis checkpointer + Postgres store, with a scripted model.

Needs every TODO, Redis 8, Postgres and the seeded catalogue (python -m scripts.seed).
"""

import pytest
from fastapi.testclient import TestClient
from langchain_core.messages import AIMessage

import elfdesk.context as context
import elfdesk.sessions as sessions
from tests.conftest import ScriptedModel, tool_call


@pytest.fixture
def system(monkeypatch, user_id):
    import api

    monkeypatch.setitem(sessions.USERS, "test@example.com", {"user_id": user_id, "name": "Test"})
    model = ScriptedModel()
    monkeypatch.setattr(api, "graph", api.build_graph(api.checkpointer, api.store, model=model))
    client = TestClient(api.app)
    token = client.post("/login", json={"email": "test@example.com"}).json()["token"]
    client.headers["Authorization"] = f"Bearer {token}"
    yield client, model
    client.delete("/me")


def test_memory_across_chats_sack_and_forget_me(system):
    client, model = system
    chat1 = client.get("/threads").json()["threads"][0]
    model.replies += [tool_call("remember_person", name="Maya", relation="niece", age=7, likes="dinosaurs"),
                      AIMessage("Saved Maya.")]
    assert client.post("/chat", json={"thread_id": chat1, "message": "My niece Maya is 7 and loves dinosaurs."}).json()["answer"] == "Saved Maya."
    assert [m["key"] for m in client.get("/memories").json()["memories"]] == ["maya"]

    chat2 = client.post("/threads").json()["thread_id"]
    model.replies += [tool_call("search_gifts", query="dinosaur", age=7),
                      tool_call("add_to_sack", sku="TOY-104", for_person="Maya"),
                      AIMessage("Added the dinosaur set for Maya.")]
    model.prompts.clear()
    client.post("/chat", json={"thread_id": chat2, "message": "Find something for Maya and add it."})
    first_prompt = " ".join(str(m.content) for m in model.prompts[0])
    assert "Maya" in first_prompt, "A NEW chat must still know Maya: the agent reads the store."
    screen = client.get(f"/history/{chat2}").json()
    assert screen["sack"] == [{"sku": "TOY-104", "person": "Maya", "quantity": 1}]
    assert client.get("/threads").json()["threads"] == [chat2, chat1]
    assert [m["role"] for m in client.get(f"/history/{chat1}").json()["messages"]] == ["user", "assistant"]

    out = client.delete("/me").json()
    assert out["forgotten"] is True, out
    assert out["deleted"]["threads"] == 2 and out["deleted"]["memories"] == 1
    assert client.get("/threads").status_code == 401, "The sign-in token must be gone too."


def test_long_chat_is_summarised_and_saved(system, monkeypatch):
    client, model = system
    monkeypatch.setattr(context, "llm", ScriptedModel(replies=[AIMessage("- the user likes board games")]))
    chat = client.get("/threads").json()["threads"][0]
    from elfdesk.config import SUMMARY_AFTER

    for i in range(SUMMARY_AFTER // 2 + 1):
        model.replies.append(AIMessage(f"answer {i}"))
        client.post("/chat", json={"thread_id": chat, "message": f"question {i}"})
    screen = client.get(f"/history/{chat}").json()
    assert screen["summary"] == "- the user likes board games"
    assert len(screen["messages"]) <= SUMMARY_AFTER, "Old messages must be deleted from the saved thread."
