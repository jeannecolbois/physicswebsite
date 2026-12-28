#!/usr/bin/env python3
"""Describe, for a pull request, what changed between two versions of the generated data.

Usage: python3 scripts/describe_changes.py OLD_DIR NEW_DIR TITLE_FILE BODY_FILE

OLD_DIR and NEW_DIR each contain publications.yml and news_auto.yml. If the
website would not change, nothing is written.
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path
from typing import Any, Optional

import yaml

FOOTER = """
---
**To approve:** click **Merge pull request**. The website updates a minute or two later.

**To decline:** click **Close pull request**, and keep the branch: the same proposal will not come back.
To hide a paper for good, or change its text, edit `_data/publications_manual.yml`.
"""


def plain(text: str) -> str:
    """Data-file HTML -> plain text, for the pull request title."""
    return " ".join(html.unescape(re.sub(r"</?su[bp]>", "", text)).split())


def no_mentions(text: str) -> str:
    """Stop an imported "@name" from notifying a GitHub user."""
    return re.sub(r"@|&#64;", "@\u200b", text)


def describe(old_pubs: list[dict[str, Any]], new_pubs: list[dict[str, Any]],
             old_news: list[dict[str, Any]],
             new_news: list[dict[str, Any]]) -> Optional[tuple[str, str]]:
    """(title, body) of the pull request, or None if nothing changed."""
    if old_pubs == new_pubs and old_news == new_news:
        return None
    old = {p["id"]: p for p in old_pubs}
    new = {p["id"]: p for p in new_pubs}
    known_news = {(n["source"], n["title"]) for n in old_news}

    headlines, lines = [], []
    for pid, p in new.items():
        before = old.get(pid)
        if before is None:
            what = "New paper"
        elif before["kind"] != "article" and p["kind"] == "article":
            what = "Now published"
        else:
            continue
        headlines.append(f"{what}: {plain(p['title'])}")
        where = p.get("citation") or "arXiv preprint"
        lines.append(f"- **{what}:** {p['title']}, {', '.join(p.get('authors', []))} ({where}) "
                     f"{p.get('url') or p.get('arxiv_url', '')}".rstrip())
        if p["kind"] == "article" and p.get("highlight"):
            lines.append(f"  - also added to **Highlights {p['year']}**")
    for pid, p in old.items():
        if pid not in new:
            headlines.append(f"Removed: {plain(p['title'])}")
            lines.append(f"- **Removed:** {p['title']}")
    for pid, p in new.items():
        before = old.get(pid)
        if before is None or (before["kind"] != "article" and p["kind"] == "article"):
            continue
        # The number shifts by itself when another paper is added.
        fields = [k for k in sorted(set(before) | set(p))
                  if k != "number" and before.get(k) != p.get(k)]
        if fields:
            headlines.append(f"Updated details: {plain(p['title'])}")
            lines.append(f"- **Updated details** ({', '.join(fields)}): {p['title']}")

    body = "The nightly scan of arXiv and Crossref suggests these changes to the website.\n\n"
    body += "\n".join(lines or ["- Small changes, see the **Files changed** tab."]) + "\n"
    news = [n for n in new_news if (n["source"], n["title"]) not in known_news]
    if news:
        body += "\n**News on the homepage:**\n\n"
        body += "\n".join(f"- {n['date']}, **{n['title']}**: {n['text']}" for n in news) + "\n"

    title = headlines[0] if headlines else "Small changes to the publication data"
    if len(title) > 120:
        title = title[:117].rstrip() + "..."
    if len(headlines) > 1:
        title += f" (+{len(headlines) - 1} more)"
    return no_mentions(title), no_mentions(body) + FOOTER


def main(argv: list[str]) -> int:
    old_dir, new_dir, title_file, body_file = map(Path, argv)
    data = [yaml.safe_load((d / f).read_text(encoding="utf-8")) or []
            for f in ("publications.yml", "news_auto.yml") for d in (old_dir, new_dir)]
    result = describe(*data)
    if result:
        title_file.write_text(result[0] + "\n", encoding="utf-8")
        body_file.write_text(result[1], encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
