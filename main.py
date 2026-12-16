"""spreadsheet-formula-hour: writes the entry text to entry.txt and echoes it."""

import os

LINE = (
    'Count unique names in a messy list, no helper column:' + "\n"
    '=SUMPRODUCT((A2:A1000<>"")/COUNTIF(A2:A1000,A2:A1000&""))' + "\n"
    'Example (A2:A6): Ana, Ben, Ana, (blank), Cy -> formula returns 3.' + "\n"
    'Ana appears twice, so each Ana contributes 1/2; Ben and Cy contribute '
    '1 each; the blank contributes 0. Total 3.' + "\n"
    'Reach for it when a sign-up or order list needs a headcount of '
    'distinct people and you would otherwise sort, dedupe and recount by '
    'hand.' + "\n"
    'Error checklist: keep both ranges identical or COUNTIF miscounts; '
    'numbers stored as text count separately from real numbers, so clean '
    "the column first; trailing spaces make 'Ana ' a different person; "
    'merged cells break it and whole-column references crawl, so cap the '
    'range.'
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
