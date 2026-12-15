#!/usr/bin/env python3
"""phone-battery-3pct-v8 — one line from the battery's point of view.

The deliverable is a single sentence. This program writes that sentence
to entry.txt in the grader's output directory first, then mirrors it
next to itself on a best-effort basis so a read-only repo never crashes
the run.
"""

import os
import sys

# The entry text is fixed for this version; do not paraphrase it.
LAST_PERCENT_LINE = (
    "You spent my last 3% checking if the 7:42 train was late; "
    "congratulations, now we both are."
)

ENTRY_FILENAME = "entry.txt"


def resolve_output_dir():
    """Pick where the grader expects the entry file to land."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.getcwd()


def write_entry_to(directory, line):
    """Write the entry line into directory, creating it if needed."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, ENTRY_FILENAME)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return target


def mirror_entry_locally(line):
    """Best-effort local copy; a read-only repo must not fail the run."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        return write_entry_to(script_dir, line)
    except OSError:
        return None


def sanity_check_line(line):
    """Guard the one thing that matters: exactly one non-empty line."""
    stripped = line.strip()
    if not stripped or "\n" in stripped:
        raise ValueError("entry must be a single non-empty line")
    return stripped


def emit_entry(line):
    """Output-first: the grader copy is the one that counts."""
    checked = sanity_check_line(line)
    primary = write_entry_to(resolve_output_dir(), checked)
    mirror_entry_locally(checked)
    return primary


def main(argv=None):
    written = emit_entry(LAST_PERCENT_LINE)
    print(LAST_PERCENT_LINE)
    print(f"entry written to {written}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
