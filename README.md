# One Image Prompt That Always Works

![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)
![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/zichen1003/image-prompt-that-works/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/zichen1003/image-prompt-that-works/reward.svg)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

`main.py` writes a two-line text to `/output/entry.txt`:

```
[Subject], doing its thing where it belongs, off-center, eye-level 35mm, low side light, one shadow falling left
one shadow falling left
```

## Why it works for any subject

- **`[Subject]`** is the only slot to swap — a baker, a lighthouse, a teapot,
  a racehorse. Everything after it is subject-independent.
- **"doing its thing where it belongs"** makes the model place the subject
  in its own natural setting, doing its characteristic thing, instead of
  floating it on a blank backdrop — and it fits subjects that don't move.
- **"off-center, eye-level 35mm"** fixes a believable camera: human height,
  a lens with mild context, and composition with room around the subject.
- **"low side light"** gives one consistent, directional light source, so
  form and texture read without any generic quality words (no "stunning",
  "beautiful", "realistic", "8k").
- **The one forced detail** (line 2) is a single shadow falling left.
  Nearly every physical subject casts one, so the detail survives every
  subject swap — and a directional shadow is what grounds a generated
  scene in believable light instead of flat, pasted-on rendering.

## Limits

The gate allows 1–140 characters total. This entry is 136 characters
including the newline between the two lines (line 1: 112, line 2: 23),
exactly two lines, UTF-8.

## Run

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py   # override for local testing
```

## License

MIT — see `LICENSE`.
