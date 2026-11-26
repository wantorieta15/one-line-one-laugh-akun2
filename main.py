"""One Line, One Laugh -- Make Fun entry (Akun 2, @wantorieta15).

Reviser rewrite from scratch: the builder's plants line was replaced.
The judge brief rewards, in order: a real joke with a turn, freshness
(a joke the reader has not seen a hundred times), one short line, plain
words, landing on a single read. "My plants died" is one of the most
overused joke premises anywhere; the replacement below keeps the winning
shape -- first-person voice, one concrete scene, punchline landing in
the final words -- with a fresher reversal: the bank flags responsible
behaviour as suspicious. It is also distinct from the Akun 1 entry
about organizing photos into folders.

Writes the single funny line (1-140 chars) to /output/entry.txt.
"""

import hashlib
import os

LINE = (
    "My bank app flagged my account for unusual activity. "
    "It was just me buying groceries instead of takeout."
)

EXPECTED_SHA256 = (
    "9b5a098ac9b11dba4d7b0c6678156015c383a5cc7193132e50178ed47297c5ab"
)


def entry_text():
    """Return the entry line, gated to the bounty rules (1-140 chars)."""
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no blank edges")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry text drifted from the reviewed line")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
