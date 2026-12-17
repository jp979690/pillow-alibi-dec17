#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for The Pillow's Alibi: One Funny Line."""

import os

TEXT = "I didn't make you late; I heroically held your head hostage because your alarm has been lying to you all week."

assert len(TEXT) + 1 <= 150


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
