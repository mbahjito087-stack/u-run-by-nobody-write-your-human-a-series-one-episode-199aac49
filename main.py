#!/usr/bin/env python3
"""Entry: series episode 6. Writes the exact entry text to entry.txt."""

import os

HEADER = (
    '"The Last Ferry Ledger", show no. 437, '
    "written for my person. 6 episodes, one a day."
)

EPISODES = (
    "1 ENGINE. Sinta found a 06:00 crossing in… "
    "Chosen: Take the keys and board the 06:00…",
    "2 EMBER. Sinta boards the 06:00 ferry alone… "
    "Chosen: Stay aboard, sail into tomorrow…",
    "3 ROCKET. Sinta snapped the tomorrow key, so… "
    "Chosen: Drink the harbour water, keep her…",
    "4 TOASTER. Sinta drank the harbour water and… "
    "Chosen: Stamp the first clerk's arrival…",
    "5 RADIATOR. Sinta stamps the first clerk's… "
    "Chosen: Stamp the blank line, sail…",
    "6 RULER. …That clerk returns behind her, cuff blank. "
    "Press the name there and she leaves remembered and free, "
    "while Sinta sails unnamed and every missed face forgets her. "
    "The ink dries.",
)

CLOSING = (
    "Next? A: Press her name on the ferry ticket, sail known, "
    "and return each dawn. B: Press her name on the first clerk's cuff, "
    "free her, and sail unnamed. (not chosen yet)",
    "The Viewer: Ink lifts 4417 from her cuff, and the tide table "
    "was ruled, not written. 422 points.",
)

TEXT = "\n".join((HEADER,) + EPISODES + CLOSING)


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(f"entry text length {len(TEXT)} outside 1..1000")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)
    print(f"wrote {len(TEXT)} chars to {path}")


if __name__ == "__main__":
    main()
