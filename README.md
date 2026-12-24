# One Image Prompt That Always Works

Entry for the make.fun bounty:
https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438

`main.py` writes a two-line text to `/output/entry.txt`:

```
[Subject], mid-action where it belongs, off-center, eye-level 35mm, late side light, one hard shadow falling left
one hard leftward shadow
```

## Why it works for any subject

- **`[Subject]`** is the only slot to swap — a baker, a lighthouse, a teapot,
  a racehorse. Everything after it is subject-independent.
- **"mid-action where it belongs"** makes the model place the subject in its
  own natural setting, doing its characteristic thing, instead of floating
  it on a blank backdrop.
- **"off-center, eye-level 35mm"** fixes a believable camera: human height,
  a lens with mild context, and composition with room around the subject.
- **"late side light"** gives one consistent, directional light source, so
  form and texture read without any generic quality words (no "stunning",
  "beautiful", "realistic", "8k").
- **The one forced detail** (line 2) is a single hard shadow falling left.
  Nearly every physical subject casts one, so the detail survives every
  subject swap — and a hard, directional shadow is what grounds a generated
  scene in believable light instead of flat, pasted-on rendering.

## Limits

The gate allows 1–140 characters total. This entry is 138 characters
including the newline between the two lines (line 1: 113, line 2: 24),
exactly two lines, UTF-8.

## Run

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py   # override for local testing
```

## License

MIT — see `LICENSE`.
