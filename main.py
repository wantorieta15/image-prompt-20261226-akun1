#!/usr/bin/env python3
"""Emit the entry for "One Image Prompt That Always Works".

Think of the prompt as a small stage set with exactly one swappable
actor. The slot marked ``{subject}`` can hold a grandmother, a
saxophone, a wet dog, or a stack of oranges; everything around that
slot stays nailed down. That tension is the whole trick: the picture
is free to change its cast while the staging, the lens, and the
afternoon light keep signing every result as part of one series.

The first line walks through the staging in the order a photographer
would set it up:

1. Placement before anything else. The subject is named up front,
   where image models pay the most attention, and in the same breath
   it is shoved ``off-center``. Centring would fill the frame and
   leave the rest of the sentence with nothing to do. Pushing the
   subject aside opens a quiet stretch of empty frame beside it, and
   that emptiness is what lets the wall and the shadow read as
   composition instead of decoration.

2. Then the camera is pinned down: ``eye-level 50mm photo``. Looking
   straight at the subject, neither up in admiration nor down like a
   security camera, keeps the encounter honest. A 50mm lens roughly
   matches how a person standing there would see the scene, so faces
   do not bulge and backgrounds do not collapse. Calling it a photo,
   rather than a picture or a render, nudges the model toward grain,
   skin, dust, and real light falloff instead of polished CGI.

3. Behind the subject goes a ``pale sunlit wall`` -- intentionally
   plain, intentionally bright. A light wall separates almost any
   subject by tone alone, whatever its colour or material, and it
   quietly explains the strong sun without burning characters on a
   street, a town, or a season. The word "sunlit" also locks the
   scene into hard midday daylight, which the last beat depends on.

4. Last comes the non-negotiable detail: a ``hard striped
   canvas-awning shadow across its side``. Vague praise like
   "beautiful lighting" lets a model improvise; a named physical
   event does not. Stripes stamp a bold graphic rhythm across the
   subject that survives even at thumbnail size. "Hard" rules out the
   soft gradients models reach for by default. Naming the canvas
   awning gives the shadow a believable cause, with edges that are
   crisp yet faintly softened by fabric. And landing the stripes
   across the subject's side, not merely on the wall behind it,
   stitches subject and setting into the same pool of light.

The second line repeats the detail by itself: ``striped
canvas-awning shadow``. Saying it twice is the cheapest weighting
tool a prompt has -- no extra adjectives, just the same instruction
again, so the model treats the shadow as mandatory and a human
reader understands it must survive every subject swap.

Nothing here presumes a size, a species, a material, or a century.
If it can stand or sit in front of a wall, it can sit off-centre,
meet a 50mm lens at eye level, and take striped awning light across
its side. Change the one slot and the image is new; keep the staging
and the series holds together. One free variable, everything else
disciplined -- that is what makes the prompt reusable.

Before writing, the script checks the entry against the rules: 1 to
140 characters in total, exactly two lines, the second line equal to
the forced detail, and no trailing newline. It then writes
``entry.txt`` straight to its final path -- no temporary file and no
atomic replace -- inside ``MAKEFUN_OUTPUT_DIR`` when that variable is
set and ``/output`` otherwise, finally setting mode 0o644 so a
grader running as a different user can still read the file.
"""

import os
import sys

# The exact entry: 140 characters including the newline between the
# two lines, and no trailing newline at the end.
ENTRY = (
    "{subject} off-center, eye-level 50mm photo, pale sunlit wall, "
    "hard striped canvas-awning shadow across its side\n"
    "striped canvas-awning shadow"
)

# The forced detail that the second line must repeat verbatim.
DETAIL = "striped canvas-awning shadow"


def validate(entry):
    """Check the entry against the bounty rules; raise on failure."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(entry)
        )
    lines = entry.split("\n")
    if len(lines) != 2:
        raise ValueError(
            "entry must be exactly 2 lines, got %d" % len(lines)
        )
    if lines[1] != DETAIL:
        raise ValueError(
            "second line must be the detail %r, got %r"
            % (DETAIL, lines[1])
        )
    if entry.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    if "{subject}" not in lines[0]:
        raise ValueError("first line must keep the {subject} slot")


def main():
    """Validate the entry and write it to the output directory."""
    validate(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write directly to the final path and chmod explicitly.  A
    # temporary-file-plus-replace dance can leave the file at mode
    # 0600, which a grader running as another user cannot read.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)

    print("wrote %s (%d characters, 2 lines)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
