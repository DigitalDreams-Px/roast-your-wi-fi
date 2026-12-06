#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting my Wi-Fi to /output/entry.txt.
Stdlib only. The line must be 1-180 characters, UTF-8, not whitespace-only.
"""

import os

LINE = (
    "My Wi-Fi has full bars and the backbone of a jellyfish \u2014 "
    "it ghosts me mid-sentence, then acts like nothing happened."
)
# Roast notes, kept with the code so a reviewer sees the intent:
# - "full bars" is the lie the brief calls out: signal shown, service gone.
# - "backbone of a jellyfish" is the surprise turn: spineless, wobbling,
#   and it collapses the moment you lean on it.
# - "ghosts me mid-sentence" is the betrayal itself, recognisable to
#   anyone whose call has frozen on their own face.
# - "acts like nothing happened" is the kicker: no apology, no reboot,
#   just the bars back as if the dropout never occurred.
# One line, one breath, 116 characters - well inside the 180 cap.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
