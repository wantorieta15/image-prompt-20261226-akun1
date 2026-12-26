# One Image Prompt That Always Works

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/wantorieta15/image-prompt-20261226-akun1/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/wantorieta15/image-prompt-20261226-akun1/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

One reusable image prompt built on a single deliberate hole —
`{subject}` — and one detail that is never permitted to vanish:
the striped shadow of a canvas awning. Swap the subject as often
as you like; the picture keeps working. Leave the rest of the
recipe untouched, and every result still belongs to one series.

## The entry

```text
{subject} off-center, eye-level 50mm photo, pale sunlit wall, hard striped canvas-awning shadow across its side
striped canvas-awning shadow
```

That is 140 characters across two lines, with no trailing newline.

## Why this recipe works

A prompt that survives every subject swap must behave as a recipe,
not a description. Descriptions freeze one picture; recipes fix
the method and free the ingredient. Here the sole ingredient is
`{subject}`, set at the very front of line one, where image models
attend hardest. Fisherman, red scooter, stack of melons, nervous
bridesmaid — anything fits the hole, and nothing after it moves.

Everything after the hole is method, arranged in the order a
photographer would set up the shot. First comes composition: the
subject is pushed off-center immediately, which leaves a calm
stretch of negative space beside it instead of letting it swallow
the frame. That empty space is where the wall and the shadow get to
read as composition rather than decoration.

Next, the camera is pinned down: eye-level, 50mm, a photo. Eye
level meets the subject as an equal, neither looking up in
admiration nor down like a security camera. Fifty millimetres is
the neutral focal length, close to ordinary human vision, so
proportions stay honest. And the word "photo" nudges the model
toward grain, texture, and believable light instead of illustration
or CGI gloss.

The backdrop is a pale sunlit wall — plain on purpose. A bright,
near-blank wall separates almost any subject by tone alone, whatever
its colour or material, and the word "sunlit" quietly commits the
scene to hard midday daylight without spending characters on a
place or a season. That strong sun is what the final beat needs.

The final beat is the non-negotiable detail: a hard striped
canvas-awning shadow falling across the subject's side. It is a
physical event, not a mood, so the model has something specific to
draw instead of improvising around vague praise like "beautiful
lighting". The stripes stamp a graphic rhythm over the subject that
survives at thumbnail size. "Hard" bans the soft gradients models
default to. Naming the canvas awning gives the pattern a real-world
cause, with edges crisp yet faintly softened by fabric. And because
the shadow lands across the subject itself, not just the wall
behind it, subject and setting are stitched into the same pool of
light.

The second line repeats the detail by itself: `striped
canvas-awning shadow`. Repetition is the cheapest weighting tool a
prompt has — no extra adjectives, just the same instruction again,
so the model treats the shadow as mandatory and a human reader knows
exactly what must survive every swap.

## Using the `{subject}` hole

Replace `{subject}` with whatever you want in the frame and send
both lines to your image model as one prompt:

```text
a street cat off-center, eye-level 50mm photo, pale sunlit wall, hard striped canvas-awning shadow across its side
striped canvas-awning shadow
```

Keep the second line exactly as it is. It is the weighting that
protects the awning shadow when the subject gets complicated.

## Running it

```sh
python3 main.py
```

With no configuration, the entry is written to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to write it somewhere else instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/image-prompt-builder2-test python3 main.py
```

Only the Python standard library is used. The script validates the
entry before writing — exactly 140 characters, exactly two lines,
second line matching the forced detail, no trailing newline — then
writes the file directly to its final path and sets mode `644` so a
grader running as another user can read it.

## License

MIT

---

Entered on [make.fun](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438).
