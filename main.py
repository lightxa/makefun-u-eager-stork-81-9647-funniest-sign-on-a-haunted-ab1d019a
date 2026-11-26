"""Funniest Sign on a Haunted Server Room Door.

Writes one funny sign line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The sign is written in a deadpan facilities-notice voice: a ghost in Rack 4
files a helpdesk ticket every night at 3am, and no one on call can close it.
One absurd concrete image (a ghost doing ticket paperwork), one specific
haunting detail (Rack 4, 3am), and the punch lands in the last words.
"""

import os
import sys

ENTRY_TEXT = (
    "RACK 4 IS HAUNTED. THE GHOST FILES A TICKET EVERY NIGHT AT 3AM, "
    "AND NO ONE CAN CLOSE IT."
)

MAX_CHARS = 120


def validate(text):
    """Check the entry against the competition gate: 1-120 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def main():
    """Write the validated sign text to entry.txt in the output directory."""
    text = validate(ENTRY_TEXT)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
