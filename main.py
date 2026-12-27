#!/usr/bin/env python3
"""Balanced brackets checker.

Reads the sole /input/<id>.in file and writes /output/<id>.out with one
"true" / "false" line per input line.  Only the bracket bytes ()[]{} are
counted; every other byte is ignored.  Lines are separated by LF only.
"""

import os

# Bytes kept by the whole-file filter: LF plus the six bracket bytes.
_KEEP = frozenset((10, 40, 41, 91, 93, 123, 125))
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

# Expected closer for each opener byte (other entries are unused).
_EXPECTED = [0] * 256
_EXPECTED[40] = 41    # ( -> )
_EXPECTED[91] = 93    # [ -> ]
_EXPECTED[123] = 125  # { -> }

_TRUE = b"true\n"
_FALSE = b"false\n"


def _is_balanced(brackets: bytes) -> bool:
    """True iff this bracket-only byte string is correctly nested."""
    if not brackets:
        return True
    if len(brackets) & 1:
        return False

    # For long lines, first collapse adjacent matched pairs in C speed.
    # Deleting an adjacent matched pair preserves balancedness, and a
    # non-empty sequence with no adjacent matched pair cannot be balanced
    # (any non-empty balanced sequence has an innermost adjacent pair).
    # Bail out to the stack scan when progress is slow (deep nesting),
    # so the worst case stays a single linear pass.
    if len(brackets) > 128:
        for _ in range(16):
            reduced = (
                brackets.replace(b"()", b"")
                .replace(b"[]", b"")
                .replace(b"{}", b"")
            )
            if reduced == brackets:
                return False
            if not reduced:
                return True
            slow = len(brackets) - len(reduced) < max(8, len(brackets) // 8)
            brackets = reduced
            if slow:
                break

    stack = bytearray()
    append = stack.append
    pop = stack.pop
    expected = _EXPECTED
    for c in brackets:
        if c == 41 or c == 93 or c == 125:  # ) ] }
            if not stack or pop() != c:
                return False
        else:  # ( [ {
            append(expected[c])
    return not stack


def solve(data: bytes) -> bytes:
    """Map raw input bytes to raw output bytes (pure; used by tests)."""
    if not data:
        return b""
    # One C-speed pass dropping every byte except LF and brackets.
    # Splitting the filtered bytes on LF gives exactly the bracket
    # content of each original line, in order.  Other line-separator
    # lookalikes (VT, FF, U+0085, U+2028, U+2029, CR) are just bytes
    # that get deleted, so they never split a line.
    lines = data.translate(None, _DELETE).split(b"\n")
    if data.endswith(b"\n"):
        # The element after the final trailing LF is not a line.
        lines.pop()
    return b"".join(_TRUE if _is_balanced(line) else _FALSE for line in lines)


def main() -> None:
    names = sorted(name for name in os.listdir("/input") if name.endswith(".in"))
    if not names:
        return
    name = names[0]
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()
    os.makedirs("/output", exist_ok=True)
    out_name = name[: -len(".in")] + ".out"
    with open(os.path.join("/output", out_name), "wb") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
