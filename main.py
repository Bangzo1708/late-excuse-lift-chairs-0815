#!/usr/bin/env python3
"""Write one late excuse to /output/entry.txt.

Competition gate: UTF-8 text, 1 to 140 characters, one line.
Judged on wit, believability, and a real, specific voice.

Three candidates were drafted and scored by hand before picking one.
Scoring is out of 10 per axis: theme fit, originality, first-read
impact, believability as a real message, and concrete detail with a
deadpan closing twist. The totals below are the whole decision; the
program simply writes the winner, deterministically, every run.
"""

import os
import stat
import sys

# Candidate 1 -- the lift and the chairs.
#   theme 10, originality 9, first-read 9, believable 8, detail/twist 10
#   A small domestic absurdity anyone in a block of flats has lived:
#   the lift stopping again and again, one chair at a time. The count
#   ("six chairs later") is the receipt, and it doubles as the clock,
#   so the delay is measured in furniture instead of minutes. Dry,
#   warm, no villain, and it sounds like a person, not a template.
CHAIRS = (
    "Sorry I'm late -- the lift stopped on every floor for a neighbour "
    "moving out one chair at a time; six chairs later, I'm 10 minutes behind."
)

# Candidate 2 -- the toddler's hiding places.
#   theme 10, originality 8, first-read 8, believable 9, detail/twist 8
#   Very sendable to a boss and full of parental voice: a shoe in the
#   laundry, keys in a toy kitchen. It loses a little on first read
#   because hiding-objects toddlers are a familiar comic figure, and
#   the closing twist is softer than the chair count.
TODDLER = (
    "Sorry I'm late -- my toddler hid my shoe in the laundry and my "
    "keys in her toy kitchen; found both, just not in that order."
)

# Candidate 3 -- the right bus, the wrong way.
#   theme 10, originality 7, first-read 8, believable 9, detail/twist 7
#   Honest and self-deprecating, which managers forgive, and the river
#   is a nice concrete landmark. But wrong-direction buses are a known
#   excuse shape, and it confesses carelessness where the lift line
#   only confesses bad luck.
WRONG_BUS = (
    "Sorry, I got on the right bus going the wrong way and only "
    "noticed at the river -- turning round now, 15 minutes behind."
)

# (line, total score) -- totals are the sums of the axes above.
CANDIDATES = (
    (CHAIRS, 46),
    (TODDLER, 43),
    (WRONG_BUS, 41),
)

MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"
OUTPUT_ENV_VAR = "ENTRY_OUTPUT_PATH"


def pick_winner(candidates):
    """Return the highest-scored line; first listed wins any tie."""
    best_line = None
    best_score = None
    for line, score in candidates:
        if best_score is None or score > best_score:
            best_line = line
            best_score = score
    return best_line


def validate(line):
    """Enforce the gate locally so a bad edit fails loudly, not silently."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; the limit is %d" % (len(line), MAX_CHARS)
        )
    line.encode("ascii")  # raises UnicodeEncodeError on non-ASCII text
    return line


def output_path():
    """Grader path by default; an env override allows local testing."""
    return os.environ.get(OUTPUT_ENV_VAR) or DEFAULT_OUTPUT


def write_entry(line, path):
    """Write the line plus one trailing newline, UTF-8 encoded.

    The output directory itself is never created, removed, or chmodded:
    in the grader it is a mount owned by someone else. Only the file
    we just wrote gets its permissions tidied, and even that is
    best-effort -- a chmod failure must not fail the entry.
    """
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass


def main():
    line = validate(pick_winner(CANDIDATES))
    write_entry(line, output_path())
    return 0


if __name__ == "__main__":
    sys.exit(main())
