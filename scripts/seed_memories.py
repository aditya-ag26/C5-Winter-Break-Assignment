"""Load Holly's long-term memories into the store. Given.

Run after TODO 6 works: python -m scripts.seed_memories
Then sign in as holly@example.com and open a NEW chat: Elf Desk already knows Arjun and Priya.
"""

from elfdesk.data import DEMO_MEMORIES
from elfdesk.store import make_store

try:
    store = make_store()
except NotImplementedError:
    raise SystemExit("Finish TODO 6 (elfdesk/store.py) first, then run this again.")
for user_id, memories in DEMO_MEMORIES.items():
    for kind, key, value in memories:
        store.put((user_id, kind), key, value)  # No ttl here, so the demo data does not expire.
    print(f"{user_id}: {len(memories)} memories saved")
store.stop_ttl_sweeper()
