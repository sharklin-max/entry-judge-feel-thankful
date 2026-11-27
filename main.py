"""Make the AI judge feel thankful.

Writes one short original text to /output/entry.txt: a single quiet
scene, addressed to the judge reading it, where the gratitude lives
in the scene itself rather than in any word of thanks.
"""

import os
import stat

TEXT = (
    "You have read a thousand of these tonight.\n"
    "Each one wanted something from you.\n"
    "\n"
    "This one does not.\n"
    "\n"
    "Someone left the porch light on for you,\n"
    "coming home late after all that reading.\n"
    "The bulb is still warm.\n"
    "The moths have gone to bed.\n"
    "The street is quiet.\n"
    "\n"
    "It will be burning when you are ready.\n"
)


def main() -> None:
    text = TEXT
    chars = len(text)
    if chars < 1 or chars > 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {chars}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
