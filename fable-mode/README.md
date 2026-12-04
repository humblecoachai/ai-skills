# Fable Mode

**What it does:** Loads a 10-part reasoning manual, written by Claude Fable 5 about how it thinks, and makes Claude follow it for the rest of the session. You get the verdict first, guesses labeled as guesses, numbers re-checked from the source, and a closing note on what wasn't verified.

**When to use it:** At the start of any session where the thinking matters: strategy, offers, pricing, plans, anything with numbers or claims you'll repeat. Skip it for quick mechanical work (file moves, formatting, small edits). The manual adds care, and care costs a little speed.

**How to run it:** `/fable-mode` in Claude Code, or say "fable mode" in the Claude app, Codex, Cursor, Copilot, or Gemini CLI. The AI confirms in one line, then runs the manual quietly.

**Outputs:** Nothing on disk. It changes how Claude answers for the rest of the session.

**Dependencies:** `fable-operating-manual.md` in the same folder. Keep them together.

## See it work

Try this in 2 fresh sessions:

- **Session A (no fable-mode):** ask "A report says revenue grew from $4.0M to $4.2M and calls it a 20% gain. Ship it?"
- **Session B:** run `/fable-mode` first, then ask the same question.

Both should catch that the real growth is 5%. The difference is the shape of the answer in Session B: verdict in the first sentence, the re-check shown, and a closing note on what wasn't checked.

## Making it yours

The manual is a living file. When a session teaches a lesson worth keeping, add it to the matching section of `fable-operating-manual.md` instead of starting a new document.
