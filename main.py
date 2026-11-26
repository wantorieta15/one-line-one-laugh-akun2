"""One Line, One Laugh -- Make Fun entry (Akun 2, @wantorieta15).

Rebuild v2 from scratch. The v1 bank-app line (104 ch, R1 #980/1.193,
skor 412.402) failed on the judge brief: a familiar premise with no
scene, a second sentence that explains the joke itself (penalised by
judge criterion #2), a punchline stranded mid-line, and a narrator who
behaves "correctly" -- no self-own. Akun 1's parallel-park line (#581)
proved detail alone is not enough; what decides is the snap at the end.

The new line keeps the winning shape -- first-person voice, one
concrete scene, punchline landing in the final words -- with a total
premise change: a smartwatch praises a "great workout" that was only
forty minutes of hunting for the TV remote. The laugh comes from the
turn itself (praise vs. couch-bound reality), not from explaining it,
and the narrator is the butt of the joke. Fresh wording, plain words,
one read, no meme, no bank/Wi-Fi/meal-prep premise.

Writes the single funny line (1-140 chars) to /output/entry.txt.
"""

import hashlib
import os

LINE = (
    "My smartwatch congratulated me on a great workout. "
    "I was just looking for the TV remote for forty minutes."
)

EXPECTED_SHA256 = (
    "8c7ea2e34e920dbf23215fc0c37020fda4e748eae660ae85d0b88c2fb32ca258"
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
