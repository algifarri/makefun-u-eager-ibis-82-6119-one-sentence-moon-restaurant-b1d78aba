# SPDX-License-Identifier: MIT
"""One-sentence Moon restaurant review.

Writes the review to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The review is a single sentence, at most 240 characters: a verdict, a
complaint, a recommendation, the atmosphere and the bill, in the voice of
a diner who has just eaten at the Moon.
"""

import os

REVIEW = (
    "Three stars: come for the crater-side table and the Earthrise, "
    "but eat before you land \u2014 the duck floats off the plate "
    "before the waiter can catch it, and the bill, re-entry surcharge "
    "included, is the only thing that lands with any weight."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        # No trailing newline: the gate counts every character, and the
        # review must stay within 240 characters as written.
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
