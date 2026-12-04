# Skill Builder

**What it does:** Builds new Claude skills from scratch through a short interview, or audits an existing skill against Anthropic's current authoring rules. Two modes in one skill.

**When to use it:** "Create a skill," "make a skill," "turn this into a skill," "audit this skill," or a skill that isn't triggering right.

**How to run it:** `/skill-builder` in Claude Code, or just ask for a new skill in the Claude app once it's uploaded.

**Mode 1, build:** a discovery interview (goal and name, trigger phrases, step-by-step process, inputs and outputs, guardrails, confirmation), then it writes `SKILL.md` and `README.md` and checks that the frontmatter loads.

**Mode 2, audit:** a checklist over frontmatter, content, and setup for any existing skill, including which fields break uploads to the Claude app.

**Outputs:** `.claude/skills/[name]/SKILL.md` and `README.md` (or wherever you keep your skills).

**Dependencies:** None. It always reads an existing skill fully before proposing changes, and checks whether a similar skill already exists before building a new one.
