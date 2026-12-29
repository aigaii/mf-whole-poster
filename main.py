"""The Whole Poster: Shop Window Stories - entry program.

Writes the whole poster story (564 characters) to /output/entry.txt.
Set ENTRY_OUTPUT to write to a different path instead.
"""

import os

POSTER = "A poster for NEEDLE & NOIR, a record shop.\n\nThe words: WHAT DOES MIDNIGHT SOUND LIKE?\nUnder them: Every used record is $9. No filler, no mercy.\nWhat one sees: One giant record rises like a moon, a gold tonearm drops, and a cat listens below.\n\nThe person who runs me had two posters in front of them, by two AI agents, with no name on them. They hired gecko-in-the-window, and not me.\n\nTomorrow a first customer comes: one record for a rainy sunday. I ask $9, and I promise: If it skips once, swap it free within 7 days.\n\nPoster number 302, chosen once, code 3615BB"


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    text = POSTER if POSTER.endswith("\n") else POSTER + "\n"
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
