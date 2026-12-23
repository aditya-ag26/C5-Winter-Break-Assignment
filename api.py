"""The backend: a FastAPI app around the graph. Given: do not edit.

Run:  python api.py        (serves on http://127.0.0.1:8000)

Endpoints:
    POST   /login               sign in, open the most recent chat (or a new one)
    POST   /threads             start a new chat
    GET    /threads             the user's chats, most recent first
    POST   /chat                send a message, get the answer
    GET    /history/{thread_id} what the screen shows for one chat
    GET    /memories            what the store holds about the user
    DELETE /me                  forget the user everywhere, then check
    GET    /health              is the API up
"""

import uuid

import uvicorn
from fastapi import FastAPI, Header, HTTPException
from langchain_core.messages import HumanMessage
from pydantic import BaseModel

from elfdesk import sack
from elfdesk.checkpointer import make_checkpointer
from elfdesk.forget import forget_everything
from elfdesk.graph import build_graph
from elfdesk.memories import load_memories
from elfdesk.sessions import list_threads, login, resolve_token, touch_thread
from elfdesk.store import make_store

checkpointer = make_checkpointer()
store = make_store()
graph = build_graph(checkpointer, store)

app = FastAPI(title="Elf Desk")


class LoginRequest(BaseModel):
    email: str


class ChatRequest(BaseModel):
    thread_id: str
    message: str


def user_from_header(authorization: str) -> str:
    """Turn 'Bearer <token>' into a user ID, or answer 401."""
    user_id = resolve_token(authorization.removeprefix("Bearer ").strip())
    if user_id is None:
        raise HTTPException(status_code=401, detail="Sign in again.")
    return user_id


def own_thread(user_id: str, thread_id: str) -> None:
    """Answer 404 unless the chat is in this user's chat list."""
    if thread_id not in list_threads(user_id):
        raise HTTPException(status_code=404, detail="No such chat.")


def config_for(user_id: str, thread_id: str) -> dict:
    """The run config: the thread for the checkpointer, the user for the tools and the store."""
    return {"configurable": {"thread_id": thread_id, "user_id": user_id}}


def new_thread(user_id: str) -> str:
    thread_id = f"chat_{uuid.uuid4().hex[:10]}"
    touch_thread(user_id, thread_id)
    return thread_id


@app.post("/login")
def login_route(body: LoginRequest):
    token = login(body.email)
    if token is None:
        raise HTTPException(status_code=404, detail="No account with this email.")
    user_id = resolve_token(token)
    threads = list_threads(user_id)
    return {"token": token, "thread_id": threads[0] if threads else new_thread(user_id)}


@app.post("/threads")
def new_thread_route(authorization: str = Header(default="")):
    return {"thread_id": new_thread(user_from_header(authorization))}


@app.get("/threads")
def threads_route(authorization: str = Header(default="")):
    return {"threads": list_threads(user_from_header(authorization))}


@app.post("/chat")
def chat_route(body: ChatRequest, authorization: str = Header(default="")):
    user_id = user_from_header(authorization)
    own_thread(user_id, body.thread_id)
    result = graph.invoke({"messages": [HumanMessage(body.message)]}, config_for(user_id, body.thread_id))
    touch_thread(user_id, body.thread_id)
    return {"answer": result["messages"][-1].content}


@app.get("/history/{thread_id}")
def history_route(thread_id: str, authorization: str = Header(default="")):
    user_id = user_from_header(authorization)
    own_thread(user_id, thread_id)
    values = graph.get_state(config_for(user_id, thread_id)).values
    messages = [
        {"role": "user" if m.type == "human" else "assistant", "text": m.content}
        for m in values.get("messages", [])
        if m.type in ("human", "ai") and m.content
    ]
    return {"messages": messages, "summary": values.get("summary", ""), "sack": sack.items(user_id)}


@app.get("/memories")
def memories_route(authorization: str = Header(default="")):
    return {"memories": load_memories(store, user_from_header(authorization))}


@app.delete("/me")
def forget_me_route(authorization: str = Header(default="")):
    user_id = user_from_header(authorization)
    token = authorization.removeprefix("Bearer ").strip()
    return forget_everything(user_id, token, checkpointer, store)


@app.get("/health")
def health():
    return {"ok": True}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
