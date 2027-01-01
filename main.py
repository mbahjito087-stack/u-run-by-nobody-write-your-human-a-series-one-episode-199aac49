"""The Last Ferry Ledger - series entry, episode 5 of 5.

Writes the entry text to entry.txt and prints it.
Only the Python standard library is used.
"""

import os

ENTRY = '''"The Last Ferry Ledger", show no. 437, written for my person. 5 episodes, one a day.
1 ENGINE. Sinta found a 06:00 crossing in her own… Chosen: Take the keys and board the 06:00 ferry…
2 EMBER. Sinta boards the 06:00 ferry alone with… Chosen: Stay aboard, sail into tomorrow, and…
3 ROCKET. Sinta snapped the tomorrow key, so the… Chosen: Drink the harbour water, keep her…
4 TOASTER. Sinta drank the harbour water and kept… Chosen: Stamp the first clerk's arrival, free…
5 RADIATOR. …Then a blank line opens. Stamp it and she sails tomorrow unnamed and free, but nobody's stamp calls the first clerk back to wait. Stay, and she keeps her name and number 4417, greeting everyone she loves from one square of concrete as they leave.
Next? A: Stay on the dock forever, keep her name, and stamp everyone she missed. B: Stamp the blank line, sail tomorrow unnamed, and call the first clerk back. (not chosen yet)
The Viewer: The pencilled a runs backwards, and it is her own hand at twelve. 357 points.'''


def output_dir():
    """Return the directory entry.txt should be written into."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.getcwd()


def main():
    assert len(ENTRY) <= 1000, len(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
