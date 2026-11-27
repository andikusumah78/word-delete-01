"""The Word You'd Delete From the Dictionary.

Writes one word to /output/entry.txt: the single word this entry
would erase from the dictionary forever. Pure standard library.

The word: "whatchamacallit" -- the word you reach for when you have
forgotten the name of the thing. Erase it, and the language loses the
one word that exists precisely for not knowing the word. The gap it
leaves is the joke: from then on, nobody can ever again say what
that... that... that thing is called.
"""

import os

WORD = "whatchamacallit"


def entry_output_path():
    """Return the entry output path, honouring MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def validate_word(word):
    """Check the word satisfies the bounty gate: 1-77 chars, not blank."""
    if not isinstance(word, str):
        raise TypeError("entry word must be a string")
    if not word.strip():
        raise ValueError("entry word must not be blank")
    if len(word) > 77:
        raise ValueError("entry word must be at most 77 characters")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return word


def main():
    word = validate_word(WORD)
    path = entry_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(word + "\n")


if __name__ == "__main__":
    main()
