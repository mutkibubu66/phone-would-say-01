#!/usr/bin/env python3
"""The funniest thing your phone would say, in its own voice.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Pure Python 3 standard library only. Deterministic: no network, no
randomness, no clock, no environment-dependent behaviour beyond the
output directory. The grader runs this as `python3 -P -s /bot/main.py`
with /output mounted writable.
"""

import os
import stat

# The entry: one line, in the phone's own voice.
# Revision pass (2026-12-09): tightened the opener from "I have ..." to a
# deadpan state report, and sharpened the ending to "dies with me" so the
# punchline echoes the death in the same breath.
LINE = (
    "47 tabs, 2% battery, 3,000 photos of food "
    "— if I die right now, your whole personality dies with me."
)

MAX_CHARS = 199


def _output_dir() -> str:
    """Return a writable output directory.

    Prefer $MAKEFUN_OUTPUT_DIR ("/output" in the grader). Locally, where
    /output does not exist or is not writable, fall back to an `output`
    directory next to this script so the program still runs and can be
    tested the same way.
    """
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return preferred
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main() -> None:
    # Internal gate: the entry must be exactly one non-empty line,
    # no longer than the competition's 199-character limit.
    # (The line below is 100 characters, well inside the limit.)
    assert isinstance(LINE, str) and LINE, "line must be a non-empty string"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, over the {MAX_CHARS} limit"
    )

    out_dir = _output_dir()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # The grader reads /output as another user: the file must be
    # world-readable (0644).
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
