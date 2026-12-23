# Design choices

Set each value in your `.env`, then explain it here in one or two lines.
There is no single right answer. A clear reason for Elf Desk's users is what counts.

**1. Sign-in lifetime.** `TOKEN_TTL_SECONDS = `
Why:

**2. Idle chat lifetime.** `CHAT_TTL_SECONDS = ` and `CHECKPOINT_TTL_MINUTES = `
Why (and why the two should match):

**3. Preference lifetime.** `PREFERENCE_TTL_MINUTES = `
Why preferences expire but people on the gift list do not:

**4. Context size.** `MAX_CONTEXT_TOKENS = `, `SUMMARY_AFTER = `, `KEEP_LAST = `
Why:

**5. One thing Elf Desk must never save as a memory, and why.**
