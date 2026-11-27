"""Funniest Autocorrect Fail — make.fun entry.

One line, under 200 characters, that reads as a real autocorrect slip:
a text to Mom about bringing "my cousin" to Thanksgiving dinner, where
autocorrect turned cousin into cocaine — and the rehab detail makes the
wrong word land twice. A single sentence, 107 characters, verified by
running the program and measuring /output/entry.txt (107 chars, 107
bytes, one line, non-blank).

Tournament winner (7 candidates, scored 1-5 on specificity / surprise /
freshness): this line 5/5/4 = 14. Runners-up: professor "anal sex of
the data" 5/5/3 = 13, "roasting children for dinner" 4/5/4 = 13,
"session with the rapist" 5/5/2 = 12. The winner's edge is a concrete
scene (Thanksgiving dinner), a specific wrong word with a documented
autocorrect shape (cousin -> cocaine), and a second beat (just out of
rehab) that makes the wrong word detonate twice — while still reading
as a message someone actually sent, not a written joke.

The program writes the line to /output/entry.txt, the artifact the
house judge compares two at a time.
"""

import os

LINE = "Mom, I'm bringing my cocaine to Thanksgiving dinner, he just got out of rehab and he's doing so much better"


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
