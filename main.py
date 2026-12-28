"""CSV column count: count fields per line under the brief's scanner.

A double-quote toggles the inside-quotes flag (a doubled quote inside
quotes is one literal quote, which for comma positions is the same as
toggling twice).  A comma outside quotes is a field boundary, so a
line's field count is its outside-quote commas plus one.  Lines end
only at LF; every other byte is ordinary content.
"""

import os
import re
from itertools import repeat

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"

# One quoted span: an opening quote, everything up to the next quote or
# the end of the line, and the closing quote if there is one.  Quotes
# pair up in order within a line (1st with 2nd, 3rd with 4th, ...), so
# deleting every span leaves exactly the commas that stand outside
# quotes.  A doubled quote inside quotes changes nothing here: it is
# a literal quote to the scanner, and toggling twice -- which is what
# pairing does -- also leaves the flag on, with no comma in between.
_QUOTED_SPAN = re.compile(rb'"[^"\n]*"?')

# _FIELD_COUNT_TEXT[n] is the output text for a line with n outside
# commas (n + 1 fields), for the common small counts.
_FIELD_COUNT_TEXT = [str(n + 1).encode("ascii") for n in range(10000)]


def solve(data):
    """Return one field count per LF-terminated line, as bytes."""
    if not data:
        return b""
    if 34 in data:  # a double-quote byte occurs somewhere
        data = _QUOTED_SPAN.sub(b"", data)
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The piece after the final LF is not another line; an empty
        # last line is the empty piece before that final LF.
        lines.pop()
    if not lines:
        return b""
    counts = list(map(bytes.count, lines, repeat(b",")))
    if max(counts) < len(_FIELD_COUNT_TEXT):
        return b"\n".join(map(_FIELD_COUNT_TEXT.__getitem__, counts)) + b"\n"
    return ("\n".join(str(count + 1) for count in counts) + "\n").encode("ascii")


def main():
    names = sorted(os.listdir(INPUT_DIR))
    chosen = None
    for name in names:
        if name.endswith(".in"):
            chosen = name
            break
    if chosen is None and names:
        chosen = names[0]
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if chosen is None:
        return
    with open(os.path.join(INPUT_DIR, chosen), "rb") as handle:
        data = handle.read()
    stem = chosen[:-3] if chosen.endswith(".in") else chosen
    with open(os.path.join(OUTPUT_DIR, stem + ".out"), "wb") as handle:
        handle.write(solve(data))


if __name__ == "__main__":
    main()
