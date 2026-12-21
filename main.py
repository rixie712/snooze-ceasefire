"""Hitting snooze excuse, first draft after Gemini review.

Gemini's dream diplomacy kept, tightened so the war-crime
punchline lands inside one breath."""

import os

LINE = (
    'Please, five more minutes: my subconscious and I just signed a ceasefire, and getting up now would be a war crime against REM.'
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
