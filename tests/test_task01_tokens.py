"""TODO 1: sign-in tokens in Redis (elfdesk/sessions.py)."""

from elfdesk.config import TOKEN_TTL_SECONDS, redis_client
from elfdesk.sessions import login, resolve_token, token_key


def test_login_stores_user_id_with_expiry():
    token = login("noel@example.com")
    try:
        assert redis_client.get(token_key(token)) == "user_noel"
        ttl = redis_client.ttl(token_key(token))
        assert 0 < ttl <= TOKEN_TTL_SECONDS, "The token key must expire after TOKEN_TTL_SECONDS."
    finally:
        redis_client.delete(token_key(token))


def test_resolve_token_round_trip():
    token = login("  HOLLY@example.com ")
    try:
        assert resolve_token(token) == "user_holly"
    finally:
        redis_client.delete(token_key(token))


def test_unknown_token_and_email():
    assert resolve_token("made-up-token") is None
    assert login("nobody@example.com") is None


def test_expired_token_is_gone():
    token = login("ivy@example.com")
    redis_client.delete(token_key(token))  # What Redis does by itself when the expiry is reached.
    assert resolve_token(token) is None
