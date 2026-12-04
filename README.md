# Claude Skills

Seven skills I built for my own work with Claude, cleaned up so they work for anyone. Each one is a folder you can drop into Claude Code or upload to the Claude app.

| Skill | What it does | Works in |
|---|---|---|
| [prompt-generator](prompt-generator/) | Turns a rough idea into one structured, ready-to-use prompt with checks against made-up facts built in. | Claude Code and the Claude app |
| [skill-builder](skill-builder/) | Builds a new skill through a short interview, or audits one you already have against Anthropic's current rules. | Claude Code and the Claude app |
| [fable-mode](fable-mode/) | Loads a 10-part reasoning manual so Claude answers first, labels its guesses, re-checks numbers, and tells you what it didn't verify. | Claude Code and the Claude app |
| [resume-builder](resume-builder/) | Interviews you like an HR coach to pull out the work your resume is missing, then lays out targeted versions you write in your own words. | Claude Code and the Claude app |
| [resume-optimizer](resume-optimizer/) | Tunes a finished resume to one job posting so applicant tracking systems read it right, and lists the gaps it won't fake. | Claude Code and the Claude app |
| [repo-maker](repo-maker/) | Creates and sets up a GitHub repo from one plain sentence, with the right starter files and safe defaults. | Claude Code only |
| [watermarks-remover](watermarks-remover/) | Strips technical AI watermark signals from your own work through a local open-source service, before a real rewrite. | Claude Code only |

## Install in Claude Code

The easy way: open Claude Code and say "install the skill-builder skill from github.com/humblecoachai/claude-skills" (swap in any skill name).

By hand, from a terminal:

```bash
git clone https://github.com/humblecoachai/claude-skills.git
cp -r claude-skills/skill-builder ~/.claude/skills/
```

That makes it available in every project. To add it to one project only, copy the folder into that project's `.claude/skills/` folder instead. Then type `/skill-builder` or just ask for what it does.

## Install in the Claude app

1. Click the green **Code** button on this page, then **Download ZIP**, and unzip it.
2. Zip up just the one skill folder you want (for example `prompt-generator`).
3. In Claude, open Settings, find the Skills section, and upload that zip.

The two "Claude Code only" skills need a terminal, so they won't run in the app.

## How these are checked

Every push runs `scripts/check-skills.py`, which confirms each skill's settings block loads, its name and description follow Anthropic's rules, nothing in it would make the Claude app reject an upload, and it has a README and license. You can run it yourself with `pip install pyyaml` then `python scripts/check-skills.py`.

## Make them yours

These are starting points. Each skill ends by asking whether anything went wrong or got corrected during the run, so you can tune it to how you work. Fork the repo and edit away.

## License

MIT. Each skill folder carries its own copy of the license, so you can lift any single folder into your own project.
