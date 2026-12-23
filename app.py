# Streamlit front end for Elf Desk. Given: do not edit.
# Run: streamlit run app.py   (start the API first with: python api.py)

import requests
import streamlit as st

API = "http://127.0.0.1:8000"
EXAMPLES = [
    "My niece Maya is 7 and loves dinosaurs. Keep each gift under 1,500.",
    "Show me gifts for Maya.",
    "Add the first one for Maya.",
    "What's in my sack?",
    "Please forget Maya.",
]

st.set_page_config(page_title="Elf Desk", page_icon="🎄", layout="wide")


def call(method: str, path: str, body: dict | None = None) -> dict:
    """Call the API. Shows a clear message and stops on any problem."""
    headers = {"Authorization": f"Bearer {st.session_state.get('token', '')}"}
    try:
        r = requests.request(method, API + path, json=body, headers=headers, timeout=120)
    except requests.ConnectionError:
        st.error("The API is not running. Start it with: python api.py")
        st.stop()
    if r.status_code == 401:
        st.session_state.pop("token", None)
        st.error("Your sign-in expired. Please sign in again.")
        st.stop()
    if r.status_code != 200:
        st.error(f"The API answered {r.status_code}: {r.text[:300]}. Check the API terminal.")
        st.stop()
    return r.json()


# ---------- Sign in ----------
if "token" not in st.session_state:
    st.title("🎄 Elf Desk")
    st.caption("A Christmas gift planner that remembers the people on your list.")
    if done := st.session_state.pop("forget_result", None):
        st.success(f"Forgotten: {done['forgotten']}. Deleted {done['deleted']}. Left {done['left']}. {done['kept']}")
    email = st.text_input("Email", value="noel@example.com")
    if st.button("Sign in", type="primary"):
        result = call("POST", "/login", {"email": email})
        st.session_state.update(token=result["token"], thread_id=result["thread_id"])
        st.rerun()
    st.caption("Demo accounts: noel@example.com, holly@example.com, ivy@example.com")
    st.stop()

# ---------- Send a message ----------
question = st.chat_input("Tell me who is on your gift list, then ask for ideas...")
question = question or st.session_state.pop("question", None)
if question:
    with st.spinner("The elves are thinking..."):
        call("POST", "/chat", {"thread_id": st.session_state.thread_id, "message": question})

screen = call("GET", f"/history/{st.session_state.thread_id}")
threads = call("GET", "/threads")["threads"]
memories = call("GET", "/memories")["memories"]

# ---------- Sidebar: chats, sack, memory ----------
with st.sidebar:
    st.subheader("💬 Chats")
    if st.button("➕ New chat", width="stretch"):
        st.session_state.thread_id = call("POST", "/threads")["thread_id"]
        st.rerun()
    for t in threads:
        label = ("▶ " if t == st.session_state.thread_id else "") + t
        if st.button(label, key=t, width="stretch"):
            st.session_state.thread_id = t
            st.rerun()

    st.subheader("🎁 Gift sack")
    if not screen["sack"]:
        st.caption("Empty.")
    for line in screen["sack"]:
        st.markdown(f"- {line['sku']} for **{line['person']}** × {line['quantity']}")

    st.subheader("🧠 Long-term memory")
    if not memories:
        st.caption("Nothing saved yet.")
    for m in memories:
        v = m["value"]
        text = f"{v.get('name')}, {v.get('relation') or '?'}, age {v.get('age') or '?'}, likes {v.get('likes') or '?'}" \
            if m["kind"] == "people" else f"{m['key']}: {v.get('value')}"
        st.markdown(f":violet-badge[{m['kind']}] {text}")

    st.subheader("Try asking")
    for ex in EXAMPLES:
        if st.button(ex, key="ex_" + ex, width="stretch"):
            st.session_state.question = ex
            st.rerun()

    st.divider()
    if st.button("🗑️ Forget me", width="stretch"):
        st.session_state.forget_result = call("DELETE", "/me")
        st.session_state.pop("token")
        st.rerun()

# ---------- Chat ----------
st.title("🎄 Elf Desk")
for m in screen["messages"]:
    with st.chat_message(m["role"]):
        st.markdown(m["text"])
if screen["summary"]:
    with st.expander("Summary of older messages (Memory 4)"):
        st.markdown(screen["summary"])
