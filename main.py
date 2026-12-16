"""Entry: one spreadsheet formula that gives back an hour of deduping."""

import os
from pathlib import Path

ENTRY = """Count unique names in a messy list, no helper column:
=SUMPRODUCT((A2:A1000<>"")/COUNTIF(A2:A1000,A2:A1000&""))
Example (A2:A6): Ana, Ben, Ana, (blank), Cy -> formula returns 3.
Ana appears twice, so each Ana contributes 1/2; Ben and Cy contribute 1 each; the blank contributes 0. Total 3.
Reach for it when a sign-up or order list needs a headcount of distinct people and you would otherwise sort, dedupe and recount by hand.
Error checklist: keep both ranges identical or COUNTIF miscounts; numbers stored as text count separately from real numbers, so clean the column first; trailing spaces make 'Ana ' a different person; merged cells break it and whole-column references crawl, so cap the range."""


def emit(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
