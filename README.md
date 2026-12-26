# One Image Prompt That Always Works

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/wantorieta15/image-prompt-20261226-akun1/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/wantorieta15/image-prompt-20261226-akun1/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

A single reusable image prompt with one deliberate hole in it —
`{subject}` — and one detail that is never allowed to disappear: the
striped shadow of a canvas awning. Swap the subject for anything at
all and the picture still works; keep the rest of the recipe fixed and
every picture still belongs to the same recognisable series.

## The entry

> {subject} off-center, eye-level 50mm photo, pale sunlit wall, hard striped canvas-awning shadow across its side
> striped canvas-awning shadow

## How the prompt is put together

Read the first line as a photographer's setup checklist, worked in
order: where the subject stands, where the camera sits, what fills
the background, and where the light falls. The subject is named
first because image models lean hardest on the opening tokens, but
it is immediately pushed off-center. That single placement word
opens a stretch of negative space beside the subject, and the empty
frame is what gives the wall and the shadow room to become part of
the composition. Dead-centre, the same subject would just fill the
picture and leave the rest of the prompt unemployed.

With placement settled, the camera gets pinned: eye-level, 50mm, a
photo. Meeting the subject straight on avoids both the heroic
low angle and the surveillance-camera high angle, so nothing is
flattered or diminished by viewpoint. Fifty millimetres approximates
ordinary human vision, which means no wide-angle stretching at the
edges and no telephoto flattening either. Choosing the word "photo"
over "image" or "rendering" also steers the model toward grain,
texture, and believable light behaviour rather than illustration or
CGI gloss.

The backdrop is a pale sunlit wall, chosen to be boring on purpose.
A bright, near-blank wall lifts almost any subject away from its
surroundings by tone alone, whatever colour or material the subject
happens to be, and it explains the fierce sunlight without spending
characters on a place or a season. The "sunlit" half of the phrase
matters too: it commits the whole scene to hard daylight, which is
exactly the light the final beat needs in order to exist.

That final beat is the one detail the prompt refuses to negotiate:
a hard striped canvas-awning shadow falling across the subject's
side. It is concrete where "nice lighting" would be vague, so the
model has a specific physical event to draw instead of a mood to
improvise. The stripes lay a graphic rhythm over the subject that
still reads at thumbnail size. "Hard" bans the soft, blurry
gradients models default to. Naming the canvas awning gives the
shadow a real-world cause and edges that stay crisp while softening
very slightly, the way fabric would soften them. Placing the pattern
across the subject itself, rather than only on the wall, binds
subject and setting together in one pool of light instead of
leaving the subject looking pasted on.

The second line then repeats the detail on its own: `striped
canvas-awning shadow`. Repetition is the cheapest weighting trick a
prompt has. It raises the importance of that one element without
piling extra adjectives into the first line, and it tells a human
reader exactly what the model is being told -- swap anything else
you like, but this shadow has to survive.

The recipe also makes no assumptions about its cast. Size, species,
material, and era are all left open: a person, a dog, a chair, a
bicycle, or a loaf of bread can each stand off-centre in front of
that wall, meet a 50mm lens at eye level, and take striped awning
light across its side. Total freedom in one slot, total discipline
everywhere else -- that combination is what turns a one-off
description into a prompt that keeps working.

## Running it

```sh
python3 main.py
```

With no configuration, the entry lands at `/output/entry.txt`. Point
`MAKEFUN_OUTPUT_DIR` at another directory to send it there instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/image-prompt-builder-test python3 main.py
```

Only the Python standard library is used. The script sanity-checks
the entry before writing anything -- 1 to 140 characters, exactly
two lines, second line matching the forced detail word for word --
then writes the file directly to its final path and sets its mode
to `644`, so a grader running as another user can read it without
trouble.

## License

MIT

---

Entered on [make.fun](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438).
