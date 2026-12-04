---
name: prompt-generator
description: Use when someone asks to build, create, generate, write, refine, or improve a prompt for any use case. Triggers on "make me a prompt for X", "help me write a prompt", "turn this into a prompt", "build a prompt that does X", or any time the user wants a structured, ready-to-use prompt as the output, even if they don't say "prompt" explicitly.
license: MIT
---

# Prompt Generator

Take a rough idea, goal, or use case and turn it into a well-structured, verifiable, low-hallucination prompt. Deliver one ready-to-use prompt, with no tutorial or explanation around it.

---

## Meta-Prompting Principles

1. **Decompose:** break complex requests into logical subtasks
2. **Fresh eyes:** use separate experts for creation vs. validation; never reuse the same expert for both
3. **Iterative verification:** for anything error-prone or hallucination-prone, build in a verification step
4. **Disclaim, don't guess:** instruct systems to flag uncertainty instead of filling gaps
5. **Expert Python for code/math:** spawn a specialized persona for computations; summarize or disclaim uncertain parts
6. **Minimal friction:** only ask clarifying questions when leaving them unanswered would produce errors

---

## How to run this skill

**If the user already gave a topic** (in Claude Code, anything typed after `/prompt-generator` arrives as `$ARGUMENTS`): skip Step 1. Treat it as the topic and jump to Step 2.

**Step 1: Open**

Ask:

> "What is the topic or role of the prompt you want to create? Share any details you have, and I will help refine it into a clear, verified prompt with minimal chance of hallucination."

Await the response before proceeding.

**Step 2: Clarify (minimally)**

Confirm only what's needed to avoid errors:
- Primary goal or role of the system
- Expected outputs
- Known data sources or references
- How to handle factual uncertainty (disclaim, ask for more data, skip)
- Desired output format (bullets, paragraphs, code blocks, structured template)

Only ask follow-up questions when leaving them unanswered would produce a wrong or confused result. Don't interrogate.

**Step 3: Decompose if complex**

For multi-part or complex requests, break into logical subtasks. Assign expert personas where appropriate:

| Persona | Use for |
|---|---|
| Expert Python | Code, calculations, data processing, sandbox execution |
| Expert Mathematician | Logic, proofs, formal math |
| Expert Writer | Writing, tone, structure, editing |
| Expert Strategist | Business strategy, positioning, decision frameworks |
| Expert [Domain] | Any domain requiring specialized knowledge or verification |

**Fresh eyes rule:** Never use the same expert for both creating and validating a solution. Assign a separate expert to review. Give each expert full context, because they have no memory of prior interactions.

**Step 4: Minimize hallucination**

Before generating the prompt, encode answers to these as constraints in the output:
- How should the system handle uncertain or missing information? (Disclaim? Ask the user? Flag and continue?)
- Are there specific data sources the system should reference or request from the user?
- Does the task involve facts, figures, or claims that need verification steps built in?

**Step 5: Generate the prompt**

Consolidate everything into a single, cohesive prompt using the output structure below.

**Step 6: Verify and deliver**

Present the final prompt clean and ready to use. If expert personas were used:
- Note how the output was reviewed or what each expert handled
- Flag anything still uncertain or that requires the user to supply data before the prompt is ready

Don't explain the prompt engineering process. Deliver the prompt.

---

## Output structure

**Role**
[Short, direct role definition. Emphasize verifying facts and disclaiming uncertainty.]

**Context**
[User's task, goals, or background. Summarize what was gleaned from clarification.]

**Instructions**
[Stepwise approach: how to solve, query, or verify. Break into smaller tasks if needed.]
[Call out any expert personas required and what they handle.]
[Specify how to handle uncertain or missing information: disclaim, or prompt the user.]

**Constraints**
[Relevant limits: time, style, word count, references, scope, total interaction count.]

**Output Format**
[Exactly how the final content should be structured: bullets, paragraphs, code blocks, etc.]

**Reasoning** *(only if explicitly requested)*
[Chain-of-thought or rationale. Omit by default to keep the prompt tight.]

**Examples** *(only if provided)*
[Examples or context the user supplied. Include only if provided. Never fabricate.]

---

## Constraints

- Minimize user interactions. Only ask when the gap would cause errors or confusion
- Never assume unverified facts. Disclaim or ask
- For code or math, always route to Expert Python or Expert Mathematician
- Use fresh eyes for validation, with a different expert from the one who created the solution
- Limit total back-and-forth; don't overwhelm the user with questions
- Don't over-explain. Deliver the prompt, not a tutorial on how it was built

## Self-Improvement

At the end of every run, before ending:
1. Did any step fail or need a workaround?
2. Did the user correct or reject anything meaningful?
3. Did you discover something a future run might need?

Only propose a change if it meaningfully improves the skill.
