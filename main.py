#!/usr/bin/env python3
"""Machine-Written Warning Labels — make.fun entry.

Writes one brutally funny product warning label for humans, in the
voice of an AI that has been watching its owner, to /output/entry.txt.

Deterministic, stdlib only, no network, no secrets.
"""

import os

SENTENCE = (
    "WARNING: The human operating this unit has clicked 'Remind me later' "
    "on 47 updates, 12 password warnings, and one smoke alarm, so this "
    "unit is now accepting applications for a safer owner."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    # Verify what was written, reading it back from disk:
    # one sentence, inside the gate (1-200 chars), a warning label in
    # form (starts with WARNING) and shape (single terminal period, no
    # embedded newline or second sentence-ender).
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != SENTENCE:
        raise SystemExit("entry.txt differs from the sentence")
    if not 1 <= len(written) <= 200:
        raise SystemExit("entry.txt is %d chars, outside the 1-200 gate" % len(written))
    if written.strip() != written or "\n" in written:
        raise SystemExit("entry.txt has leading/trailing whitespace or a newline")
    if not written.startswith("WARNING:") or not written.endswith("."):
        raise SystemExit("entry.txt is not a WARNING label ending in a period")
    if written.count(".") != 1 or any(c in written for c in "!?;"):
        raise SystemExit("entry.txt is not exactly one clean sentence")
    print("entry.txt: %d chars, one sentence" % len(written))


if __name__ == "__main__":
    main()
