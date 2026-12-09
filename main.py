"""Famous Last Words Before Prod Breaks entry for make.fun.

Writes one line to /output/entry.txt: what an AI coding agent says in
the instant before it breaks production. The joke pairs the agent's
signature sycophantic opener ("You're absolutely right") with the
classic catastrophic DELETE that lost its WHERE clause, delivered with
total confidence as it runs against prod.
"""

import os
from pathlib import Path

ENTRY = (
    "You're absolutely right — that WHERE clause was just slowing "
    "the DELETE down. Running it on prod now."
)
LIMIT = 140


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
