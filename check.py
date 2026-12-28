#!/usr/bin/env python3
"""Checks the manual: links, anchors, pictures, frontmatter and the page lists."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KEYS = ("title", "description", "tags", "holds_for", "status", "unproven")
NO_FRONTMATTER = {"CLAUDE.md"}
SHORT_FRONTMATTER = {"README.md", "CONTRIBUTING.md"}
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")


def prose(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


def anchors(path):
    found = re.findall(r"^#+ (.+)$", prose(path.read_text()), re.M)
    return {re.sub(r"[^\w\- ]", "", h.lower()).strip().replace(" ", "-") for h in found}


def main():
    problems, pictures = [], set()
    pages = sorted(ROOT.rglob("*.md"))
    lists = {name: (ROOT / name).read_text() for name in ("README.md", "llms.txt")}
    for page in pages:
        name, text = page.relative_to(ROOT).as_posix(), page.read_text()
        head = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if name not in NO_FRONTMATTER:
            wanted = KEYS[:2] if name in SHORT_FRONTMATTER else KEYS
            missing = [k for k in wanted if not head or not re.search(rf"^{k}:", head.group(1), re.M)]
            problems += [f"{name}: no {k} in its frontmatter" for k in missing]
            for key, value in re.findall(r"^(\w+): ([^\"'\[].*)$", head.group(1) if head else "", re.M):
                if ": " in value:
                    problems.append(f"{name}: {key} has a colon in it, so it needs quotes")
            if "EA has not endorsed" not in text:
                problems.append(f"{name}: EA's disclaimer is missing")
        if name not in NO_FRONTMATTER | SHORT_FRONTMATTER:
            problems += [f"{name}: no '{h}' section" for h in ("When you need this", "How it was verified") if f"## {h}" not in text]
        if name not in NO_FRONTMATTER | {"README.md"}:
            problems += [f"{name}: not listed in {n}" for n, body in lists.items() if f"]({name})" not in body]
        for target in LINK.findall(prose(text)):
            if target.startswith("http"):
                continue
            file, _, anchor = target.partition("#")
            goal = (page.parent / file).resolve() if file else page
            if not goal.exists():
                problems.append(f"{name}: {target} doesn't exist")
            elif goal.suffix == ".png":
                pictures.add(goal)
            elif anchor and anchor not in anchors(goal):
                problems.append(f"{name}: {target} has no such heading")
    problems += [f"img/{p.name}: no page shows it" for p in sorted((ROOT / "img").glob("*.png")) if p not in pictures]
    print("\n".join(problems) or f"{len(pages)} pages, {len(pictures)} pictures: no problems")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
