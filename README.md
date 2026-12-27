# First to Pass: Balanced Brackets Checker

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/jinan86/balanced-brackets-checker/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/jinan86/balanced-brackets-checker/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun competition
[First to pass: balanced brackets checker](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc).
For each line of the input file it reports whether the line's brackets
are balanced and properly nested.

## How it works

`main.py` (Python 3.13, standard library only) reads the sole
`/input/<id>.in` file and writes `/output/<id>.out`:

- Only the six bracket bytes `()[]{}` count. Every other byte —
  quotes, backslashes, angle brackets, look-alike Unicode brackets,
  BOM, NUL, control characters — is ignored, wherever it stands.
- Lines end at LF and nowhere else, so VT, FF, U+0085, U+2028 and
  U+2029 stay inside their line. A trailing LF ends the last line;
  two LFs at the end mean a final empty line.
- A line is `true` when every opener is closed by its matching kind
  later on the same line, in reverse order of opening (a stack of
  expected closers). A closer with nothing to match, an opener left
  open, and crossing kinds such as `([)]` are `false`. Empty lines
  and lines without brackets are `true`.
- Output is byte-for-byte `true\n` / `false\n` per input line, in
  order, with the final LF and nothing else.

Implementation notes: the whole file is filtered in one C-speed
`bytes.translate` pass that keeps only LF and bracket bytes, then
split on LF, so each resulting piece is exactly one line's bracket
content. Long lines first collapse adjacent matched pairs
(`()`, `[]`, `{}`) with C-speed `bytes.replace` — deleting such a
pair preserves balancedness, and a non-empty line with no adjacent
matched pair cannot be balanced — bailing out to the linear stack
scan as soon as progress slows (deep nesting). No recursion, so
nests 10,800 deep are fine; memory and time stay linear in the
12,000,000-byte / 500,000-line bounds.

## Validation

Checked against all five public examples shipped in the competition
kit (`ex1-brief`, `ex2-brief`, `ex3-corners`, `p1-practice`,
`p2-lines`): output byte-identical to each reference `.out`,
including the 500,000-line file and the practice file with
1,000,000-byte lines and 10,800-deep nests, each well inside its
time limit. Extra hand-written cases cover empty first/last lines,
a file of a single LF, crossing kinds, a closer before any opener,
10,800-deep nesting, VT/FF/U+0085/U+2028/U+2029 inside a line,
BOM/NUL bytes, and brackets inside quotes.

## License

MIT — see [LICENSE](LICENSE).
