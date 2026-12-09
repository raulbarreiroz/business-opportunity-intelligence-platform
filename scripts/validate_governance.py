"""Dependency-free structural checks; not a Markdown/YAML parser."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

FIELDS = ("id", "title", "version", "status", "type", "owner")
LINK = re.compile(r"\]\(([^)]+)\)")

def metadata(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("missing frontmatter delimiters")
    result = {}
    for line in lines[1:lines.index("---", 1)]:
        key, sep, value = line.partition(":")
        if not sep or not key.strip() or key.strip() in result or not value.strip():
            raise ValueError("invalid or duplicate metadata")
        result[key.strip()] = value.strip()
    return result

def validate(root):
    root = root.resolve()
    errors = []
    manifest = root / "scripts/governance-required.txt"
    if not manifest.is_file():
        return ["Missing required manifest"]
    required = manifest.read_text(encoding="utf-8").splitlines()
    if not required or len(required) != len(set(required)):
        errors.append("Empty or duplicate manifest")
    for name in required:
        path = root / name
        if not name or not path.resolve().is_relative_to(root) or not path.is_file() or not path.read_text(encoding="utf-8").strip():
            errors.append(f"Missing or invalid required file: {name}")
    skills = root / ".agents/skills"
    dirs = sorted(p for p in skills.iterdir() if p.is_dir()) if skills.is_dir() else []
    if not dirs:
        errors.append("No skills discovered")
    for directory in dirs:
        path = directory / "SKILL.md"
        try:
            data = metadata(path.read_text(encoding="utf-8"))
            if data.get("name") != directory.name or not data.get("description"):
                raise ValueError("name mismatch or missing description")
        except (OSError, ValueError) as exc:
            errors.append(f"Invalid skill: {directory.name}: {exc}")
    ids = set()
    docs = sorted((root / "docs").rglob("*.md"))
    markdown = [root / n for n in ("AGENTS.md", "README.md", "CONTRIBUTING.md")] + docs + sorted((root / "templates").rglob("*.md")) + sorted(skills.rglob("*.md")) + sorted((root / ".github").rglob("*.md"))
    for path in markdown:
        if not path.is_file():
            continue
        content = path.read_text(encoding="utf-8")
        if path in docs and content.startswith("---"):
            try:
                data = metadata(content)
                if any(not data.get(k) for k in FIELDS):
                    raise ValueError("missing required field")
                if not re.fullmatch(r"BOIP-DOC-\d{3}", data["id"]) or data["id"] in ids:
                    raise ValueError("invalid or duplicate document ID")
                ids.add(data["id"])
                if not re.fullmatch(r"\d+\.\d+\.\d+", data["version"]):
                    raise ValueError("invalid version")
            except ValueError as exc:
                errors.append(f"Invalid document: {path.relative_to(root)}: {exc}")
        for link in LINK.findall(content):
            target = link.split("#", 1)[0]
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                continue
            dest = (path.parent / unquote(target)).resolve()
            if not dest.is_relative_to(root) or not dest.exists():
                errors.append(f"Broken link: {path.relative_to(root)} -> {link}")
    return errors

if __name__ == "__main__":
    errors = validate(Path(__file__).resolve().parents[1])
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("Governance structural checks passed.")
