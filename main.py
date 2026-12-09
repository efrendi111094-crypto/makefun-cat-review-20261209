#!/usr/bin/env python3
"""Your cat's one-line review of your life choices, in the cat's own voice.

A one-star review: the human traded a warm lap, a full bowl and a perfectly
good box for a job that keeps him gone all day -- and still cannot afford
the good tuna. The joke is the cat's own cost-benefit analysis: every one
of the human's big life choices (career, hours, money) is measured against
what a cat actually values, and the human comes up short on all three.
"""

STARS = "One star"
VERDICT = (
    "he traded a warm lap, a full bowl, and a perfectly good box "
    "for a job that keeps him gone all day and still can't afford "
    "the good tuna."
)
CAP = 199
TARGET = "/output/entry.txt"


def review() -> str:
    """Assemble the cat's verdict and check it against the gate.

    The gate counts the file's characters, so the length check runs on
    the exact line written (the trailing newline is the file's, not the
    review's). A review that does not open with its star rating is not
    a review at all, so that is checked too.
    """
    text = f"{STARS}: {VERDICT}"
    if not text.strip():
        raise ValueError("review must not be blank")
    if len(text) > CAP:
        raise ValueError(f"review is {len(text)} chars, cap is {CAP}")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not text.startswith(STARS):
        raise ValueError("review must open with its star rating")
    return text


def main() -> None:
    line = review()
    with open(TARGET, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
