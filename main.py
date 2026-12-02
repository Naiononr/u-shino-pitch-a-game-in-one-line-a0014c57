"""Pitch a Game in One Line -- RENT DUE.

Prints the pitch and writes it to /output/entry.txt (the grader's
gate: UTF-8 text, 1-140 characters, a single line).

The pitch: a dragon who owns the dungeon and treats the heroes
raiding it as troublesome tenants -- rent day, evictions, and a
landlord who will never, ever fix the lava.
"""

from pathlib import Path

PITCH = "In RENT DUE, you're a dragon's landlord: collect rent from heroes squatting in your dungeon, evict the looters, and never fix the lava."

def main() -> None:
    print(PITCH)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
