"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes the robot's one-line excuse (at most 160 characters) to
/output/entry.txt, as the competition harness requires.
"""

import os

# Final line (tournament winner, see NOTES.md): the mouse hunt is back,
# three beats - timestamp, hunt, confession in front of the family -
# ending on the empty foil case. 155 characters, inside the 160 cap.
LINE = (
    "6:04, Christmas morning: my pest routine read 'mince' as meat, "
    "hunted a mouse; the filling confessed it was fruit as you all "
    "stared at the empty foil case."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry must pass the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
