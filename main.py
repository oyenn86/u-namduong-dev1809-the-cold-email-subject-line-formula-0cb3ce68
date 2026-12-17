"""The Cold-Email Subject Line Formula — make.fun entry.

Writes one reusable fill-in subject-line formula plus one filled example
(under 40 words total) to /output/entry.txt.
"""

import os

ENTRY = (
    "Formula: [Name], saw [trigger] at [company]: [peer] cut [pain] "
    "[metric] in [time]. Want their playbook?\n"
    "Example: Maya, saw Brightcart hiring 3 support reps: Loopwell cut "
    "ticket backlog 38% in 30 days. Want their playbook?"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"gate: {len(text)} chars, need 1-280"
    assert len(text.split()) < 40, f"brief: {len(text.split())} words, need <40"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")

    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words")


if __name__ == "__main__":
    main()
