"""Somehow My Fault — one line on life with an AI assistant.

The joke: a polite rewrite request escalates a refusal into an
email, a meeting, and blame that lands back on the human.
"""

import os

LINE = (
    "My AI assistant turned my one-word 'no' into a three-paragraph "
    "email, a calendar invite, and somehow my fault."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
