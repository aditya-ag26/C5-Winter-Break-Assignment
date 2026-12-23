"""The long-term memory store: PostgresStore.

Each memory is a JSON value under a namespace (like a folder) and a key (like a file name):
    ("user_noel", "people")       "maya"     {"name": "Maya", "relation": "niece", "age": 7, "likes": "dinosaurs"}
    ("user_noel", "preferences")  "budget"   {"value": "under 1,500 per gift"}
"""

from langgraph.store.postgres import PostgresStore

from elfdesk.db import pool


def make_store() -> PostgresStore:
    """Create the store on the shared pool, with TTL support for items that should expire."""
    # TODO 6: create a PostgresStore on `pool` that
    #         - supports TTL, restarts an item's clock when it is read, and sweeps expired items every 5 minutes
    #         - has its tables created (safe to run on every start)
    #         - runs the background sweeper that deletes expired items
    #         Items written without ttl= must never expire, so do not set a default TTL.
    # Hint: ttl={...} takes "refresh_on_read" and "sweep_interval_minutes".
    # Hint: two method calls after creating it. Their names start with "setup" and "start_".
    # ---- your code: TODO 6 ----
    raise NotImplementedError("TODO 6 is not done yet")
    # ---- end of TODO 6 ----
