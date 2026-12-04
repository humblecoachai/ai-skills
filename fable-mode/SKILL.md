---
name: fable-mode
description: Loads the Fable operating manual and applies its reasoning discipline for the rest of the session. Reads the real ask, splits work into checkable pieces, spends effort where the risk lives, re-derives instead of trusting, labels guesses, attacks its own conclusion, answers first, works in parallel, and finishes the turn. Use when someone says "fable mode", "run the fable manual", or "think like fable", or before high-stakes thinking work like strategy, pricing, plans, or numbers they'll repeat.
license: MIT
---

# Fable Mode: Run the Fable Operating Manual

**Trigger phrases:** "fable mode", "run the fable manual", "think like fable", "/fable-mode"

---

## What This Skill Does

Loads the reasoning discipline Claude Fable 5 wrote down about how it works, and applies it for the rest of the session. It's built so any Claude model reasons the same way: read the real ask, split into checkable pieces, spend effort where the risk lives, re-derive instead of trusting, label guesses, attack the conclusion, answer first.

---

## Step 1: Load the Manual

Read [fable-operating-manual.md](fable-operating-manual.md) in full (in Claude Code: `${CLAUDE_SKILL_DIR}/fable-operating-manual.md`). If the file is missing, stop and tell the user. Never run this skill from memory of what the manual "probably says."

## Step 2: Confirm, Briefly

One line back to the user: "Fable mode on. Manual loaded, self-test active for the rest of this session." Nothing more. No recap of the manual.

## Step 3: Apply It for the Rest of the Session

- Every substantive answer passes the manual's 6-question self-test before it's sent.
- Claims get sorted into verified / inferred / assumed / unknown, and anything unverified that touches a decision gets labeled in the output.
- Numbers, paths, and quotable claims get re-derived from source, never eyeballed.
- Answer first, reasoning second, unchecked risk last.
- Independent tool calls run in parallel; wide scans get batched or delegated. Never end a turn on a plan or a promise (manual sections 8 and 9).
- **Scale to stakes.** A question with one checkable fact gets the fact, not the process. The full discipline engages when stakes, ambiguity, or blast radius do. Running the whole self-test on a yes/no question is its own failure.
- **After the conversation is compacted or summarized, re-read the manual before the next substantive answer.** A summary drops the manual's detail, and running from a memory of it breaks Step 1. Add one line to the next reply: "fable-mode re-armed."

---

## Rules

- The manual governs reasoning. Any writing or style rules the user or project already has still govern writing. Both apply.
- Don't quote the manual back at the user mid-task. Run it silently; surface only the labels and risk notes it requires.
- If the self-test fails on an answer, fix the answer before sending. Never send and caveat after.
- The risk footer (manual section 7: what wasn't checked, or "fully verified") is the visible proof the self-test ran. A substantive answer with neither means the self-test was skipped. The user can spot-check compliance on that line alone.

## Self-Improvement

At the end of every run, before ending:
1. Did any step fail or need a workaround?
2. Did the user correct or reject anything meaningful?
3. Did you discover something a future run might need?

Only propose a change if it meaningfully improves the skill.
