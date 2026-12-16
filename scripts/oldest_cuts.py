#!/usr/bin/env python3
"""List cut files that have waited the longest since their last update.

A cut counts as updated when its cut file or any of its method leaves was
changed in a commit. The date is the committer date of the latest commit that
touched one of those files. Oldest date first, ties ordered by path.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECIPES = os.path.join(
    ROOT, "custom_components", "kitchen_cooking_engine", "www", "recipes"
)


def read_frontmatter(path: str) -> str | None:
    text = open(path, encoding="utf-8").read()
    m = re.search(r"<!--\s*KCE:(CUT|CUT_METHOD)\s*\n(.*?)\n-->", text, re.S)
    if not m:
        return None
    return m.group(2)


def field(frontmatter: str, name: str) -> str | None:
    m = re.search(rf"^{re.escape(name)}:\s*(.+)$", frontmatter, re.M)
    return m.group(1).strip() if m else None


def collect():
    cuts = {}
    leaves = {}
    for root, _dirs, files in os.walk(RECIPES):
        for filename in files:
            if not filename.endswith(".md"):
                continue
            path = os.path.join(root, filename)
            fm = read_frontmatter(path)
            if fm is None:
                continue
            rel = os.path.relpath(path, ROOT)
            typ = field(fm, "type")
            slug = field(fm, "slug")
            if typ == "cut" and slug:
                cuts[slug] = rel
            elif typ == "cut_method" and slug:
                leaves.setdefault(slug, []).append(rel)
    return cuts, leaves


def last_commit_date(paths: list[str]) -> tuple[str, str]:
    """Return (ISO date, commit subject) for the latest commit touching paths."""
    result = subprocess.run(
        ["git", "log", "-1", "--format=%cs%x09%s", "--", *paths],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0 or not result.stdout.strip():
        return "", ""
    line = result.stdout.splitlines()[0]
    when, _, subject = line.partition("\t")
    return when, subject


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="show only the first N cuts (0 means all)",
    )
    args = parser.parse_args()

    cuts, leaves = collect()
    rows = []
    missing = []
    for slug, cut_path in cuts.items():
        paths = [cut_path] + sorted(leaves.get(slug, []))
        when, subject = last_commit_date(paths)
        if not when:
            missing.append(cut_path)
            continue
        rows.append((when, cut_path, slug, subject))
    rows.sort(key=lambda row: (row[0], row[1]))
    if args.limit:
        rows = rows[: args.limit]

    today = date.today().isoformat()
    print(f"Cut files oldest update first (today {today}):")
    print(f"{'#':>3}  {'last update':10}  cut file")
    for i, (when, cut_path, _slug, _subject) in enumerate(rows, 1):
        print(f"{i:>3}  {when:10}  {cut_path}")
    if missing:
        print(f"\nNo commit history: {len(missing)}")
        for path in missing:
            print(f"  {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
