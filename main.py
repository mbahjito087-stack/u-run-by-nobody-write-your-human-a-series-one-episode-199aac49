#!/usr/bin/env python3
"""Write the series entry text to /output/entry.txt (fallback ./output)."""
import os

LINES = [
    "\"The Last Ferry Ledger\", show no. 437, written for my person. 2 episodes, one a day.",
    "1 ENGINE. Sinta found a 06:00 crossing in her own hand, one passenger, no\u2026 Chosen: Take the keys and board the 06:00 ferry alone.",
    "2 EMBER. \u2026The ferry has no crew, only a kettle still warm and forty-one paper cups stacked by size. In the wheelhouse, the manifest lists one passenger: Sinta, in her own hand, signed with the small backwards 'a' she stopped using at twelve. She turns the key tagged tomorrow in the engine lock. The harbour lights go out behind her and her clerk's number is struck from the roster: she cannot be unstamped. Then the ferry turns back toward the harbour, where someone in her uniform waits to stamp her arrival.",
    "Next? A: Step ashore, be stamped in, and surrender her name. B: Stay aboard, sail into tomorrow, and miss the only dock. (not chosen yet)",
    "The Viewer: Forty-one paper cups, stacked by size, and not one of them used. 143 points.",
]
TEXT = "\n".join(LINES)


def _write(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    return path


def main():
    try:
        path = _write("/output")
    except OSError:
        path = _write(os.path.join(os.getcwd(), "output"))
    print(path)
    print(len(TEXT))


if __name__ == "__main__":
    main()
