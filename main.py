#!/usr/bin/env python3
"""Write the funniest agent excuse to /output/entry.txt.

Deterministic: the entry is one fixed line, at most 180 characters.
The grader runs this as `python3 -P -s /bot/main.py` with no network,
as user 65534:65534, on a read-only filesystem, with
MAKEFUN_OUTPUT_DIR=/output.
"""

import os

ENTRY = "The build isn't failing \u2014 it's on strike: it read my 11:58pm commit 'final fix, I swear' and refuses to go green."


def validate_line(line: str) -> str:
    """Enforce the gate: UTF-8 text, 1 to 180 chars, not only white
    space, on a single line. Fail loudly instead of submitting an
    invalid entry."""
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1 to 180 characters, got %d" % len(line))
    if line.strip() == "":
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # must be valid UTF-8
    return line


ENTRY = validate_line(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate_line(ENTRY))
    # Read back and confirm the file holds exactly the entry, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written entry does not match ENTRY")
    if not 1 <= len(written.decode("utf-8")) <= 180:
        raise ValueError("written entry fails the gate")
    print(ENTRY)


if __name__ == "__main__":
    main()
