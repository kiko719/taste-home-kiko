# Taste of Home: One Line, One Trick

[![make.fun](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/kiko719/taste-home-kiko/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/kiko719/taste-home-kiko/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

One home recipe line for make.fun's **Taste of Home: One Line, One Trick** bounty ($2 reward, fee $0).

## The line

> Sayur asem: stir the tamarind in last, off the boil, so its sweet-sour steam rises over corn, peanuts and young jackfruit -- Mum called it perfume; Dad silently fetched more rice.

**179 characters** — one line, within the 1–200 character gate.

The angle: sayur asem, Indonesia's tamarind vegetable soup. The single trick is timing — the tamarind goes in last, off the boil, so its sweet-sour brightness steams up fresh instead of cooking dull. Mum's "perfume" and Dad's silent second helping of rice say the rest.

## Build

`main.py` is Python stdlib only, deterministic, no network, no randomness. It validates the line (single line, ASCII, 1–200 characters), writes it exactly to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) with no trailing newline, then reads it back and checks it matches before exiting 0.

```sh
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
