# First to pass: CSV column count

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![make.fun rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/Rapisterr/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78-entry1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard)
[![make.fun reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/Rapisterr/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78-entry1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard)

Entry for the make.fun bounty
[First to pass: CSV column count](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78).

For each LF-terminated line of the input, the program outputs the
line's CSV field count under the brief's scanner: a double-quote
toggles the inside-quotes flag wherever it stands (a doubled quote
inside quotes is one literal quote), and a comma outside quotes is a
field boundary, so the count is the outside-quote commas plus one.
An empty line has one field, and lines end only at LF — every other
character, including other Unicode separators, is ordinary content.

The implementation works on raw bytes: quoted spans are removed with
a single regular-expression pass (quotes pair up in order within a
line, so this leaves exactly the outside-quote commas), then commas
are counted per line. This keeps even the largest inputs — hundreds
of thousands of lines or a megabyte-long line — well within the
time caps.

## Run

The program takes no arguments. It reads the only `.in` file in
`/input` and writes the matching `.out` file in `/output`:

```sh
python3 main.py
```
