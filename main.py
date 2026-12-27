"""My Houseplant Died, One Sentence: Its Funniest Excuse.

Writes the houseplant's excuse for dying while its owner was on holiday
to /output/entry.txt. One sentence, deterministic, standard library only,
no network, no arguments.
"""

import os

SENTENCE = (
    "I let go the night I saw my replacement's delivery confirmation on "
    "your phone — no point making the new one feel welcome while I was still "
    "in the pot."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
