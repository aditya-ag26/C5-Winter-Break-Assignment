-- Elf Desk tables. Run by: python -m scripts.seed  (safe to run again)
-- The store's table is created by PostgresStore.setup(). Do not create it here.

CREATE TABLE IF NOT EXISTS gifts (
    sku       TEXT PRIMARY KEY,
    name      TEXT    NOT NULL,
    category  TEXT    NOT NULL,
    price     INTEGER NOT NULL CHECK (price > 0),   -- INR
    min_age   INTEGER NOT NULL,
    max_age   INTEGER NOT NULL,
    tags      TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS orders (
    order_id   BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id    TEXT        NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    total      INTEGER     NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS order_items (
    order_id  BIGINT  NOT NULL REFERENCES orders (order_id) ON DELETE CASCADE,
    sku       TEXT    NOT NULL REFERENCES gifts (sku),
    person    TEXT    NOT NULL,
    quantity  INTEGER NOT NULL CHECK (quantity > 0),
    price     INTEGER NOT NULL,
    PRIMARY KEY (order_id, sku, person)
);

CREATE INDEX IF NOT EXISTS orders_user_created ON orders (user_id, created_at DESC);
