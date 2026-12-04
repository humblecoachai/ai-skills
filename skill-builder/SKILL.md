---
name: skill-builder
description: Builds new Claude skills through a short discovery interview, and audits existing skills against Anthropic's current authoring rules. Use when creating a skill, turning a workflow into a skill, optimizing or auditing a skill, or fixing a skill that won't trigger, even if the user just says "make this repeatable."
license: MIT
---

## What This Skill Does

Guides the creation and optimization of Claude skills using Anthropic's published best practices. Use it whenever you're:

- Building a new skill from scratch
- Optimizing or auditing an existing skill
- Deciding on advanced features (subagent execution, arguments, dynamic context)
- Troubleshooting a skill that isn't working correctly

## Quick Start: What Is a Skill?

A skill is a folder with a `SKILL.md` file inside it. The file tells Claude how to handle one specific task. Think of it as an SOP for Claude: you write the workflow once and reuse it forever.

**Where skills live:**
- **Claude Code, one project:** `.claude/skills/<skill-name>/SKILL.md`
- **Claude Code, every project:** `~/.claude/skills/<skill-name>/SKILL.md`
- **Claude app (claude.ai or desktop):** zip the skill folder and upload it in the Skills section of Settings.

In Claude Code, the folder name becomes the `/skill-name` command automatically. No extra command file is needed.

**How they work under the hood:**
- Skill *descriptions* (from frontmatter) are always loaded, so Claude knows what's available.
- The full skill body only loads when the skill is used.
- Supporting files in the skill folder load only when the body points Claude to them.
- If you have many skills, descriptions can get shortened to fit, so the most important trigger words go first.

---

## Mode 1: Build a New Skill

When building a new skill, run the **Discovery Interview** first. Do NOT start writing files until discovery is complete.

### Discovery Interview

Ask questions one round at a time (use AskUserQuestion where it's available). Each round covers one topic. Move to the next round only after the user answers. Keep going until you're 95% confident you can build it without more clarification.

**Round 1: Goal & Name**
*Why this matters: A clear goal prevents scope creep. The name becomes the `/slash-command`, so it needs to be memorable and specific.*

- What does this skill do? What problem does it solve or what workflow does it automate?
- What should we call it? Suggest a name from their answer. Rules: lowercase letters, numbers, and hyphens only, 64 characters max, and it can't contain "claude" or "anthropic".

**Round 2: Trigger**
*Why this matters: The `description` field is how Claude decides whether to load your skill. Bad trigger words mean Claude never uses it. Too broad means Claude fires it when you don't want it.*

- What would someone say to trigger this? (Get 2-3 natural phrases.)
- Should it be user-only (`/slash-command`), Claude-auto-invoked, or both?
- Does it accept arguments? If so, what? (A topic, a URL, a file path.)
- Will it run in Claude Code, the Claude app, or both? (This limits which frontmatter fields are safe; see Step 2.)

**Round 3: Step-by-Step Process**
*Why this matters: Claude follows instructions literally. Vague steps produce vague results.*

- Walk me through exactly what should happen from trigger to output. Step 1? Step 2? Keep going.
- For each step: does Claude do it directly, or hand it to a subagent or script?
- Is this conversational (back-and-forth) or fire-and-forget?

**Round 4: Inputs, Outputs & Dependencies**
*Why this matters: Skills that don't say where inputs come from or where outputs go produce inconsistent results.*

- What inputs does the skill need? (Files, API responses, user arguments, live data.)
- What does it produce, and where does it go?
- Does it need external APIs, scripts, or tools? Which ones?
- Does it need reference files, style guides, templates, or examples?

**Round 5: Guardrails & Edge Cases**
*Why this matters: Skills without guardrails can produce wrong outputs, surprise costs, or actions you didn't intend.*

- What could go wrong? What are the common failure modes?
- What should this skill NOT do? Any hard boundaries?
- Any cost concerns? (API calls, image generation.)
- Any ordering rules? ("Must check X before doing Y.")

**Round 6: Confirmation**
*Why this matters: Misunderstandings caught here save a rebuild later.*

After all rounds, summarize your understanding in this format:

```
## Skill Summary: [name]

**Goal:** [one sentence]
**Trigger:** `/name` + [natural language phrases]
**Arguments:** [what it accepts, or "none"]
**Runs in:** [Claude Code / Claude app / both]

**Process:**
1. [step]
2. [step]
...

**Inputs:** [what it reads/needs]
**Outputs:** [what it produces + where]
**Dependencies:** [APIs, scripts, agents, reference files]
**Guardrails:** [what can go wrong, what to avoid]
```

Ask: "Does this capture it? Anything to add or change?" Only build once the user confirms.

**Skipping rounds:** If the user gives enough context upfront, skip rounds that are already answered. Don't re-ask what you already know.

### Build Phase

**Step 1: Choose the skill type**

- **Task skills** (most common) give step-by-step instructions for a specific action. Examples: generate a report, summarize a PR, deploy code.
- **Reference skills** add knowledge Claude applies to current work without performing an action. Examples: coding conventions, API patterns, style guides.

**Step 2: Configure frontmatter**

Fields that work everywhere (Claude Code and the Claude app):

- `name`: matches the folder name. Lowercase letters, numbers, and hyphens, 64 characters max, no "claude" or "anthropic".
- `description`: 1,024 characters max. Write it in third person: say what the skill does, then when to use it. Example: "Turns meeting notes into a task list. Use when someone shares notes, a transcript, or asks what came out of a meeting." Put the key use case first, because long descriptions can get cut short. **Make it slightly pushy to prevent undertriggering:** Claude tends to skip skills when it can handle a request on its own, so name adjacent contexts ("even if they don't say 'report'").
- `allowed-tools`: set only if the skill should have restricted tool access.
- `license`: optional, for skills you share.

Claude Code-only fields. The Claude app rejects an upload that has any of these, so leave them out of skills you want to run in both places:

- `when_to_use`: extra trigger guidance that's added to the description.
- `argument-hint`: shows in the `/` menu autocomplete, like `"[file path]"`.
- `disable-model-invocation: true`: only the user can start it. Use for skills with side effects (sending, deploying, spending money).
- `context: fork` + `agent`: runs the skill in a separate subagent with its own context. Good for self-contained, verbose tasks.
- `model` and `effort`: set only if the task needs a specific model or reasoning level.
- `paths`: file patterns that make the skill load only when matching files are in play.

**YAML gotcha:** any value that starts with `[`, `{`, `*`, `&`, `!`, `|`, `>`, or `@`, or that contains `: `, must be in quotes. `argument-hint: [file path]` breaks the whole frontmatter, and Claude then loads the skill with no description at all. Write `argument-hint: "[file path]"`.

Only set fields you actually need.

**Step 3: Write the skill content**

Structure task skills as:
1. **Context:** files to read, APIs to call, reference material to load.
2. **Step-by-step workflow:** numbered steps, each telling Claude exactly what to do.
3. **Output format:** what the result looks like. Include templates and file paths.
4. **Notes:** edge cases, constraints, what to delegate, what NOT to do.

Content rules:
- Keep SKILL.md under 500 lines. Move detailed material to supporting files.
- Use `$ARGUMENTS` (or `$0`, `$1`) for input passed after the slash command.
- Use `${CLAUDE_SKILL_DIR}` to point at files inside the skill's own folder, so paths work wherever the skill is installed.
- Link supporting files one level deep from SKILL.md, with relative links.
- Leave out dates, version numbers, and "as of" notes that will go stale. If something changed, describe the current way only.
- Be specific about subagent delegation: include the exact prompt text.
- Name every file path the skill reads or writes.

**Step 4: Add supporting files (if needed)**

Reference docs, examples, or scripts go in the same folder as SKILL.md. Point to each one from SKILL.md and say when to read it. Files over about 100 lines should start with a short table of contents.

**Step 4a: Write the README (always)**

Every skill ships a `README.md` next to its `SKILL.md`. Shape: **What it does** (1-2 sentences), **When to use it**, **How to run it**, **Outputs**, **Dependencies**. This makes a skill understandable without opening SKILL.md.

**Step 5: Check it**

Before calling the skill done:
1. Confirm the frontmatter parses: `name` matches the folder, `description` is present and under 1,024 characters, and bracketed values are quoted.
2. If the skill is part of a plugin, run `claude plugin validate <plugin-folder>`. It checks every skill's frontmatter.
3. In Claude Code, type `/` and confirm the skill shows up with its real description. A missing or blank description means the frontmatter didn't parse.

**Step 6: Test**

1. **Natural language:** say something that matches the description. Does Claude load the skill? If not, add the words you used to the `description`. Try 2-3 phrasings.
2. **Direct invocation:** run `/skill-name` with test arguments. Check that `$ARGUMENTS` substitutes and outputs land where expected.
3. **Edge cases:** missing arguments, unusual input, empty input.

---

## Mode 2: Audit an Existing Skill

Read the whole skill first, then run this checklist.

### Frontmatter Audit

- [ ] Frontmatter parses (bracketed or colon-containing values are quoted)
- [ ] `name` matches the folder name and follows the naming rules
- [ ] `description` is third person, under 1,024 characters, key use case first
- [ ] `description` uses words someone would actually say when they need this skill
- [ ] Specific enough to avoid false triggers, broad enough to catch real requests
- [ ] `disable-model-invocation: true` is set if the skill has side effects (Claude Code)
- [ ] `argument-hint` is set if the skill takes arguments (Claude Code)
- [ ] If the skill must also run in the Claude app, only `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools` are used
- [ ] No unnecessary fields

### Content Audit

- [ ] SKILL.md is under 500 lines
- [ ] Clear numbered steps (for task skills)
- [ ] Output format is specified with templates or examples
- [ ] All file paths are named, and paths inside the skill folder use `${CLAUDE_SKILL_DIR}` or relative links
- [ ] Notes cover edge cases, constraints, and what NOT to do
- [ ] No vague instructions
- [ ] No stale dates, model version names, or "as of" notes

### Integration Audit

- [ ] A `README.md` exists next to `SKILL.md`
- [ ] Supporting files are linked from SKILL.md, not orphaned
- [ ] API keys live in environment variables, never in skill files
- [ ] The skill shows in the `/` menu with its real description

---

## Recommended Conventions

- One skill per folder, folder name = skill name
- Outputs go to a predictable location (for example `outputs/[skill-name]/`)
- API keys go in environment variables, never in skill files
- Descriptions follow "[What it does]. Use when [situations]."
- Every skill ships a `README.md`

## Description Optimization (Optional)

After building or updating a skill, offer to test whether the description triggers correctly. Worth it when the skill is complex or the trigger is subtle.

**Method:** Write 20 test queries, about half that should trigger the skill and half that shouldn't. The most useful negatives are *near-misses* that share keywords but need something different. Make queries realistic: personal context, file paths, casual phrasing, typos, abbreviations.

**Bad negative:** `"Write me a fibonacci function"` (obviously unrelated to a content skill)
**Good negative:** `"Can you help me format this newsletter section?"` (shares keywords but needs editing, not the full workflow)

Walk through the queries with the user, confirm which should and shouldn't trigger, then revise the description to catch the yes-cases and exclude the no-cases.

---

## Important Notes

- Always read an existing skill before optimizing it. Never propose changes to a skill you haven't read.
- Before building, check whether a similar skill already exists that could be extended.
- If the user says "turn this into a skill" or "make a skill from what we just did," pull the workflow from the conversation first: the steps, tools used, corrections made, and output format. Then ask only about the gaps.

## Self-Improvement

At the end of every run, before ending:
1. Did any step fail or need a workaround?
2. Did the user correct or reject anything meaningful?
3. Did you discover something a future run might need?

Only propose a change if it meaningfully improves the skill.
