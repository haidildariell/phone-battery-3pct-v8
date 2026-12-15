"""Final line: the 7:42 was late, and now the battery is too."""

import os
from pathlib import Path

SETUP = "You spent my last 3% checking if the 7:42 train was late"
PUNCHLINE = "congratulations, now we both are"


def compose():
    """One scene, one named departure, then the reversal lands."""
    return f"{SETUP}; {PUNCHLINE}."


ENTRY = compose()


def deliver(payload):
    """Write the judged output first; a local copy is best-effort only."""
    target_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        destination = target_dir / "entry.txt"
        destination.write_text(payload, encoding="utf-8")
        destination.chmod(0o644)
    except OSError:
        pass
    try:
        beside = Path(__file__).resolve().parent / "entry.txt"
        beside.write_text(payload, encoding="utf-8")
    except OSError:
        pass


def run():
    deliver(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    run()
