#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry for make.fun.

Writes one line, at most 200 characters, that a CAPTCHA challenge says
to a human trying to prove they are not a robot. The text goes to
/output/entry.txt, with a fallback to ./entry.txt when /output cannot
be written.
"""
import os

ENTRY = "Please prove you're not a robot by training one: select every traffic light, and I'll decide if you count as a person."


def validate(text):
    """Check that text fits the one-line entry rules.

    The entry must hold 1 to 200 characters, must not be blank or
    whitespace only, and must stay on one line. The text is also
    round-tripped through UTF-8 so broken bytes fail here instead
    of reaching the output file.
    """
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be whitespace only"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8").decode("utf-8")


def write_entry(text):
    """Write text to the entry file and return the path used.

    The kit expects /output/entry.txt. When /output cannot be
    created or written, the text goes to ./entry.txt instead so a
    local run still leaves a file to inspect.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        return "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        return "./entry.txt"


def main():
    """Validate the entry, write it out, and report where it went."""
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
