# Elf Desk: step-by-step guide

Do the steps in order. After each TODO, run its test. Green means move on.
Every TODO has a comment with what to do and a hint. Only write between its markers.

## Step 0. Set up (15 min)

```
python -m venv .venv
.venv\Scripts\activate            (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env            (macOS/Linux: cp .env.example .env)
```

Fill `.env` with your OpenRouter key, your Redis Cloud URL (Redis 8) and your Postgres URL. Then:

```
python -m scripts.seed
python -m scripts.check_setup
```

Every line must say OK. There is no password: the app signs you in with a demo email (`noel@example.com`).

## Step 1. Sign-ins and chat list (Redis)

| TODO | File | Test |
| --- | --- | --- |
| 1a, 1b | `elfdesk/sessions.py` | `pytest tests/test_task01_tokens.py` |
| 2a, 2b | `elfdesk/sessions.py` | `pytest tests/test_task02_chat_list.py` |

Quick look: `python -m elfdesk.sessions`

## Step 2. Save every chat (checkpointer)

| TODO | File | Test |
| --- | --- | --- |
| 3 | `elfdesk/checkpointer.py` | `pytest tests/test_task03_checkpointer.py` |

## Step 3. Keep the prompt small (trim and summary)

| TODO | File | Test |
| --- | --- | --- |
| 4 | `elfdesk/context.py` | `pytest tests/test_task04_trim.py` |
| 5 | `elfdesk/context.py` | `pytest tests/test_task05_summarise.py` |

## Step 4. Remember the user across chats (store)

| TODO | File | Test |
| --- | --- | --- |
| 6 | `elfdesk/store.py` | `pytest tests/test_task06_store.py` |
| 7a, 7b | `elfdesk/memories.py` | `pytest tests/test_task07_memories.py` |
| 8a, 8b, 8c | `elfdesk/tools.py` | `pytest tests/test_task08_tools.py` |

After TODO 6, load Holly's saved memories: `python -m scripts.seed_memories`

## Step 5. Wire it into the agent

| TODO | File | Test |
| --- | --- | --- |
| 9a, 9b | `elfdesk/graph.py` | `pytest tests/test_task09_graph.py` |

**The app runs now.** Open two terminals:

```
python api.py
streamlit run app.py
```

Try this:

1. "My niece Maya is 7 and loves dinosaurs. Keep each gift under 1,500." Maya appears under Long-term memory.
2. "Show me gifts for Maya." then "Add the first one for Maya." The gift appears in the sack.
3. Click **New chat** and ask "What should I get Maya?" The new chat still knows Maya.
4. Send about 8 more messages in one chat. A summary appears under the chat.
5. Sign in as `holly@example.com` and start a new chat: "What should I get Arjun?" It already knows Arjun, her budget and her sack.

## Step 6. Forget me

| TODO | File | Test |
| --- | --- | --- |
| 10a, 10b | `elfdesk/forget.py` | `pytest tests/test_task10_forget.py` |

In the app, sign in as `ivy@example.com`, chat a little, then click **Forget me**. The sign-in screen shows what was deleted and that nothing is left. Run `python -m scripts.seed` to bring the demo data back.

## Step 7. Run the test scenario

```
python -m scripts.run_scenario
```

It sends the same 12 messages every learner sends, then checks every memory layer. Open `RUN_REPORT.md` next to `TEST_SCENARIO.md`:

- Every **CODE** check must pass. A failing one names the TODO to fix.
- A **MODEL** check depends on the model. Read that step in the report, fix your tool if it saved the wrong thing, and run again.
- Add `--keep` to stop before Forget me, then sign in as `scenario@example.com` to look at the data.

## Step 8. Finish and submit

```
pytest
python -m scripts.grade
```

1. Fill in `DESIGN.md` (set the values in `.env` first, then run the tests again).
2. Run `git status`. `.env` must not be listed. `RUN_REPORT.md` must be.
3. Push to a **public** GitHub repo and share the link on the submission post.

## When a test fails

| You see | Usually means |
| --- | --- |
| `NotImplementedError: TODO 3 is not done yet` | That TODO is still blank |
| `assert ... ttl ...` | You forgot the expiry, or used the wrong unit (seconds vs minutes) |
| `ResponseError: unknown command 'FT...'` | Your Redis is not Redis 8. Use Redis Cloud |
| `relation "gifts" does not exist` | Run `python -m scripts.seed` |
| `WARNING: code outside the TODO blocks was changed` | Undo edits outside the markers (`git diff` shows them) |
