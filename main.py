"""Hitting snooze excuse, Astra-reviewed.

Astra said the ceasefire metaphor was clever but abstract, so
the blanket treaty gives an immediate visual excuse instead."""

import os

LINE = (
    "Five more minutes - I'm in a hostage negotiation with my blanket, and and my release before sunrise would violate the treaty."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
