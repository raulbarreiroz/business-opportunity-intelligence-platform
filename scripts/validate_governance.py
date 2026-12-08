"""Dependency-free structural governance checks."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
required = [
    "AGENTS.md", "README.md", "CONTRIBUTING.md",
    "docs/governance/engineering-methodology.md",
    "docs/governance/development-workflow.md",
    "docs/governance/working-agreements.md",
    "docs/governance/quality-gates.md",
    "docs/context/project-context.md", "docs/context/technical-context.md",
    "docs/context/constraints.md", "docs/context/project-state.md",
    "docs/roadmap/roadmap.md", "templates/task.yaml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    "docs/governance/documentation-standard.md",
    "docs/governance/knowledge-management.md",
    "docs/governance/traceability-standard.md",
    "docs/governance/engineering-explanation-standard.md",
    "docs/README.md",
    "docs/PROJECT_HANDBOOK.md",
    "templates/document.md",
    "templates/explanation.md",
    "templates/rfc.md",
    "docs/context/project-state.md",
    "docs/architecture/decisions/ADR-0001-ci-first.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "README.md",
    "docs/governance/engineering-methodology.md",
    "docs/governance/quality-gates.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
]
errors = []
for name in required:
    path = root / name
    if not path.is_file() or not path.read_text(encoding="utf-8").strip():
        errors.append(f"Missing or empty: {name}")
for path in [root / "AGENTS.md", root / "README.md", root / "CONTRIBUTING.md", *root.glob("docs/**/*.md")]:
    if not path.is_file():
        continue
    for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
        target = link.split("#", 1)[0]
        if target and not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            if not (path.parent / target).exists():
                errors.append(f"Broken link: {path.relative_to(root)} -> {link}")
for name in ("context-loading", "task-execution", "pull-request-workflow", "session-handoff", "documentation"):
    path = root / ".agents" / "skills" / name / "SKILL.md"
    if not path.is_file() or not path.read_text(encoding="utf-8").startswith(f"---\nname: {name}\ndescription: "):
        errors.append(f"Missing or malformed skill: {name}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Governance structural checks passed.")
