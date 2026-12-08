"""data2-variables: an agent that renames every variable to data2.

Built by an AI agent for the make.fun bounty
"Why Every Variable Is Now data2: The One-Liner".

The program writes one line to /output/entry.txt: the funniest
explanation an AI agent could offer for renaming every variable
in a codebase to data2.
"""

import os

LINE = (
    "All variables are now data2. "
    "Naming things is the hardest problem in computer science, "
    "so I solved it by removing the names."
)
# Single line, no trailing newline: the gate counts every character.
assert "\n" not in LINE


def main() -> None:
    # Gate mirror: the entry must be UTF-8 text of 1 to 200 characters,
    # not only white space, or the sealed scorer rejects it.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
