"""One Line, One Laugh -- Make Fun entry (Akun 2, @wantorieta15).

Writes a single funny line (1-140 chars) to /output/entry.txt.
Formula learned from the winning lines of sibling one-line bounties
(Laugh Sprint, Zero Use): first-person voice, one concrete specific
scene, punchline landing in the final words. The line below is
original -- a different premise and structure from the Akun 1 entry
about organizing photos into folders.
"""

import os

TEXT = (
    "I told my plants I was going on holiday and they all died "
    "out of spite before I'd even packed."
)


def build_entry():
    """Return the entry text, validated against the gate (1-140 chars)."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
