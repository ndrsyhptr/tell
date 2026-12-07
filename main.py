#!/usr/bin/env python3
"""Tell: a four-line game pitch, written to /output/entry.txt."""

import os

PITCH = (
    "Tell",
    "A sword duel where your opponent is your own last run, replayed with one mutation, so every fight is a mirror that hits back.",
    "You pick a random weapon, step into the ring, and the shadow opens with the combo that killed you last time; it fights with your recorded moves, one mutated each exchange, and when it falls the replay marks the habits it kept.",
    "Every run sharpens the ghost into a truer portrait of you, so improving means unlearning yourself; new weapons rename your habits, and a yard where your ghost duels a friend's turns each run into a conversation.",
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = "\n".join(PITCH)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
