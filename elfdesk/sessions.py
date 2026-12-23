"""Sign-ins and chat lists, kept in Redis.

Redis keys:
    elfdesk:token:{token}            string      -> user ID, expires after TOKEN_TTL_SECONDS
    elfdesk:user:{user_id}:threads   sorted set  -> chat IDs scored by last activity
"""

import secrets
import time

from elfdesk.config import CHAT_TTL_SECONDS, KEY_PREFIX, TOKEN_TTL_SECONDS, redis_client
from elfdesk.data import USERS


def token_key(token: str) -> str:
    """The Redis key that stores one sign-in token."""
    return f"{KEY_PREFIX}:token:{token}"


def threads_key(user_id: str) -> str:
    """The Redis key that stores one user's list of chats."""
    return f"{KEY_PREFIX}:user:{user_id}:threads"


# ---------------------------------------------------------------------------
# Sign-in tokens
# ---------------------------------------------------------------------------
def login(email: str) -> str | None:
    """Sign a user in. Returns a new token, or None if no account has this email."""
    user = USERS.get(email.strip().lower())
    if user is None:
        return None
    token = secrets.token_urlsafe(24)

    # TODO 1a: save the user ID under token_key(token) so Redis deletes it by itself
    #          after TOKEN_TTL_SECONDS.
    # Hint: one redis_client call. Look at the ex= argument.
    # ---- your code: TODO 1a ----
    raise NotImplementedError("TODO 1a is not done yet")
    # ---- end of TODO 1a ----
    return token


def resolve_token(token: str) -> str | None:
    """Return the user ID for a token, or None if it is unknown or has expired."""
    # TODO 1b: read the user ID back. An expired key is already gone, so this returns None.
    # ---- your code: TODO 1b ----
    raise NotImplementedError("TODO 1b is not done yet")
    # ---- end of TODO 1b ----


# ---------------------------------------------------------------------------
# Chat list
# ---------------------------------------------------------------------------
def touch_thread(user_id: str, thread_id: str) -> None:
    """Record activity on a chat so it sorts as the most recent one."""
    # TODO 2a: add the chat to the user's sorted set, scored by the current time,
    #          then (re)start the key's expiry of CHAT_TTL_SECONDS.
    # Hint: zadd(key, {member: score}) and expire(key, seconds).
    # ---- your code: TODO 2a ----
    raise NotImplementedError("TODO 2a is not done yet")
    # ---- end of TODO 2a ----


def list_threads(user_id: str) -> list[str]:
    """The user's chat IDs, most recent first."""
    # TODO 2b: return every member, highest score first.
    # Hint: the "rev" version of zrange.
    # ---- your code: TODO 2b ----
    raise NotImplementedError("TODO 2b is not done yet")
    # ---- end of TODO 2b ----


# Self-test: python -m elfdesk.sessions
if __name__ == "__main__":
    t = login("noel@example.com")
    print("user:", resolve_token(t), "| expires in", redis_client.ttl(token_key(t)), "s")
    touch_thread("user_selftest", "chat_a")
    touch_thread("user_selftest", "chat_b")
    print("chats, newest first:", list_threads("user_selftest"))
    redis_client.delete(token_key(t), threads_key("user_selftest"))
