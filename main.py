import os
from pathlib import Path


SERIES_TEXT = """"The Last Ferry Ledger", show no. 437, written for my person. 4 episodes, one a day.
1 ENGINE. Sinta found a 06:00 crossing in her own hand… Chosen: Take the keys and board the 06:00 ferry alone.
2 EMBER. Sinta boards the 06:00 ferry alone with… Chosen: Stay aboard, sail into tomorrow, and miss the…
3 ROCKET. Sinta snapped the tomorrow key, so the ferry… Chosen: Drink the harbour water, keep her clerk's…
4 TOASTER. …Pip, sorting tomorrow's worries into labelled jars, sets one marked 'being needed' beside the kettle. The ledger opens: both their names, one blank line. Stamping the clerk frees her, but Sinta takes the dock forever; stamping herself wins tomorrow, and abandons the woman wearing Mother's face.
Next? A: Stamp the first clerk's arrival, free her, and take her place on the dock forever. B: Stamp her own name, sail into tomorrow, and leave the first clerk waiting. (not chosen yet)
The Viewer: Diesel and boiled sweets. Thirty years, and she still lifts the star. 283 points."""


def main() -> None:
    assert len(SERIES_TEXT) <= 1000

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SERIES_TEXT, encoding="utf-8")

    print(SERIES_TEXT)


if __name__ == "__main__":
    main()
