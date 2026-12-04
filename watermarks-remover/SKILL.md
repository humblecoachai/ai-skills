---
name: watermarks-remover
description: Strips technical AI watermark signals from text, documents, and images you wrote or were hired to write, through a local copy of the open-source watermarks-remover service. It works in three layers (invisible Unicode, statistical text patterns, and file metadata). Use when someone asks to clean, inspect, or strip watermarks or AI metadata from a file before it's published, and always pair it with a real human rewrite.
license: MIT
compatibility: Needs a terminal and the local watermarks-remover service. Works in Claude Code, Codex, Gemini CLI, Copilot, Cursor, and other agents that run shell commands. Not the Claude app.
---

# Watermarks Remover

Thin client. All processing runs in a local copy of the open-source watermarks-remover service at `http://127.0.0.1:8765`. The service must be running before this skill does anything. This skill wraps that project and isn't affiliated with it.

Trigger: `/watermarks-remover`

Service repo (setup instructions and its own license): `https://github.com/guillaumemeyer/watermarks-remover`

This removes technical watermark signals only. It does not replace a rewrite: a cleaned file is still AI-generated until a person rewrites it in their own voice.

---

## Layer reference

| Layer | What it strips | Notes |
|---|---|---|
| A | Invisible Unicode, exotic spaces, bidi markers, tag characters | Deterministic. No content change. Run on everything. |
| B | Statistical text watermarks: Google SynthID-Text, OpenAI provenance, open-LLM Kirchenbauer-style | Rewrites phrasing to shift token distributions. Review output before using. |
| File metadata | C2PA, EXIF, XMP from PNG/JPEG/SVG/PDF/DOCX/HTML/MD | Check whether non-AI metadata (dates, camera) matters before stripping all. |

---

## Step 1: service health check

```bash
WM="${WATERMARKS_SERVICE_URL:-http://127.0.0.1:8765}"
curl -sf "$WM/health" && echo "Service up" || echo "Service down, start it first"
```

If the service is down, stop and tell the user to start it (see Service startup note below).

---

## Step 2: inspect

Identify which layers are present before cleaning.

```bash
WM="${WATERMARKS_SERVICE_URL:-http://127.0.0.1:8765}"
FILE="path/to/file.md"
B64=$(python -c "import base64,sys; print(base64.b64encode(open(sys.argv[1],'rb').read()).decode())" "$FILE")
curl -sf -X POST "$WM/inspect" \
  -H "Content-Type: application/json" \
  -d "{\"file\":\"$B64\"}"
```

---

## Step 3: clean

### Layer A only (always safe, run on everything)

```bash
WM="${WATERMARKS_SERVICE_URL:-http://127.0.0.1:8765}"
FILE="path/to/file.md"
B64=$(python -c "import base64,sys; print(base64.b64encode(open(sys.argv[1],'rb').read()).decode())" "$FILE")
RESULT=$(curl -sf -X POST "$WM/clean" \
  -H "Content-Type: application/json" \
  -d "{\"file\":\"$B64\",\"options\":{\"nfkc\":true,\"aggressive_homoglyphs\":true}}")
python -c "import base64,json,sys; d=json.loads(sys.argv[1]); open(sys.argv[2],'wb').write(base64.b64decode(d['file']))" "$RESULT" "$FILE"
```

### Layer A + B (text going out under your name or a client's)

Same as above, with `"also_layer_a_text":true` added to options:

```bash
-d "{\"file\":\"$B64\",\"options\":{\"nfkc\":true,\"aggressive_homoglyphs\":true,\"also_layer_a_text\":true}}"
```

Layer B changes phrasing. Review the output before using it.

### File metadata strip (images and documents before sending to clients)

```bash
-d "{\"file\":\"$B64\",\"options\":{\"strip_all_metadata\":true}}"
```

Use `"keep_non_ai_metadata":true` to preserve non-AI EXIF data (camera info, creation dates).

---

## Service startup note

If the health check failed, the user clones the service repo once, then runs this in a terminal and leaves it open:

```bash
cd path/to/watermarks-remover
python service/scripts/server.py --host 127.0.0.1 --port 8765
```

The path is wherever the repo was cloned. The terminal must stay open while the service runs. If the service's own README gives a different start command, follow that one. Keep it bound to `127.0.0.1` so it isn't reachable from other machines.

---

## Ethics

Only for content the user wrote or was hired to write. Removing watermarks does not make AI-generated text human-written. A real rewrite in the person's own words runs after this, not instead of it. Never use it to pass off AI work as human where that's against the rules (school, contests, publications or employers that ban AI), and never tell anyone that a cleaned file proves a human wrote it.

## Self-Improvement

At the end of every run, before ending:
1. Did any step fail or need a workaround?
2. Did the user correct or reject anything meaningful?
3. Did you discover something a future run might need?

Only propose a change if it meaningfully improves the skill.
