#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import os

ENTRY = "Morning, champ — exam-day rules: lucky socks on, brave toast down, one question at a time. Pancakes tonight either way. Love, Dad"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
