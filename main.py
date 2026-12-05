"""Write one one-star review, written by the cat, to /output/entry.txt.

The review is the cat's verdict on its owner's work-from-home setup:
typed at all day, fed late, naps on the keyboard treated as a
productivity problem -- and the box was better.
"""

import os
import sys

# One star, 21 words, feline grievance + punchline. 119 characters.
REVIEW = (
    "One star. He types all day, feeds me late, and files my keyboard "
    "naps under 'productivity problem.' The box was better."
)

FALLBACK_TARGET = "/output/entry.txt"


def check_review(text):
    assert text.strip(), "review must not be blank"
    assert "\n" not in text and "\r" not in text, "review must be one line"
    assert 1 <= len(text) <= 130, "review must be 1 to 130 characters"
    assert 15 <= len(text.split()) <= 25, "review must be about 20 words"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_review(REVIEW)
    store(destination(sys.argv), REVIEW)


if __name__ == "__main__":
    run()
