"""Entry for make.fun: "The 3 A.M. Refactor Commit Message, in One Line".

Writes one commit-message sentence to /output/entry.txt (gate: 1-160 chars).
"""

import os

LINE = (
    "refactor: simplified the payment flow from twelve steps to a single "
    "function named do_everything and it has not blinked once since 3 a.m."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-160 chars of UTF-8, not only whitespace.
    assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry violates the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
