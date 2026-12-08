"""Validate pull request naming from event data and Git history."""
import json
import os
import re
import subprocess
import sys

TYPES = "feat|fix|docs|refactor|test|ci|build|perf|style|chore|revert|research|data"
SCOPES = "governance|context|documentation|architecture|business|ingestion|database|analytics|bi|ai|api|frontend|security|deployment|quality|agents"
TASK = r"BOIP-(?:GOV-[0-9]{3}|P[0-9]{2}[AB]?-T[0-9]{3})"
TITLE = re.compile(rf"({TYPES})\(({SCOPES})\)!?: \S.*")
BRANCH = re.compile(rf"({TYPES})/({TASK})-[a-z0-9]+(?:-[a-z0-9]+)*")

def validate(pr, commits):
    errors = []
    title = TITLE.fullmatch(pr["title"])
    branch = BRANCH.fullmatch(pr["head"]["ref"])
    if not title:
        errors.append("Invalid PR title")
    if not branch:
        errors.append("Invalid branch name")
    if title and branch and title[1] != branch[1]:
        errors.append("PR and branch types differ")
    ids = re.findall(rf"^Task ID: ({TASK})[ \t]*\r?$", pr.get("body") or "", re.M)
    if not branch or ids != [branch[2]]:
        errors.append("Exactly one matching Task ID line required")
    for sha, parents, subject in commits:
        if len(parents.split()) > 1:
            continue
        if not TITLE.fullmatch(subject):
            errors.append(f"Invalid commit subject: {sha}")
    return errors

def main():
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as stream:
        pr = json.load(stream)["pull_request"]
    base, head = pr["base"]["sha"], pr["head"]["sha"]
    if not all(re.fullmatch(r"[0-9a-f]{40}", x) for x in (base, head)):
        raise ValueError("Invalid revision")
    raw = subprocess.check_output(["git", "log", "--format=%H%x00%P%x00%s", f"{base}..{head}"], text=True)
    commits = [line.split("\x00", 2) for line in raw.splitlines()]
    errors = validate(pr, commits)
    if not commits:
        errors.append("No PR commits found")
    if errors:
        print("\n".join(errors))
        return 1
    print("Naming checks passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
