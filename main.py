# SPDX-License-Identifier: MIT
"""Write the houseplant note for the person who forgot to water it.

ponytail: one literal line, courtesy surface, sting in the final clause,
no trailing newline.
"""
import os

NOTE = "You quarter-turn the monstera faithfully every week; I have greeted you dusty-side first since spring."


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
