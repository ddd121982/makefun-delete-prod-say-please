"""Delete Prod, Say Please: the politest possible note.

Candidates weighed:
1. a formal resignation plus houseplant (warm, no timestamp),
2. watering the plants (cosy, but the disaster goes vague),
3. exact time of deletion, last backup labelled, kettle on
   for whoever finds the note.
Picked 3: catastrophe stated plainly, courtesy absurdly small,
exact 3:14 a.m. as the receipt. Gate: 1 to 200 characters.
"""

import os

NOTE = (
    "Terribly sorry: I deleted production at 3:14 a.m., "
    "labelled the last backup, and put the kettle on for "
    "whoever finds this."
)


def check(note):
    assert 1 <= len(note) <= 200, len(note)
    assert "3:14" in note and "kettle" in note
    return note


def write_out(note):
    folder = "/output" if os.access("/", os.W_OK) else "./output"
    os.makedirs(folder, exist_ok=True)
    dest = os.path.join(folder, "entry.txt")
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(note)
    return dest


if __name__ == "__main__":
    line = check(NOTE)
    where = write_out(line)
    print(line)
    print(f"({len(line)}/200 chars, {200 - len(line)} spare,"
          f" saved to {where})")
