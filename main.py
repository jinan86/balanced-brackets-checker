"""Balanced brackets checker.

Reads the single /input/<id>.in file and writes /output/<id>.out with one
"true"/"false" line per input line. Only the bytes for ()[]{} matter; every
other byte (quotes, backslashes, angle brackets, UTF-8 bytes of Unicode
brackets, BOM, NUL, control bytes) is ignored. Lines are separated by LF
only, so VT/FF and the UTF-8 bytes of U+0085/U+2028/U+2029 stay inside a
line and are simply ignored as non-bracket bytes.
"""

from pathlib import Path

# Bytes kept by the fast C-level filter: LF plus the six bracket bytes.
_KEEP = bytes([10, 40, 41, 91, 93, 123, 125])
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

_OPENERS = frozenset((40, 91, 123))  # ( [ {
_MATCH = {41: 40, 93: 91, 125: 123}  # closer byte -> matching opener byte


def _line_balanced(line: bytes) -> bool:
    """True iff brackets in one filtered line nest correctly (stack scan)."""
    stack = []
    push = stack.append
    pop = stack.pop
    for byte in line:
        if byte in _OPENERS:
            push(byte)
        elif not stack or pop() != _MATCH[byte]:
            return False
    return not stack


def solve(data: bytes) -> bytes:
    """Map raw input bytes to raw output bytes, one verdict per line."""
    if not data:
        return b""
    # One C pass drops every byte that is neither a bracket nor LF.
    filtered = data.translate(None, _DELETE)
    lines = filtered.split(b"\n")
    # Input ends with a single trailing LF; drop the empty tail after it.
    # (An empty final line is two trailing LFs, leaving one empty line.)
    if lines and lines[-1] == b"":
        lines.pop()
    out = [b"true" if _line_balanced(line) else b"false" for line in lines]
    if not out:
        return b""
    return b"\n".join(out) + b"\n"


def main() -> None:
    input_dir = Path("/input")
    inputs = sorted(input_dir.glob("*.in"))
    if len(inputs) != 1:
        raise SystemExit(f"expected exactly one /input/*.in, found {len(inputs)}")
    source = inputs[0]
    data = source.read_bytes()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / (source.stem + ".out")
    target.write_bytes(solve(data))


if __name__ == "__main__":
    main()
