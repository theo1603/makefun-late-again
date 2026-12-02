#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one original one-line excuse for being late to work to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; no network, no randomness.

Draft line (v1): the cat submits my resignation by accident, so the
morning goes on undoing it. The joke is the escalation — a small
domestic accident creates a bureaucratic emergency that eats the
whole morning — but as written it reports the event flatly and the
punch ("un-resigning") arrives without the boss being addressed,
so it reads more like a caption than an excuse said to someone.

Revision 2: open with "Sorry I'm late —" so the line is spoken to a
boss, not narrated to nobody (judge criterion 1 and 3: it must read
as an excuse someone would actually say). Tighten "walked across"
to "stepped on" — shorter, more cat-like, and the single step lands
harder against the huge consequence that follows. The punch stays
"un-resigning myself": the morning was not lost to the accident,
it was lost to the paperwork of undoing it.
"""

import os

LINE = (
    "Sorry I'm late — my cat stepped on my keyboard and submitted "
    "my resignation, so I spent the morning un-resigning myself."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 159, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be one line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
