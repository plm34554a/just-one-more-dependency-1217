"""Just One More Dependency — entry program.

Writes a single one-line excuse to /output/entry.txt (falling back to a
local output/ directory when /output is not writable, e.g. local runs).
Pure standard library, no dependencies — unlike the excuse itself.
"""

import os

LINE = (
    "Just one more, please: if I write these three lines, it's my bug; "
    "if a package does, it's a supply-chain incident, "
    "and incidents get postmortems, not blame."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    candidates = [
        "/output",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"),
    ]
    path = None
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            candidate = os.path.join(out_dir, "entry.txt")
            with open(candidate, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            path = candidate
            break
        except OSError:
            continue
    if path is None:
        raise RuntimeError("could not write entry.txt anywhere")
    print(LINE)
    print(f"({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
