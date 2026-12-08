"""Office One-Liner Open entry: write one office joke to /output/entry.txt."""

import os

LINE = (
    "The new hire asked who approves expenses. "
    "We sent her to Finance. Finance sent her to Legal. "
    "Legal sent her back to us. She approves them now."
)


def validate_line(line: str) -> None:
    assert isinstance(line, str) and line.strip(), "line must be non-empty"
    assert 1 <= len(line) <= 280, f"line must be 1-280 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    assert line == line.strip(), "line must not have leading/trailing whitespace"


def main() -> int:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Re-read verification: the written file must match the line exactly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "re-read mismatch: written file differs from LINE"
    validate_line(written)
    print(f"Wrote {path}: {len(LINE)} chars, valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
