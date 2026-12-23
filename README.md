<p align="center">
  <img src="docs/images/hero.png" width="100%" alt="Elf Desk: a Christmas gift planner that works, except it can't remember anything. You build its memory.">
</p>

<p align="center">
  <a href="#quick-start"><img src="docs/images/nav-start.png" width="18%" alt="Quick start"></a>
  <a href="#the-10-todos"><img src="docs/images/nav-todos.png" width="18%" alt="The 10 TODOs"></a>
  <a href="#commands"><img src="docs/images/nav-commands.png" width="18%" alt="Commands"></a>
  <a href="#stuck"><img src="docs/images/nav-stuck.png" width="18%" alt="I'm stuck"></a>
  <a href="#submit"><img src="docs/images/nav-submit.png" width="18%" alt="Submit"></a>
</p>

Fill in **10 TODOs** across 8 files. Each one has its own test. Green means move on.

> [!TIP]
> **New here?** Open the **[step-by-step guide (PDF)](docs/Elf_Desk_Step_by_Step_Guide.pdf)** and keep it beside you. It walks you through every TODO.

## Your path

Click a card to jump to that step.

<p align="center">
  <a href="GUIDE.md#step-0-set-up-15-min"><img src="docs/images/step-0.png" width="32%" alt="Step 0: Set up"></a>
  <a href="GUIDE.md#step-1-sign-ins-and-chat-list-redis"><img src="docs/images/step-1.png" width="32%" alt="Step 1: Redis basics, TODO 1 and 2"></a>
  <a href="GUIDE.md#step-2-save-every-chat-checkpointer"><img src="docs/images/step-2.png" width="32%" alt="Step 2: Save every chat, TODO 3"></a>
  <a href="GUIDE.md#step-3-keep-the-prompt-small-trim-and-summary"><img src="docs/images/step-3.png" width="32%" alt="Step 3: Shrink the prompt, TODO 4 and 5"></a>
  <a href="GUIDE.md#step-4-remember-the-user-across-chats-store"><img src="docs/images/step-4.png" width="32%" alt="Step 4: Remember people, TODO 6, 7 and 8"></a>
  <a href="GUIDE.md#step-5-wire-it-into-the-agent"><img src="docs/images/step-5.png" width="32%" alt="Step 5: Wire the agent, TODO 9. The app runs now."></a>
  <a href="GUIDE.md#step-6-forget-me"><img src="docs/images/step-6.png" width="32%" alt="Step 6: Forget me, TODO 10"></a>
  <a href="GUIDE.md#step-7-run-the-test-scenario"><img src="docs/images/step-7.png" width="32%" alt="Step 7: Run the test scenario"></a>
  <a href="GUIDE.md#step-8-finish-and-submit"><img src="docs/images/step-8.png" width="32%" alt="Step 8: Submit"></a>
</p>

## What you are building

<p align="center">
  <img src="docs/images/memory-map.png" width="100%" alt="Memory map. Redis holds sign-ins (TODO 1) and the chat list (TODO 2). Redis 8 holds checkpoints (TODO 3), trimmed and summarised (TODO 4, 5). Postgres holds people and preferences (TODO 6, 7, 8). The agent puts it into one prompt (TODO 9). Forget me clears every layer (TODO 10).">
</p>

<details>
<summary><b>See the agent graph</b></summary>
<br>

![The Elf Desk agent graph](docs/Elf_Desk_Agent_Graph.png)

</details>

## Quick start

**You need:** Python 3.11+, [Redis Cloud](https://redis.io/cloud/) on **Redis 8**, Postgres (local or [Neon](https://neon.tech)) and an [OpenRouter](https://openrouter.ai) key. The free Redis and Neon plans are enough.

**1. Get the code and install**

```bash
git clone https://github.com/aditya-ag26/C5-Winter-Break-Assignment.git
cd C5-Winter-Break-Assignment
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

<details>
<summary><b>On Windows? Use this instead</b></summary>

```powershell
git clone https://github.com/aditya-ag26/C5-Winter-Break-Assignment.git
cd C5-Winter-Break-Assignment
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

</details>

**2. Open `.env`** and fill in `OPENROUTER_API_KEY`, `REDIS_URL` and `DATABASE_URL`.

**3. Load the data and check**

```bash
python -m scripts.seed
python -m scripts.check_setup
```

Every line says **OK**? Start with TODO 1.

> [!WARNING]
> Upstash does not work here. The checkpointer needs Redis 8.

## The 10 TODOs

Open the file, search for the TODO's name, write your code between the markers, run its test.

| TODO | Build | Open | Test |
| :---: | --- | --- | --- |
| **1** | Sign-in tokens | [sessions.py](elfdesk/sessions.py) | [test_task01_tokens](tests/test_task01_tokens.py) |
| **2** | Chat list | [sessions.py](elfdesk/sessions.py) | [test_task02_chat_list](tests/test_task02_chat_list.py) |
| **3** | Checkpointer | [checkpointer.py](elfdesk/checkpointer.py) | [test_task03_checkpointer](tests/test_task03_checkpointer.py) |
| **4** | Trimming | [context.py](elfdesk/context.py) | [test_task04_trim](tests/test_task04_trim.py) |
| **5** | Summary | [context.py](elfdesk/context.py) | [test_task05_summarise](tests/test_task05_summarise.py) |
| **6** | Long-term store | [store.py](elfdesk/store.py) | [test_task06_store](tests/test_task06_store.py) |
| **7** | Load and delete memories | [memories.py](elfdesk/memories.py) | [test_task07_memories](tests/test_task07_memories.py) |
| **8** | Memory tools | [tools.py](elfdesk/tools.py) | [test_task08_tools](tests/test_task08_tools.py) |
| **9** | The agent 🎉 *app runs* | [graph.py](elfdesk/graph.py) | [test_task09_graph](tests/test_task09_graph.py) |
| **10** | Forget me | [forget.py](elfdesk/forget.py) | [test_task10_forget](tests/test_task10_forget.py) |

> [!IMPORTANT]
> Write **only between the TODO markers**. Do not edit given files or tests, and do not add packages. The grader checks.

## Commands

| I want to | Run |
| --- | --- |
| Test one TODO | `pytest tests/test_task01_tokens.py` |
| Test everything | `pytest` |
| Load Holly's memories (after TODO 6) | `python -m scripts.seed_memories` |
| Start the app (after TODO 9) | `python api.py`, then `streamlit run app.py` in a second terminal |
| Run the test scenario | `python -m scripts.run_scenario` |
| See my score | `python -m scripts.grade` |

Tests are free. The test scenario makes about 25 model calls, a few cents.

<details>
<summary><b>Demo accounts</b> (no password, just the email)</summary>

| Sign in as | Starts with | Use it to |
| --- | --- | --- |
| `noel@example.com` | nothing | follow the guide |
| `holly@example.com` | 2 orders, 2 gifts in the sack, 4 memories | see memory work in a new chat |
| `ivy@example.com` | 1 order | try **Forget me** (the order is kept) |

</details>

<details>
<summary><b>What is in each folder</b></summary>

| Where | What | You |
| --- | --- | --- |
| [elfdesk/](elfdesk) | the app's code, with the TODOs | **edit** 8 files |
| [DESIGN.md](DESIGN.md) | your design choices | **edit** |
| [scripts/](scripts) | seed, check, scenario, grade | **run** |
| [tests/](tests) | one test file per TODO | **run** |
| [api.py](api.py), [app.py](app.py) | the backend and the screen | **run** |
| [docs/](docs) | the guide and the problem brief | **read** |

</details>

<details>
<summary><b>What data gets loaded</b></summary>

- **132 gifts** in 9 categories, ₹299 to ₹8,999
- **About 220 past orders** from 42 customers, the same on every machine
- **Under 10 MB** in Postgres and a few MB in Redis, well inside the free plans

</details>

## Stuck?

| You see | Do this |
| --- | --- |
| `TODO 3 is not done yet` | That TODO is still blank. Fill it in |
| An assert about `ttl` | Add the expiry, or check the unit: seconds or minutes |
| `unknown command 'FT...'` | Your Redis is not Redis 8. Use Redis Cloud |
| `relation "gifts" does not exist` | Run `python -m scripts.seed` |
| `ModuleNotFoundError: elfdesk` | Go to the project folder and turn on `.venv` |
| The app says the API is not running | Start `python api.py` in another terminal |
| `code outside the TODO blocks was changed` | Undo those edits. `git diff` shows them |

A scenario check failed? See [which TODO to look at](TEST_SCENARIO.md#when-a-check-fails).

## Submit

<p align="center">
  <img src="docs/images/marks.png" width="100%" alt="100 points: TODO 1 to 10 are worth 80, end to end tests 5, RUN_REPORT.md code checks 5, DESIGN.md 10">
</p>

1. Run `python -m scripts.run_scenario`. It writes `RUN_REPORT.md`.
2. Fill in [DESIGN.md](DESIGN.md), then run `python -m scripts.grade`.
3. Create an empty **public** repo on GitHub and push your work to it:

   ```bash
   git remote set-url origin https://github.com/<you>/<repo>.git
   git add .
   git status
   git commit -m "Elf Desk memory assignment"
   git push -u origin main
   ```

4. Share your repo link on the submission post.

> [!CAUTION]
> Never push `.env`. Check `git status` before you commit: `.env` must not be listed, `RUN_REPORT.md` must be.

## All the docs

| Open | For |
| --- | --- |
| 📘 **[Step-by-step guide (PDF)](docs/Elf_Desk_Step_by_Step_Guide.pdf)** | every TODO explained, with hints and common mistakes |
| 🎯 **[Problem brief (PDF)](docs/Elf_Desk_Problem_Brief.pdf)** | what you are building and why |
| 🧭 **[GUIDE.md](GUIDE.md)** | the short version of the guide |
| ✅ **[TEST_SCENARIO.md](TEST_SCENARIO.md)** | the 12 messages and their ideal results |
| ✍️ **[DESIGN.md](DESIGN.md)** | your design choices, worth 10 points |
