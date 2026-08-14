#!/usr/bin/env python3
"""Redaction gate for a PUBLIC repo generated from private business work.

This repo documents a system that runs against a private Obsidian vault and a
private ops repo. Method is publishable. Business data is not. This script is the
mechanical half of that boundary.

    python3 scripts/check_redaction.py          # check, exit 1 on any hit
    python3 scripts/check_redaction.py --list   # also print every file scanned

IT IS NOT SUFFICIENT ON ITS OWN. It catches shapes, not meaning. A supplier's name
or a margin written in prose will sail straight past it. Read the diff by hand
before making this repo public, every time. A public repo cannot be un-published.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

SKIP_DIRS = {".git", "__pycache__", "node_modules"}
TEXT_SUFFIXES = {".md", ".py", ".yaml", ".yml", ".json", ".txt", ".csv", ".toml"}

# (name, regex, why it matters)
RULES: list[tuple[str, str, str]] = [
    ("ringgit amount", r"\bRM\s?\d", "local prices and margins are business data"),
    # Two or more digits before the decimal. Sub-dollar amounts are vendor rates such as
    # per-thousand API pricing, which is public. A real cost here would not be $0.01.
    ("dollar amount with cents", r"\$\s?\d{2,}\.\d{2}\b", "a precise figure is usually a real cost"),
    # Deliberately narrow. Bare "margin" matches typography ("a breathing margin") and matches
    # the project's own rule text ("never invent a price or a margin"), both of which are safe.
    # What is not safe is a margin attached to money or to ownership.
    ("margin or cost language",
     r"(?i)\b(profit margin|margin (of|on|was|is) \S*\d|our margin|markup|cost price|bought (it )?for \S*\d|paid RM)\b",
     "how much he makes is not public information"),
    ("Malaysian phone number", r"\b(?:\+?60|0)1\d[-\s]?\d{3,4}[-\s]?\d{4}\b", "personal contact detail"),
    ("private vault path", r"(?i)(OneDrive|aaronbrainobsidianonedrive|/Users/aaronm)",
     "leaks the machine layout and the vault name"),
    ("private repo name", r"bss-gaming-ops", "the private mirror should not be advertised"),
    ("token handling code", r"bss-fb-poster", "that directory handles Meta access tokens"),
    ("competitor price cache", r"competitor-prices", "named competitors and their pricing"),
    # credential shapes, same set the ops repo refuses
    ("secret assignment", r"(?i)\b(APIFY_TOKEN|YOUTUBE_API_KEY|SLACK_TOKEN|GITHUB_TOKEN)\s*[=:]\s*\S", "credential"),
    ("apify token", r"apify_api_[A-Za-z0-9]{10,}", "credential"),
    ("google api key", r"AIza[0-9A-Za-z_\-]{30,}", "credential"),
    ("github token", r"gh[pousr]_[A-Za-z0-9]{20,}", "credential"),
    ("openai style key", r"sk-[A-Za-z0-9_\-]{20,}", "credential"),
    ("slack token", r"xox[bpars]-[A-Za-z0-9\-]{10,}", "credential"),
    ("private key", r"-----BEGIN (RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----", "credential"),
]

# Lines that are allowed to trip a rule, because they ARE the rule being explained.
ALLOW_MARK = "redaction-allow"


def scan() -> int:
    hits: list[str] = []
    scanned = 0

    for path in sorted(ROOT.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        if path.resolve() == pathlib.Path(__file__).resolve():
            continue  # this file defines the patterns, it will always match itself
        scanned += 1
        rel = path.relative_to(ROOT)
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            hits.append(f"{rel}: not valid UTF-8, read it by hand")
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            if ALLOW_MARK in line:
                continue
            for name, pattern, why in RULES:
                m = re.search(pattern, line)
                if m:
                    shown = m.group(0)[:16]
                    hits.append(f"{rel}:{lineno}  [{name}]  matched {shown!r}  ({why})")

    if hits:
        print(f"REDACTION FAILED. {len(hits)} hit(s) across {scanned} file(s):\n")
        for h in hits:
            print(f"  !! {h}")
        print("\nFix these before this repo goes public.")
        return 1

    print(f"redaction check clean across {scanned} file(s)")
    print("Now read the diff by hand. This script catches shapes, not meaning:")
    print("  a supplier name, a margin in prose or a customer detail will pass it.")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true", help="print every file scanned")
    args = ap.parse_args()
    if args.list:
        for p in sorted(ROOT.rglob("*")):
            if p.is_file() and p.suffix in TEXT_SUFFIXES and not any(
                    part in SKIP_DIRS for part in p.parts):
                print(" ", p.relative_to(ROOT))
        print()
    sys.exit(scan())
