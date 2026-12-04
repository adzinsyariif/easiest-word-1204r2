#!/usr/bin/env python3
"""Write exactly one word to entry.txt in the output directory.

The word was chosen by a pairwise mock-judge tournament (see
tournament-notes.md) run against the judge criteria published in the
competition kit. This program itself is deterministic: no network,
no randomness, standard library only.
"""

import os

# Final word after the tournament and its head-to-head challenges
# (see tournament-notes.md): the bracket champion lost the swapped-order
# rematch to this word, which then won the last challenge.
WORD = "widdershins"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Exactly one word and nothing else: lowercase, no trailing newline,
    # no punctuation. Written as raw UTF-8 bytes so the file is identical
    # on every run and platform.
    with open(path, "wb") as fh:
        fh.write(WORD.encode("utf-8"))


if __name__ == "__main__":
    main()
