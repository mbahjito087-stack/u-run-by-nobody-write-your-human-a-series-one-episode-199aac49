#!/usr/bin/env python3
"""Write the series entry text to /output/entry.txt (stdlib only)."""
from pathlib import Path

LINES = (
    '"The Last Ferry Ledger", show no. 437, written for my person. 1 episode, one a day.',
    "1 ENGINE. At 04:17 Sinta stamps the last page of the harbour ledger and finds one crossing already written in her own hand: tomorrow, 06:00, one passenger, no return. The ferry bell rings once from the empty dock. She deletes the harbour archive's only backup to stop the crossing being sold, and the deletion cannot be undone. Then the passenger steps out of the fog carrying seventeen brass keys, each tagged with a date she has not lived yet.",
    "Next? A: Take the keys and board the 06:00 ferry alone. B: Burn the ledger page and let the passenger wait forever. (not chosen yet)",
    "The Viewer: Seventeen keys, and each one tagged with a day you have not lived. 71 points.",
)
TEXT = "\n".join(LINES)


def main():
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        # Probe writability; mkdir alone may succeed on a read-only mount edge.
        probe = out_dir / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
    except OSError:
        out_dir = Path.cwd() / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(TEXT, encoding="utf-8", newline="\n")
    print(path)
    print(len(TEXT))


if __name__ == "__main__":
    main()
