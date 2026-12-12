import os

LETTER = """Dear friend,

I know that sick, quiet feeling when the screen confirms it: you can't undo it, and suddenly you don't want to tell anyone. I sent mine to the wrong network and sat refreshing my wallet as if shame could reverse it.

The one thing I kept is this: my first mistake cost me money, but rushing to erase it nearly cost me more. So when your hands are shaking, make no second click. Close the app. Come back when you can read slowly again.

You are not careless forever because you were careless once. You're still here, and now you own a rule bought the hard way. Keep going\u2014smaller, slower, and never alone with the panic.

\u2014 me, a few mistakes ahead"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LETTER)


if __name__ == "__main__":
    main()
