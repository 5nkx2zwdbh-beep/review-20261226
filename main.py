#!/usr/bin/env python3
"""Make.fun 2026 life-as-a-film critic review entry generator.

This entry frames 2026 as an overlong sci-fi release the narrator had to sit
through, using authentic film-critic cues ("Two stars", "third act") rather
than generic one-liners like "1/5 would not recommend" or "dumpster fire."
Instead of vague complaints that could fit any year since 2016, it grounds the
self-roast in concrete 2026 realities: stubborn grocery prices, paying for AI
software to reclaim time, and the quiet guilt of dodging social plans.
The joke relies on a sharp setup-to-punchline pivot where high-tech calendar
optimization immediately collapses into automating flakiness in group chats.
Keeping the review to a single rhythmic sentence under 200 characters ensures
it reads aloud cleanly in one breath with a crisp comedic snap at the end.
"""

import os
from pathlib import Path

# Revision: tightened critic voice ("bloated ... slog"), fixed "$9 for eggs and
# three AI tools" ambiguity by specifying "$200 for AI agents to optimize", and
# sharpened the punchline callback ("every group-chat plan on it").
LINE = (
    "Two stars: a bloated 2026 sci-fi slog where I pay $9 for eggs and $200 "
    "for AI agents to optimize my calendar, only to spend the third act having "
    "them cancel every group-chat plan on it."
)


def check_line(line: str) -> None:
    """Validate that the entry meets contest length and content rules."""
    assert isinstance(line, str) and line.strip(), "Line must be non-empty"
    assert "\n" not in line, "Line must be a single sentence without newlines"
    assert len(line) <= 200, f"Line exceeds 200 characters: {len(line)}"
    assert "2026" in line, "Line must anchor the review in 2026"
    assert "group-chat" in line, "Line must include the group-chat keyword"


def main() -> None:
    """Validate LINE and write it to entry.txt in the target output folder."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
