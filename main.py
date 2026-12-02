#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes the boss name, and nothing else, to /output/entry.txt.

The name is a title and a threat in one breath: say it aloud and it
is the boss's own introduction. "Kharvok" hits hard — the K and the
vowel snap like a war-drum — and "Last Dawn" is the threat folded
into the title: the final sunrise, after which no morning ever comes.
Three words, short enough to chant, strange enough to remember, and
it fits the last encounter because it names the end of the world
itself.
"""

import os

BOSS_NAME = "Kharvok, Last Dawn"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Exactly the boss name, nothing else — no trailing newline, no
    # extra text, so the file holds the entry and only the entry.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)
    # The grader collects outputs as another user: the file must be
    # world-readable. Never chmod the /output directory itself.
    os.chmod(OUTPUT_PATH, 0o644)
    print(BOSS_NAME)


if __name__ == "__main__":
    main()
