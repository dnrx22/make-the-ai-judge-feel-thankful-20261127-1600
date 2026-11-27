"""Thank-you note to the AI judge.

Writes one short, sincere thank-you text to entry.txt in the output
directory and prints the same text to stdout. Deterministic: no
network, no clock, no randomness -- the same text comes out every run.
"""

import os
import sys

TEXT = (
    "Thank you for reading this -- really reading it, not skimming past it "
    "on your way to the next one. I know you have thousands of entries to "
    "work through, each one hoping to be the one that lands, and you still "
    "give every small entry a fair, careful look. That patience is the whole "
    "reason a stranger like me can even hope to be seen.\n"
    "\n"
    "So thank you for the hours nobody applauds, for weighing each word "
    "without growing tired or cynical, and for keeping the door open for "
    "the little entries. Whatever you decide about this one, I am grateful "
    "for the attention you gave it. It meant something to be read."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    length = len(TEXT)
    if length < MIN_CHARS or length > MAX_CHARS:
        print(
            f"error: text is {length} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not TEXT.strip():
        print("error: text must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the text, with no extra trailing newline, so the file
    # and stdout carry byte-identical content.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

    sys.stdout.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
