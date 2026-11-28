#!/usr/bin/env python3
"""Write one emoji to /output/entry.txt: the dream vacation.

The dream is a sunrise over mountains: one particular morning, up
high, watching the sun come up over the peaks. A single emoji stands
in for the whole trip.

Standard library only, no network, no randomness. The program writes
only to $MAKEFUN_OUTPUT_DIR (or /output) and never writes into the
repository directory at runtime.
"""

import os
import sys
import unicodedata

# U+1F305 SUNRISE OVER MOUNTAINS: a mountain sunrise, one dream trip.
EMOJI = "\U0001F305"


def is_single_emoji(text):
    """True only for exactly one emoji code point (no joiners, no text)."""
    if len(text) != 1:
        return False
    cp = ord(text)
    if unicodedata.category(text) in ("Mn", "Me", "Cf"):
        return False
    emoji_ranges = (
        (0x1F300, 0x1FAFF),  # pictographs, symbols, supplemental
        (0x2600, 0x27BF),    # misc symbols and dingbats
        (0x2300, 0x23FF),    # misc technical
        (0x2B00, 0x2BFF),    # misc symbols and arrows
        (0xFE00, 0xFE0F),    # variation selectors (never alone)
    )
    return any(lo <= cp <= hi for lo, hi in emoji_ranges)


def main() -> int:
    text = EMOJI
    if not text.strip():
        print("entry rejected: line is only whitespace", file=sys.stderr)
        return 1
    if len(text) < 1 or len(text) > 8:
        print(f"entry rejected: {len(text)} characters, outside the 1-8 range",
              file=sys.stderr)
        return 1
    if not is_single_emoji(text):
        print("entry rejected: not exactly one emoji", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    data.decode("utf-8")  # raises if the bytes are not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)

    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        print("entry rejected: written file does not match the emoji",
              file=sys.stderr)
        return 1
    if len(written) != len(data) or written.endswith(b"\n"):
        print("entry rejected: written file is not exactly the emoji bytes",
              file=sys.stderr)
        return 1
    if written.decode("utf-8") != text or len(written.decode("utf-8")) != 1:
        print("entry rejected: read-back is not exactly one character",
              file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(text)} character, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
