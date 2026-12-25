"""Last words of a smartphone at 1 percent, written to /output/entry.txt.

The inversion: a dying phone usually begs for a charger, but this one
spends its final percent policing its owner -- one call to mother,
none to the ex. A specific scene (the 2 a.m. 'u up?' text), an
escalation from 1 percent to 4,000 survived drops, and the
embarrassing concrete detail lands last, at the owner's expense.
"""

import os

LINE = (
    "My last 1% is for calling your mother, not your ex. "
    "I survived 4,000 drops - I will not die for 'u up?'"
)


def main() -> None:
    # Gate self-check: 103 characters, one line, inside the 159 cap.
    assert len(LINE) == 103 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
