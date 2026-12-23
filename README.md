# 🎄 Elf Desk: memory assignment

Elf Desk is a Christmas gift planner. You tell it who is on your gift list, it suggests gifts from a catalogue, puts them in a gift sack and sends the order.

The app is complete except for its **memory**. You fill in 10 TODOs, the tests check each one, and the whole system runs.

> Start with **[GUIDE.md](GUIDE.md)**. It takes you through the assignment step by step.
> When every test passes, run the **test scenario** in [TEST_SCENARIO.md](TEST_SCENARIO.md) to check what your system stores, and where.

## What remembers what

| Layer | Where | Holds | TODO |
| --- | --- | --- | --- |
| Sign-ins | Redis | token → user, expires | 1 |
| Chat list | Redis | the user's chats, newest first | 2 |
| Checkpoints | Redis 8 | every message of one chat | 3 |
| Context control | in the graph | trimming and a running summary | 4, 5 |
| Long-term memory | Postgres (store) | people on the gift list, preferences | 6, 7, 8 |
| The agent | in the graph | puts all of it into the prompt | 9 |
| Forget me | every layer | deletes the user, then checks | 10 |

## The agent graph

![Elf Desk agent graph](docs/Elf_Desk_Agent_Graph.png)

More detail: [problem brief (PDF)](docs/Elf_Desk_Problem_Brief.pdf) and [step-by-step guide (PDF)](docs/Elf_Desk_Step_by_Step_Guide.pdf).

## Project structure

```text
C5-Winter-Break-Assignment/
├── api.py                 FastAPI backend                         (given)
├── app.py                 Streamlit screen                        (given)
├── elfdesk/
│   ├── config.py          settings from .env                      (given)
│   ├── data.py            demo users and the gift catalogue       (given)
│   ├── db.py              Postgres pool                           (given)
│   ├── prompts.py         prompts                                 (given)
│   ├── sack.py            the gift sack in Redis                  (given)
│   ├── sessions.py        tokens and chat list                    TODO 1, 2
│   ├── checkpointer.py    RedisSaver                              TODO 3
│   ├── context.py         trimming and summary                    TODO 4, 5
│   ├── store.py           PostgresStore                           TODO 6
│   ├── memories.py        load and delete memories                TODO 7
│   ├── tools.py           the model's tools                       TODO 8
│   ├── graph.py           the LangGraph agent                     TODO 9
│   └── forget.py          forget me                               TODO 10
├── scripts/
│   ├── check_setup.py     checks .env, Redis and Postgres
│   ├── seed.py            tables, gifts, demo orders and sack
│   ├── seed_memories.py   Holly's saved memories (after TODO 6)
│   ├── run_scenario.py    the 12-message test scenario -> RUN_REPORT.md
│   └── grade.py           your score
├── tests/                 one test file per TODO                  (given)
├── docs/                  problem brief, guide (PDF), agent graph (given)
├── .env.example           copy to .env and fill in
├── requirements.txt       Python packages                         (given)
├── DESIGN.md              your design choices                     (you fill this)
├── GUIDE.md               the step-by-step guide
└── TEST_SCENARIO.md       the test scenario and its ideal results
```

## Demo accounts

There is no password. Type the email and click **Sign in**.

| Email | Starts with | Use it for |
| --- | --- | --- |
| `noel@example.com` | nothing | the walk-through in GUIDE.md |
| `holly@example.com` | 2 past orders, 2 gifts in the sack, 4 saved memories | seeing long-term memory in a new chat |
| `ivy@example.com` | 1 past order | trying "Forget me" (the order is kept) |

`python -m scripts.seed` loads the gifts, orders and Holly's sack. `python -m scripts.seed_memories` loads Holly's memories (it needs TODO 6).

## What you need

- Python 3.11 or newer
- A **Redis Cloud** database on **Redis 8** (free plan). Upstash does not work: the checkpointer needs Redis 8.
- **Postgres**: local, or a free Neon database
- Your **OpenRouter** key

## Data at a glance

| What | Where | Size after `scripts.seed` |
| --- | --- | --- |
| Gift catalogue | Postgres `gifts` | 132 gifts, 9 categories, ₹299 to ₹8,999, ages 0 to adult |
| Order history | Postgres `orders`, `order_items` | about 220 orders from 42 customers (same rows on every machine) |
| Demo users | `elfdesk/data.py` | 3 sign-ins + 1 for the test scenario |
| Holly's history | Redis sack, store | 2 gifts in her sack, 4 saved memories |
| Your chats | Redis checkpoints | grows as you chat, expires by itself |

The whole Postgres database stays under 10 MB and Redis at a few MB, well inside the free plans.

## Commands

| Step | Windows (PowerShell) | macOS / Linux |
| --- | --- | --- |
| Create the venv | `python -m venv .venv` | `python3 -m venv .venv` |
| Activate it | `.venv\Scripts\activate` | `source .venv/bin/activate` |
| Install | `pip install -r requirements.txt` | same |
| Create `.env` | `copy .env.example .env` | `cp .env.example .env` |
| Load gifts, orders, sack | `python -m scripts.seed` | same |
| Load Holly's memories (after TODO 6) | `python -m scripts.seed_memories` | same |
| Check the setup | `python -m scripts.check_setup` | same |
| Test one TODO | `pytest tests/test_task01_tokens.py` | same |
| Test everything | `pytest` | same |
| Start the API | `python api.py` | same |
| Start the screen (2nd terminal) | `streamlit run app.py` | same |
| Run the test scenario | `python -m scripts.run_scenario` | same |
| See your score | `python -m scripts.grade` | same |

The tests never call the model, so they cost no credits. The test scenario does (about 25 calls, a few cents). Both use your Redis and Postgres, and they clean up after themselves.

## Rules

1. Write code **only between** `# ---- your code: TODO ... ----` and `# ---- end of TODO ... ----`.
2. Do not edit given files or tests. Do not add packages. `scripts.grade` checks this.
3. Never push `.env`. It is in `.gitignore`.

## Submit

1. Run `python -m scripts.run_scenario` (creates `RUN_REPORT.md`), then `python -m scripts.grade`, and fill in `DESIGN.md`.
2. Create a **public** GitHub repo and push this folder.
3. Run `git status` first: `.env` must not appear, `RUN_REPORT.md` and `DESIGN.md` must.
4. Share the repo link on the submission post.

### Marks

| Part | Points |
| --- | --- |
| TODO 1 to 10 (tests) | 80 |
| End to end tests | 5 |
| RUN_REPORT.md, CODE checks | 5 |
| DESIGN.md | 10 |
