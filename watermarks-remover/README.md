# Watermarks Remover

**What it does:** Strips technical AI watermark signals from text, documents, and images you wrote or were hired to write. It cleans invisible Unicode, flattens statistical text patterns, and strips file metadata, through a local copy of the open-source [watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) service.

**When to use it:** Before publishing or sending AI-assisted work that's going out under your name or a client's, after you've confirmed you're allowed to use AI for it.

**How to run it:** `/watermarks-remover path/to/file` in Claude Code, or ask your coding agent to "remove watermarks from path/to/file" in Codex, Gemini CLI, Copilot, or Cursor. It needs a terminal, so it doesn't run in the Claude app.

**Outputs:** A cleaned copy of the text or file, with a before and after check.

**Dependencies:** The watermarks-remover service, cloned and running at `http://127.0.0.1:8765`. If it isn't running, the skill says so and how to start it. That service is a separate project with its own license; this skill only calls it.

**What it never does:** Replace a real rewrite in your own words, or make AI work count as human-written where AI isn't allowed.
