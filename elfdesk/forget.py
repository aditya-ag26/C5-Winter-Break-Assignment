"""Forget me: erase one user from every layer, then check that nothing is left.

Layers that hold this user:
    store (Postgres)       people and preferences
    checkpoints (Redis)    every chat in the user's chat list
    Redis keys             chat list, gift sack, this sign-in token
Orders stay in Postgres: they are business records.
"""

from elfdesk.config import redis_client
from elfdesk.memories import forget_user, load_memories
from elfdesk.sack import sack_key
from elfdesk.sessions import list_threads, threads_key, token_key


def forget_everything(user_id: str, token: str, checkpointer, store) -> dict:
    """Delete the user's memories, chats, chat list, sack and sign-in. Then read every layer back."""
    threads = list_threads(user_id)  # Read the chat list BEFORE deleting it.
    keys = (threads_key(user_id), sack_key(user_id), token_key(token))

    # TODO 10a: delete, and count, in this order:
    #           - every long-term memory (one function you wrote in memories.py)
    #           - every thread in `threads` (the checkpointer has a method for one thread)
    #           - the Redis keys in `keys` (one call deletes several keys and returns how many)
    # ---- your code: TODO 10a ----
    raise NotImplementedError("TODO 10a is not done yet")
    # ---- end of TODO 10a ----

    # TODO 10b: the read-back. Look in every layer again and count what is still there:
    #           "memories": how many memories load_memories still finds
    #           "checkpoints": how many of `threads` still have a saved checkpoint
    #           "redis_keys": how many of `keys` still exist
    # Hint: checkpointer.get_tuple({"configurable": {"thread_id": ...}}) is None when nothing is saved.
    # ---- your code: TODO 10b ----
    raise NotImplementedError("TODO 10b is not done yet")
    # ---- end of TODO 10b ----

    return {
        "deleted": deleted,
        "left": left,
        "forgotten": not any(left.values()),
        "kept": "Your past orders are kept as business records.",
    }
