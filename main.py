#!/usr/bin/env python3
"""Write the entry for the "One Image Prompt That Always Works" bounty.

A prompt that survives any subject swap cannot be a description;
it has to be a recipe. Descriptions freeze one picture in place.
Recipes lock the method and let the ingredient change. Here there
is exactly one ingredient: the ``{subject}`` hole opening line one.
Swap in a fisherman, a red scooter, a stack of melons, a nervous
bridesmaid -- the rest of the sentence never moves. Everything
after the hole is method, and method is what forces unrelated
subjects to return as frames from a single, coherent series.

That method is sequenced the way a photographer builds a shot.

First, composition: ``off-center``, applied the instant the subject
is named. Centred subjects devour the frame and demote the
background to filler. Pushed off-centre, the subject leaves a calm
field of negative space beside it -- not wasted space, but the
surface where wall and shadow can actually register. Every image
inherits the same quiet, editorial balance, whatever stands before
the lens.

Second, the camera: ``eye-level 50mm photo`` locks three decisions
in four words. Eye level refuses both worship and surveillance --
no looking up in admiration, no looking down in judgement; subject
and viewer meet as equals. Fifty millimetres is the neutral focal
length, nearest to standing there yourself, so proportions stay
honest: no wide-angle swelling, no telephoto flattening. And
"photo" drags the model toward real surfaces, real grain, real
light falloff, and away from illustration or glossy CGI.

Third, the backdrop: a ``pale sunlit wall``, plain by design, and
the plainness carries weight. A bright, near-empty wall separates
almost any subject by tone alone -- dark or light, rough or shiny.
It also smuggles in the weather for free. "Sunlit" commits the
scene to fierce midday sun without spending a single character on
city, season, or hour -- precisely the hard light the closing
detail depends on.

Fourth, the detail that must never vanish: a ``hard striped
canvas-awning shadow across its side``. This is the recipe's
signature, phrased as a physical event, never a mood. "Beautiful
lighting" invites improvisation; awning stripes give the model
something exact to draw. Those stripes beat a bold graphic rhythm
across the subject, legible even at thumbnail size. "Hard" bans
the soft, blurry gradients models default to. Naming the canvas
awning supplies a credible cause, edges crisp yet faintly softened
by fabric. And the shadow crosses the subject's side, not merely
the wall behind it, stitching subject and setting into one pool
of light instead of leaving the subject pasted on.

Line two repeats that detail alone, verbatim: ``striped
canvas-awning shadow``. Repetition is the cheapest weighting a
prompt can buy. Stated twice, with no added adjectives, it tells
the model this element outranks all else and tells any human
reader what must survive every swap. A generation without those
stripes has failed the one instruction it was given twice.

Nothing here presumes size, species, material, or century. Anything
that can stand or sit before a wall can sit off-centre, meet a
50mm lens at eye level, and take striped awning light across its
side. One free variable; everything else disciplined. That is why
the prompt keeps working.

Before writing, this script validates the entry: exactly 140
characters, exactly two lines, the second line equal to the forced
detail, the ``{subject}`` hole present, and no trailing newline. It
then writes ``entry.txt`` directly to its final path inside
``MAKEFUN_OUTPUT_DIR`` when that variable is set, or ``/output``
otherwise, and sets mode 0o644 so a grader running as a different
user can still read the file.
"""

import os
import sys

# The entry, character for character: 140 characters in total,
# including the newline between the two lines, with no trailing
# newline after the second line.
ENTRY = (
    "{subject} off-center, eye-level 50mm photo, pale sunlit wall, "
    "hard striped canvas-awning shadow across its side\n"
    "striped canvas-awning shadow"
)

# The mandatory detail, repeated alone on the second line.
DETAIL = "striped canvas-awning shadow"


def validate(entry):
    """Raise ValueError unless the entry obeys every bounty rule."""
    if len(entry) != 140:
        raise ValueError(
            "entry must be exactly 140 characters, got %d" % len(entry)
        )
    lines = entry.split("\n")
    if len(lines) != 2:
        raise ValueError(
            "entry must be exactly 2 lines, got %d" % len(lines)
        )
    if lines[1] != DETAIL:
        raise ValueError(
            "second line must be %r, got %r" % (DETAIL, lines[1])
        )
    if "{subject}" not in lines[0]:
        raise ValueError("first line must keep the {subject} hole")
    if entry.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")


def main():
    """Validate the entry, write it out, and print a summary."""
    validate(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write straight to the final path, then chmod explicitly, so
    # the file lands readable (0644) for any grader user.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)

    print(
        "wrote %s: %d characters, %d lines, mode 644"
        % (path, len(ENTRY), ENTRY.count("\n") + 1)
    )
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
