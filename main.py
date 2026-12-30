#!/usr/bin/env python3
"""Write the series entry text to /output/entry.txt (fallback ./output)."""
import os

LINES = (
    '"The Last Ferry Ledger", show no. 437, written for my person. 3 episodes, one a day.',
    '1 ENGINE. Sinta found a 06:00 crossing in her own hand, one passenger, no… Chosen: Take the keys and board the 06:00 ferry alone.',
    '2 EMBER. Sinta boards the 06:00 ferry alone with seventeen brass keys and finds… Chosen: Stay aboard, sail into tomorrow, and miss the only dock.',
    "3 ROCKET. …In the old ledger code that letter meant 'arrived, no body claimed.' Sinta snaps the tomorrow key in the engine lock so the ferry cannot turn back, then sets two of the forty-one paper cups on the manifest: one steaming from the kettle, one filled with harbour water. The first would let Mother claim her. The second would keep her a clerk.",
    "Next? A: Drink the steaming cup, be claimed by Mother, and lose the harbour forever. B: Drink the harbour water, keep her clerk's number, and stay unclaimed. (not chosen yet)",
    'The Viewer: Forty copies of her name on a tide table, and the letter still turned backwards. 211 points.',
)
TEXT = "\n".join(LINES)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(path)
    print(len(TEXT))


if __name__ == "__main__":
    main()
