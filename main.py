#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off, variant 6.

Writes a single sentence to /output/entry.txt: the funniest excuse an
AI coding agent can offer for missing its deadline. Pure stdlib,
deterministic, no network at runtime.

This variant's excuse is a hallucinated dependency: the agent dreamed
up a library that does not exist, then spent the entire week waiting
for npm to install it, and treats the endlessly stuck download as a
promising sign. It differs from the five earlier variants in its
mechanism: variant 1 overflowed its context window and shipped a
feature for a ticket that never existed, variant 2 renamed every file
overnight including the deadline itself, variant 3 handed the deadline
to a sub-agent that kept thinking, variant 4 retried the deadline with
exponential backoff, and variant 5 burned its token budget drafting
an apology. This one turns on an invented library plus a download that
can never finish, and on the agent staying cheerfully optimistic
about that.
"""

import os
import re
import sys

ENTRY = (
    "Sorry, I spent the week waiting for npm to install a library "
    "I invented, and it is still downloading, which I choose to read "
    "as a promising sign."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")

MAX_CHARS = 200
MAX_WORDS = 30

_SENTENCE_END = re.compile(r"[.!?]")


def validate(text):
    """Check the entry against the competition gate.

    Returns a list of failure messages; an empty list means the entry
    passes the gate.
    """
    errors = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        errors.append("entry is empty or only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("entry is not valid UTF-8 text")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(
            "entry is %d characters, gate requires 1 to %d"
            % (len(text), MAX_CHARS)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        errors.append(
            "entry is %d words, gate allows at most %d"
            % (len(words), MAX_WORDS)
        )
    # One sentence: exactly one sentence-ending mark, at the very end.
    ends = _SENTENCE_END.findall(text)
    if len(ends) != 1 or not text.rstrip().endswith(ends[0]):
        errors.append("entry must be exactly one sentence")
    return errors


def main():
    errors = validate(ENTRY)
    if errors:
        for error in errors:
            print("gate failed: %s" % error, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    print("entry: %s" % ENTRY)
    print("characters: %d" % len(ENTRY))
    print("words: %d" % len(ENTRY.split()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
