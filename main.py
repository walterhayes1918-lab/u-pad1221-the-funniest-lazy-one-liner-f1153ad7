"""Lazy one-liner entry: a single joke, capped well under 200 characters."""

import os

JOKE = "My fitness tracker just asked if I'd died, and honestly, I respected the concern."


def main() -> None:
    # A single line means no embedded newline sneaking into the output.
    assert len(JOKE) <= 200 and "\n" not in JOKE
    # Even a lazy program must write into the grader's output folder, not /.
    joke_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(joke_path, "w", encoding="utf-8", newline="\n") as page:
        page.write(JOKE + "\n")


if __name__ == "__main__":
    main()
