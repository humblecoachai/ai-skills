"""Checks every skill folder in this repo. Exit code 1 if anything fails.

Run it with: python scripts/check-skills.py   (needs PyYAML: pip install pyyaml)
"""
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
CODE_FIELDS = APP_FIELDS | {
    "when_to_use", "argument-hint", "disable-model-invocation", "user-invocable",
    "context", "agent", "model", "effort", "paths", "shell", "hooks",
}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)\)")


def check(folder):
    problems = []
    path = os.path.join(ROOT, folder)
    skill = os.path.join(path, "SKILL.md")
    text = open(skill, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return ["SKILL.md has no frontmatter block at the top"]
    try:
        meta = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        return [f"frontmatter is not valid YAML, so the skill loads with no description: {e}"]
    if not isinstance(meta, dict):
        return ["frontmatter is not a set of key: value fields"]

    name = meta.get("name")
    desc = meta.get("description")
    if name != folder:
        problems.append(f"name '{name}' does not match the folder name '{folder}'")
    if not isinstance(name, str) or len(name) > 64 or not NAME_RE.match(name):
        problems.append("name must be lowercase letters, numbers, and hyphens, 64 characters max")
    elif "claude" in name or "anthropic" in name:
        problems.append("name can't contain 'claude' or 'anthropic'")
    if not isinstance(desc, str) or not desc.strip():
        problems.append("description is missing")
    elif len(desc) > 1024:
        problems.append(f"description is {len(desc)} characters; the limit is 1,024")

    code_only = "claude code only" in str(meta.get("compatibility", "")).lower()
    allowed = CODE_FIELDS if code_only else APP_FIELDS
    extra = sorted(set(meta) - allowed)
    if extra:
        why = "unknown to Claude Code" if code_only else (
            "outside the open Agent Skills standard, so the Claude app and some other tools reject them; mark the skill 'compatibility: Claude Code only' or remove them")
        problems.append(f"fields {extra} are {why}")

    lines = text.count("\n") + 1
    if lines > 500:
        problems.append(f"SKILL.md is {lines} lines; keep it under 500")
    for f in ("README.md", "LICENSE"):
        if not os.path.isfile(os.path.join(path, f)):
            problems.append(f"{f} is missing")
    for link in LINK_RE.findall(text):
        if "://" in link or link.startswith("mailto:"):
            continue
        if not os.path.exists(os.path.join(path, link)):
            problems.append(f"SKILL.md links to '{link}', which doesn't exist")
    return problems


def main():
    folders = sorted(
        d for d in os.listdir(ROOT)
        if os.path.isfile(os.path.join(ROOT, d, "SKILL.md"))
    )
    if not folders:
        print("No skills found.")
        return 1
    failed = 0
    for folder in folders:
        problems = check(folder)
        if problems:
            failed += 1
            print(f"FAIL  {folder}")
            for p in problems:
                print(f"      - {p}")
        else:
            print(f"ok    {folder}")
    print(f"\n{len(folders) - failed} of {len(folders)} skills passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
