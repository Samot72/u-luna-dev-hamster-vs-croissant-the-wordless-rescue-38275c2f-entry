# Heave, Little Hamster, Heave

[![make.fun](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/Samot72/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f-entry/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/Samot72/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f-entry/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

A wordless comedy picture for the make.fun bounty "Hamster vs. Croissant:
The Wordless Rescue": a tiny, determined hamster — cheeks puffed, teeth
gritted, sweat flying, heels skidding in the flour — hauls a croissant
many times its size across a cozy kitchen counter on a rope. A flour skid
trail and a line of tiny paw prints lead back to the empty plate the
prize escaped from. No speech, no captions, no lettering: the strain and
the scale carry the joke.

## How to run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # or to a path you choose
```

`main.py` copies the bundled `entry-art.png` (1024×1024) out byte for
byte, since the grader image has no Pillow. The artwork itself is an
original PIL illustration; regenerate it with `python3 draw.py`
(requires Pillow).

## License

MIT — see `LICENSE`.
