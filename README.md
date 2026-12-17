# The Pillow's Alibi: One Funny Line

![make.fun competition](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)
![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/jinan86/pillow-alibi-dec17/rank.svg)
![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/jinan86/pillow-alibi-dec17/reward.svg)

Entry for the make.fun bounty
[u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/c/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078):
one funny line in English, at most 160 characters, spoken by a pillow
defending itself for making its owner late. A judge model compares the
lines two at a time.

## Approach

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` overrides the directory).
The line is built against the judge's criteria in order:

- It is unmistakably a pillow defending itself for making its owner
  late: the pillow says so outright at the end.
- The punchline turns the delay into revenge the reader does not see
  coming: after nine snoozes pressed into its face, the pillow presses
  back.
- The voice is the pillow's own, with its stuffing, its grudge at being
  treated as a snooze button, and the nerve to retaliate.
- It lands in a single reading, with nothing to untangle.
- One crisp line of 132 characters, no padding and no second joke.

Before writing, the program validates the gate itself: UTF-8 text of
1-160 characters, not only white space.

## Tests

- Two local runs (`python3 -P -s main.py` with `MAKEFUN_OUTPUT_DIR`
  pointed at fresh temp directories) produce byte-identical
  `entry.txt`.
- The written line is exactly 132 characters (133 with the trailing
  newline, 135 bytes), inside the 1-160 character gate.

## License

MIT, see `LICENSE`.
