#!/usr/bin/env python3
"""Starter linter for English academic drafts (MIT Licensed)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

PATTERNS = [
    (r"\bdelve(?:s|d|ing)?\s+into\b", "Replace 'delve into' with 'examine' or 'test'."),
    (r"\btapestry\b|\bparadigm shift\b|\bever-evolving landscape\b", "Replace vague metaphor with concrete domain mechanism."),
    (r"\btestament to\b|\bunderscores the (?:importance|significance)\b", "Delete empty emphasis; state the observed magnitude."),
    (r"\bpivotal\b|\bparamount\b|\bmultifaceted\b|\bgroundbreaking\b", "Trim inflated adjective."),
    (r"\bpaving the way for\b|\bbridges? the gap between\b", "State the concrete next testable step."),
    (r"\b(?:TODO|TBD|FIXME)\b|\[insert [^\]]+\]", "Resolve placeholder before submission."),
]


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python3 lint_academic_prose_lite.py <file.md|tex|txt>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    text = path.read_text(encoding="utf-8", errors="replace")
    hits = []
    for i, line in enumerate(text.splitlines(), start=1):
        for pat, msg in PATTERNS:
            for m in re.finditer(pat, line, flags=re.IGNORECASE):
                hits.append((i, m.group(0), msg))
    print(f"Scanned {path.name}: {len(hits)} flagged phrase(s)")
    for ln, matched, msg in hits:
        print(f"  L{ln}: '{matched}' -> {msg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
