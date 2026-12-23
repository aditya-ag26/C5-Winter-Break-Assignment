"""Check your setup before you start. Given.

Run: python -m scripts.check_setup
Every line must say OK. Fix the first FAIL before going on.
"""

import sys


def line(ok: bool, what: str, fix: str = "") -> bool:
    print(f"  {'OK  ' if ok else 'FAIL'}  {what}" + ("" if ok else f"\n        -> {fix}"))
    return ok


print("Elf Desk setup check")
ok = line(sys.version_info >= (3, 11), f"Python {sys.version.split()[0]}", "Use Python 3.11 or newer.")

try:
    from elfdesk.config import llm, redis_client
except SystemExit as e:
    line(False, ".env", str(e))
    sys.exit(1)
ok &= line(True, ".env has OPENROUTER_API_KEY, REDIS_URL and DATABASE_URL")

try:
    version = redis_client.info("server")["redis_version"]
    ok &= line(int(version.split(".")[0]) >= 8, f"Redis {version}", "Use a Redis Cloud database on Redis 8 (not Upstash).")
    try:
        redis_client.execute_command("FT._LIST")
        ok &= line(True, "Redis has search and JSON (needed by the checkpointer)")
    except Exception:  # noqa: BLE001
        ok &= line(False, "Redis search and JSON", "The checkpointer needs Redis 8 (Redis Cloud). Upstash does not have them.")
except Exception as e:  # noqa: BLE001
    ok &= line(False, "Redis connection", f"Check REDIS_URL ({type(e).__name__}: {e})")

try:
    from elfdesk.db import pool

    with pool.connection() as conn:
        conn.execute("SELECT 1")
        ok &= line(True, "Postgres connection")
        n = conn.execute("SELECT count(*) AS n FROM gifts").fetchone()["n"]
        from elfdesk.data import GIFTS

        ok &= line(n == len(GIFTS), f"Gift catalogue ({n} gifts)", "Run: python -m scripts.seed")
except Exception as e:  # noqa: BLE001
    ok &= line(False, "Postgres", f"Check DATABASE_URL, then run python -m scripts.seed ({type(e).__name__}: {e})")

from elfdesk import config as c  # noqa: E402

ok &= line(0 < c.KEEP_LAST < c.SUMMARY_AFTER, f"KEEP_LAST={c.KEEP_LAST} < SUMMARY_AFTER={c.SUMMARY_AFTER}",
           "KEEP_LAST must be smaller than SUMMARY_AFTER, or nothing is ever summarised.")
ok &= line(c.MAX_CONTEXT_TOKENS >= 500, f"MAX_CONTEXT_TOKENS={c.MAX_CONTEXT_TOKENS}",
           "Use at least 500, or one search result no longer fits.")
ok &= line(min(c.TOKEN_TTL_SECONDS, c.CHAT_TTL_SECONDS, c.CHECKPOINT_TTL_MINUTES, c.PREFERENCE_TTL_MINUTES) > 0,
           "All TTL values are positive", "Every TTL in .env must be above 0.")

if "--model" in sys.argv:
    try:
        ok &= line(bool(llm.invoke("Say OK").content), "OpenRouter model answers")
    except Exception as e:  # noqa: BLE001
        ok &= line(False, "OpenRouter model", f"Check OPENROUTER_API_KEY and credits ({type(e).__name__})")

print("\nAll good. Start with TODO 1 (see GUIDE.md)." if ok else "\nFix the FAIL lines above, then run this again.")
sys.exit(0 if ok else 1)
