# SPDX-License-Identifier: MIT
"""Write the houseplant note for the person who forgot to water it.

ponytail: one literal line, courtesy surface, sting in the final clause,
no trailing newline.
"""
import os

NOTE = "You give the monstera her faithfully kept weekly turn; I have kept my dusty side toward you all spring."


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
