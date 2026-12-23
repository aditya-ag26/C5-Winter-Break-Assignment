"""TODO 6: the PostgresStore with TTL (elfdesk/store.py). Needs Postgres."""

import pytest
from langgraph.store.postgres import PostgresStore

from elfdesk.db import pool
from elfdesk.store import make_store


@pytest.fixture(scope="module")
def store():
    s = make_store()
    yield s
    s.stop_ttl_sweeper()


def test_is_a_postgres_store_with_ttl(store):
    assert isinstance(store, PostgresStore)
    assert store.ttl_config, "Pass a ttl dict to PostgresStore."
    assert store.ttl_config.get("refresh_on_read") is True
    assert store.ttl_config.get("sweep_interval_minutes") == 5
    assert not store.ttl_config.get("default_ttl"), "No default TTL: items without ttl= must never expire."


def test_tables_exist_and_sweeper_runs(store):
    with pool.connection() as conn:
        assert conn.execute("SELECT to_regclass('public.store') AS t").fetchone()["t"], "Call setup()."
    thread = store._ttl_sweeper_thread
    assert thread is not None and thread.is_alive(), "Start the TTL sweeper."


def test_put_get_and_expiry_column(store, user_id):
    store.put((user_id, "people"), "maya", {"name": "Maya"})
    store.put((user_id, "preferences"), "budget", {"value": "under 1500"}, ttl=60)
    try:
        assert store.get((user_id, "people"), "maya").value == {"name": "Maya"}
        with pool.connection() as conn:
            rows = {r["key"]: r["expires_at"] for r in conn.execute(
                "SELECT key, expires_at FROM store WHERE prefix LIKE %s", (f"{user_id}.%",)).fetchall()}
        assert rows["maya"] is None, "An item written without ttl must not expire."
        assert rows["budget"] is not None, "An item written with ttl= must get an expiry time."
    finally:
        store.delete((user_id, "people"), "maya")
        store.delete((user_id, "preferences"), "budget")
