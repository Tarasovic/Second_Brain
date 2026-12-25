#!/usr/bin/env python3
"""Check a second-brain vault. Reads only; it never changes a note.

Usage: python3 check_vault.py <vault folder>

It reports links that lead nowhere, tags with no tag note, and sources
that don't have exactly one main note.
"""
import re
import sys
import unicodedata
from pathlib import Path

LINK = re.compile(r"\[\[([^\]|#]+)(?:#([^\]|]+))?(?:\|[^\]]*)?\]\]")
SOURCES, TAGS, INDEXES, MAIN = (
    "2 - Source Material", "3 - Tags", "4 - Indexes", "6 - Main Notes")


def clean(text):
    """Give accented letters one form, so names compare correctly."""
    return unicodedata.normalize("NFC", text).strip()


def main():
    if len(sys.argv) != 2 or not (Path(sys.argv[1]) / MAIN).is_dir():
        sys.exit(__doc__)
    vault = Path(sys.argv[1])

    notes = {}
    for path in vault.rglob("*.md"):
        if not any(part.startswith(".") for part in path.relative_to(vault).parts):
            notes[clean(path.stem)] = (path.parent.name, clean(path.read_text(encoding="utf-8")))

    headings = {name: {clean(h) for h in re.findall(r"^#+ (.+)$", text, re.M)}
                for name, (_, text) in notes.items()}
    problems = []

    for name, (folder, text) in notes.items():
        for target, heading in LINK.findall(text):
            target, heading = clean(target), clean(heading)
            if target not in notes:
                problems.append(f"Broken link in '{name}': [[{target}]]")
            elif heading and heading not in headings[target]:
                problems.append(f"Missing heading in '{name}': [[{target}#{heading}]]")
        if folder == MAIN:
            line = re.search(r"^Tags:(.*)$", text, re.M)
            tags = LINK.findall(line.group(1)) if line else []
            if not tags:
                problems.append(f"No tags: '{name}'")
            for tag, _ in tags:
                if clean(tag) in notes and notes[clean(tag)][0] not in (TAGS, INDEXES):
                    problems.append(f"Not a tag note in '{name}': [[{tag}]]")

    count = {name: 0 for name, (folder, _) in notes.items() if folder == SOURCES}
    mains = [text for folder, text in notes.values() if folder == MAIN]
    for text in mains:
        references = text.split("## References")[-1]
        for source in {clean(t) for t, _ in LINK.findall(references)} & count.keys():
            count[source] += 1
    for source, n in count.items():
        if n != 1:
            problems.append(f"Source with {n} main notes: '{source}'")

    print(f"{len(count)} sources, {len(mains)} main notes, {len(problems)} problems")
    for problem in problems:
        print(f"- {problem}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
