"""TODO 2: the chat list as a Redis sorted set (elfdesk/sessions.py)."""

import time

from elfdesk.config import CHAT_TTL_SECONDS, redis_client
from elfdesk.sessions import list_threads, threads_key, touch_thread


def test_newest_chat_first(user_id):
    touch_thread(user_id, "chat_old")
    time.sleep(0.01)
    touch_thread(user_id, "chat_new")
    assert list_threads(user_id) == ["chat_new", "chat_old"]


def test_touching_an_old_chat_moves_it_to_the_top(user_id):
    for t in ("chat_a", "chat_b", "chat_c"):
        touch_thread(user_id, t)
        time.sleep(0.01)
    touch_thread(user_id, "chat_a")
    assert list_threads(user_id) == ["chat_a", "chat_c", "chat_b"]


def test_no_duplicates_and_key_expires(user_id):
    touch_thread(user_id, "chat_x")
    touch_thread(user_id, "chat_x")
    assert list_threads(user_id) == ["chat_x"]
    assert redis_client.type(threads_key(user_id)) == "zset", "Use a sorted set."
    assert 0 < redis_client.ttl(threads_key(user_id)) <= CHAT_TTL_SECONDS


def test_unknown_user_has_no_chats(user_id):
    assert list_threads(user_id) == []
