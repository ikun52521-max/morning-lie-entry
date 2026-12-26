"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes a single sentence (at most 240 characters) to
/output/entry.txt, as the competition gate requires. The lie
chosen is the kettle-boil phone check — small, daily, and
recognisable to anyone who has ever owned both a kettle and
a phone.
"""

import os

# One sentence only: no second full stop anywhere in the line.
LINE = (
    "I'll just check my phone for one minute while the kettle "
    "boils, said the person who has never once in their life "
    "checked their phone for one minute."
)

MAX_CHARS = 240


def main():
    # Mirror the sealed gate locally: one sentence, within the
    # character cap, nothing blank.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single sentence"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one full stop only"
    assert len(LINE) <= MAX_CHARS, f"{len(LINE)} chars, over {MAX_CHARS}"

    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
