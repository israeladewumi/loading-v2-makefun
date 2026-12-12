"""Loading-screen tip entry for the make.fun real-life bounty.

The bounty asks for one loading-screen tip: a single sentence
of at most 25 words about surviving everyday adult life, in
second person with a touch of fake helpfulness. The sealed
gate checks that /output/entry.txt is UTF-8 text of 1 to 160
characters; the judge then compares tips head to head on fit,
a small familiar chore or indignity, one clean turn, loading
-screen voice, and quotability, in that order.

Why this line works:
- The chair that collects clean clothes is a near-universal
  adult indignity, named in the first clause with no setup
  wasted.
- The turn is a single reclassification: the chair is not
  storage, it is the place where clean laundry quietly
  becomes laundry again, so the consequence is the joke.
- "Tip:" plus "Your chair" keeps the fake-helpful loading
  voice, and the closing phrase is the sendable part, which
  is where the standing entry was weakest.

Gate: thirteen fresh candidates were graded pairwise against
the five judge criteria; this line shared the dev lead and
won the held-out re-grade of the top three, and beat the
standing entry on both the dev grading and the held-out
re-grade with the criteria order reversed. Record:
loading-v2-gate-0905-dec12.md.

Weakest leg, honestly: the chairdrobe is a recognisable meme
and the line carries no explicit game mechanic beyond the
"Tip:" frame, so its freshness lives in the phrasing of the
payoff rather than in a new scene; the duvet-cover and
tissue-snow runners-up both offer fresher images, and this
line wins on universality, turn and quotability instead.
That trade is deliberate.

The program is deterministic, uses only the standard library,
writes exactly one pinned line to /output/entry.txt with no
trailing newline, and reads the file back to verify the bytes.
"""

import os
import sys

ENTRY = (
    "Tip: Your chair is not a wardrobe; it's where clean "
    "laundry goes to become laundry again."
)

OUTPUT_PATH = "/output/entry.txt"
PINNED_LENGTH = 89
MAX_CHARS = 160
MAX_WORDS = 25

REQUIRED_PHRASES = (
    "Tip:",
    "Your chair is not a wardrobe;",
    "it's where clean laundry goes",
    "to become laundry again.",
)


def validate(text):
    """Check every format rule the bounty entry must satisfy."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be between 1 and 160 characters")
    if len(text) != PINNED_LENGTH:
        raise ValueError("entry length is pinned at 89 characters")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry must be at most 25 words")
    if len(words) != 16:
        raise ValueError("entry word count is pinned at 16 words")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = text.find(phrase)
        if found == -1:
            raise ValueError("missing required phrase: " + phrase)
        if found <= position:
            raise ValueError("required phrases are out of order: " + phrase)
        position = found
    return text.encode("ascii")


def main():
    payload = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("read-back verification failed")
    if written.endswith(b"\n"):
        raise RuntimeError("output must not end with a newline")
    if len(written) != PINNED_LENGTH:
        raise RuntimeError("output byte count is not 89")
    return 0


if __name__ == "__main__":
    sys.exit(main())
