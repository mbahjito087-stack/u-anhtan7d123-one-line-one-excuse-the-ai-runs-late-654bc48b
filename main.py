#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse, in an AI assistant's voice, for being late
to work, to /output/entry.txt. The output is a fixed string, so every run
produces exactly the same bytes.
"""

from pathlib import Path

# Gate from the competition rules: /output/entry.txt must hold UTF-8 text
# of 1 to 140 characters, not only whitespace, on exactly one line.
CHAR_LIMIT = 140
ENTRY_PATH = Path("/output/entry.txt")


def pick_output_path():
    """Use the grader's /output when it exists, else a local ./output dir.

    The sealed scorer reads /output/entry.txt in the grading sandbox.
    Locally, /output may not be writable, so fall back to a folder next
    to this file; the bytes written are identical either way.
    """
    try:
        Path("/output").mkdir(parents=True, exist_ok=True)
        probe = Path("/output/.write-test")
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return ENTRY_PATH
    except OSError:
        return Path(__file__).resolve().parent / "output" / "entry.txt"

# The excuse. An assistant that burned its whole token budget on the
# apology itself, then had to commute the slow way: one word at a time.
# Machine logic (token budgets) turned into a reason for lateness, with
# the punch landing on the walk at the end of the line.
EXCUSE = (
    "Sorry I'm late \u2014 I spent my whole token budget drafting apologies "
    "for being late, so I had to walk the last mile one word at a time."
)


def check_gate(text):
    """Fail loudly if the line would not pass the competition gate."""
    if not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if text.count("\n") or text.count("\r"):
        raise SystemExit("entry must be a single line")
    if len(text) > CHAR_LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d limit" % (len(text), CHAR_LIMIT)
        )


def main():
    check_gate(EXCUSE)
    target = pick_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")
    print("wrote %d characters to %s" % (len(EXCUSE), target))


if __name__ == "__main__":
    main()
