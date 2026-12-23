"""Settings for the whole app, read from .env. Given: do not edit.

Every other module imports from here, so the app opens one Redis pool and one
model client when it starts.
"""

import os

import dotenv
from langchain_openai import ChatOpenAI
from redis import Redis

dotenv.load_dotenv()


def _need(name: str) -> str:
    """Return an environment variable, or stop with a clear message if it is missing."""
    value = os.getenv(name)
    if not value or "<" in value:
        raise SystemExit(f"{name} is missing in .env. Copy .env.example to .env and fill it in (see README.md).")
    return value


# ---------------------------------------------------------------------------
# Credentials
# ---------------------------------------------------------------------------
OPENROUTER_API_KEY = _need("OPENROUTER_API_KEY")
REDIS_URL = _need("REDIS_URL")        # Redis Cloud, Redis 8
DATABASE_URL = _need("DATABASE_URL")  # Postgres

# ---------------------------------------------------------------------------
# Model (OpenRouter, the same setup as the memory sessions)
# ---------------------------------------------------------------------------
llm = ChatOpenAI(
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1",
    model_name="openai/gpt-4o-mini-2024-07-18",
    temperature=0,
)

# ---------------------------------------------------------------------------
# Redis: one pool for sign-ins, chat lists and the gift sack
# ---------------------------------------------------------------------------
# decode_responses=True returns str instead of bytes.
redis_client = Redis.from_url(REDIS_URL, decode_responses=True)

# ---------------------------------------------------------------------------
# Your design choices (set them in .env, explain them in DESIGN.md)
# ---------------------------------------------------------------------------
TOKEN_TTL_SECONDS = int(os.getenv("TOKEN_TTL_SECONDS", "3600"))            # 1 hour
CHAT_TTL_SECONDS = int(os.getenv("CHAT_TTL_SECONDS", "604800"))            # 7 days
CHECKPOINT_TTL_MINUTES = int(os.getenv("CHECKPOINT_TTL_MINUTES", "10080"))  # 7 days
PREFERENCE_TTL_MINUTES = float(os.getenv("PREFERENCE_TTL_MINUTES", "129600"))  # 90 days
MAX_CONTEXT_TOKENS = int(os.getenv("MAX_CONTEXT_TOKENS", "1500"))
SUMMARY_AFTER = int(os.getenv("SUMMARY_AFTER", "12"))
KEEP_LAST = int(os.getenv("KEEP_LAST", "6"))

# How many long-term memories go into one prompt, at most.
MEMORY_LIMIT = 20

# Every Redis key this app writes starts with this prefix.
KEY_PREFIX = "elfdesk"
