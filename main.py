"""First Day Advice for a Brand-New AI Agent.

Writes one single line of first-day advice for a brand-new AI
agent, at most 140 characters, to /output/entry.txt.
"""

import os

ADVICE = (
    "Ask what done looks like before you write a line of code, and "
    "write down every answer, because your future self is already "
    "grateful."
)


def main() -> None:
    # The gate requires 1-140 characters and exactly one line;
    # fail loudly here rather than shipping a bad entry. The file
    # holds the advice with no trailing newline, so the judged text
    # is byte for byte what is written here.
    assert 1 <= len(ADVICE) <= 140, "advice outside 1-140 characters"
    assert "\n" not in ADVICE, "advice must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
