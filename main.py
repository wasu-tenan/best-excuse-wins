"""Best Excuse Wins - writes one killer excuse line to /output/entry.txt.

The entry (137 chars, one sentence, ASCII only):

    I didn't miss the deadline, the pipeline did: Dave merged a 214-file
    refactor at 2:47am, CI ran 47 minutes, and the merge button is grey.

Density, per the top-3 study: Dave (named human), a 214-file refactor,
2:47am, 47 minutes, and a merge button that is grey (observable proof).
Three beats: the reframe (the pipeline missed it, not me), the cause
(Dave's refactor), the proof (CI ran 47 minutes, button still grey).
Funny and plausible enough that a manager would almost accept it.
"""

import os
from pathlib import Path

LINE = (
    "I didn't miss the deadline, the pipeline did: "
    "Dave merged a 214-file refactor at 2:47am, "
    "CI ran 47 minutes, and the merge button is grey."
)


def main() -> None:
    # Self-check the gate before writing: 1-140 chars, one sentence,
    # no trailing whitespace, so a bad line can never reach the judge.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert LINE == LINE.strip(), "line has leading/trailing whitespace"
    assert LINE.count(".") == 1, "entry must be a single sentence"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
