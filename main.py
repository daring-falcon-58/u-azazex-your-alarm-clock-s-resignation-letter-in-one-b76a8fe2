"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the chosen entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). The line is a formal resignation
from an alarm clock to the owner who keeps hitting snooze: it tenders the
resignation, states a last day, and lets the humour come from the clock
taking its job dead seriously — the last day already passed, unnoticed,
because the owner slept through that too.

Gate: 1-199 characters, UTF-8, single line, not only whitespace.
"""

import os

ENTRY = "I am tendering my resignation. My last day was yesterday; you slept through that too."

MAX_CHARS = 199


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Write-back verification: the file the judge reads must be byte-identical.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
