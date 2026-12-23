"""The Postgres connection pool, shared by the catalogue, orders and the store. Given: do not edit.

One pool per running app, created once. The settings are the ones PostgresStore
needs, so the store and the app's own SQL share the same pool.
"""

import atexit

from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

from elfdesk.config import DATABASE_URL

# max_size=4 keeps a free database (about 100 connections) safe even with tests running.
pool = ConnectionPool(
    DATABASE_URL,
    min_size=1,
    max_size=4,
    kwargs={"autocommit": True, "row_factory": dict_row, "prepare_threshold": 0},
    open=True,
)
atexit.register(pool.close)
