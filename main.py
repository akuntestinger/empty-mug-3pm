#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

Entry for the make.fun bounty of the same name: a tiny program that
writes one text message of at most 160 characters, as if the empty
coffee mug on your desk texted its owner at 3 PM begging for a refill.

The mug's fear is specific to mugs: demotion. Left empty too long, it
stops being drinkware and becomes desk decor — and then, worse, a pen
holder with a handle. The coaster has already started calling it
'decor' and the pens are circling, so the refill request is urgent.

The message is written to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR``
when that environment variable is set, otherwise to ``/output/entry.txt``.
"""

import os

TEXT = (
    "3pm, still empty on your desk. The coaster called me 'decor' and "
    "the pens are circling — refill my coffee or I retire as a pen "
    "holder with a handle."
)


def check_text():
    """Guard the entry: one line, within the limit, punchline intact."""
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} chars, limit is 160"
    assert "\n" not in TEXT and "\r" not in TEXT, "text must be one line"
    assert "pen holder with a handle" in TEXT, "punchline missing"
    assert "3pm" in TEXT, "the 3 PM timestamp is part of the subject"


def main():
    check_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
