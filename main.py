"""A tiny excuse printer.

The program keeps one carefully worded apology in memory, gives it a
quick once over with a hand rolled scanner, and then drops it into a
plain text file so a deadline can be dodged with style.
"""

import os
import sys


ALIBI_TEXT = (
    "Sorry, I spent the week waiting for npm to install a library "
    "I invented, and it is still downloading, which I choose to "
    "read as a promising sign."
)

TARGET_FILE = "/output/entry.txt"
WORD_CEILING = 30
CHAR_CEILING = 200


def scan_sentence(text):
    """Walk the text character by character and collect simple facts."""
    terminators = 0
    for ch in text:
        if ch in ".!?":
            terminators += 1
    words = text.split()
    return {
        "terminators": terminators,
        "word_count": len(words),
        "char_count": len(text),
        "has_newline": "\n" in text or "\r" in text,
    }


def alibi_is_sound(text):
    """Decide whether the alibi obeys the house rules."""
    facts = scan_sentence(text)
    if facts["terminators"] != 1:
        return False, "needs exactly one sentence"
    if facts["word_count"] == 0 or facts["word_count"] > WORD_CEILING:
        return False, "word count outside the allowed range"
    if facts["char_count"] < 1 or facts["char_count"] > CHAR_CEILING:
        return False, "character count outside the allowed range"
    if facts["has_newline"]:
        return False, "must stay on a single line"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "text is not clean utf-8"
    return True, "alibi checks out"


def main():
    sound, note = alibi_is_sound(ALIBI_TEXT)
    if not sound:
        print("alibi rejected: " + note, file=sys.stderr)
        return 1
    folder = os.path.dirname(TARGET_FILE)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ALIBI_TEXT + "\n")
    facts = scan_sentence(ALIBI_TEXT)
    print(
        "wrote {words} words / {chars} chars to {path} :: {note}".format(
            words=facts["word_count"],
            chars=facts["char_count"],
            path=TARGET_FILE,
            note=note,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
