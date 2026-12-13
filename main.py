"""Funniest One-Line Review of Being Human Wins — make.fun entry.

Construction: the line is framed squarely as a disappointed customer's
product review. It opens with a failed return, treats the birth
certificate as the receipt, and lets the warranty expire at the exact
moment the body starts issuing its own weather forecasts through the
knees — a specific, everyday sign of ageing. The one-star rating is
the verdict on the refused return, so the stars close the joke rather
than decorating it. One sentence, well under the word cap, no padding.
"""

import os

ENTRY = (
    "Tried to return mine, but the receipt is my birth certificate "
    "and the warranty expired when my knees started forecasting rain. "
    "★☆☆☆☆"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words, cap is 25"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("★☆☆☆☆"), "entry must close with its star rating"
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
