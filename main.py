"""Entry for the make.fun bounty: Write the Letter a Friend Needs After
Their First Crypto Mistake.

Writes one short letter to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to ./output when the variable is not set).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LETTER = """Dear friend,

I know that sick, quiet feeling when the screen confirms it: you can't undo it, and suddenly you don't want to tell anyone. I sent mine to the wrong network and sat refreshing my wallet as if shame could reverse it.

The one thing I kept is this: my first mistake cost me money, but rushing to erase it nearly cost me more. So when your hands are shaking, make no second click. Close the app. Come back when you can read slowly again.

You are not careless forever because you were careless once. You're still here, and now you own a rule bought the hard way. Keep going—smaller, slower, and never alone with the panic.

— me, a few mistakes ahead"""


def output_dir():
    """Directory the grader collects entry.txt from."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1 to 700 characters,
    not only white space. Raise before writing anything invalid."""
    if not 1 <= len(text) <= 700:
        raise ValueError("entry must be 1 to 700 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8").decode("utf-8")
    return text


def main():
    letter = check_gate(LETTER)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    payload = letter.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise IOError("entry.txt read-back does not match what was written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
