# Specs

Each workshop step is described by a spec. The agent implements one spec at a time:

```
Implement specs/step-2-receipt-json.md
```

A spec says **what** the bot must do and how to check it. It does not dictate code line by line.
General rules (stack, style, verification) live in `AGENTS.md` and are not repeated here.

## Format

- **Goal** — one sentence: why this step exists
- **Behavior** — what behavior we expect this step to produce 
- **Implementation notes** — only what the agent cannot guess: contracts later steps will rely on, traps, defaults. Stack and style are in `AGENTS.md`
- **Out of scope** — what not to touch
- **Acceptance** — the step is done when all pass:
  - *Agent checks* — quick local commands the agent runs itself
  - *Manual checks* — other OSes, real Telegram chats; done by a human
