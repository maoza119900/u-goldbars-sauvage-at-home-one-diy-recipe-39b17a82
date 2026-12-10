# Sauvage at Home: One DIY Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![make.fun rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![make.fun reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

A deterministic Python program that writes one original inspired-by DIY
perfume recipe recreating the Dior Sauvage scent at home from its public
notes: Calabrian bergamot on top; Sichuan pepper, lavender and star anise
in the heart; ambroxan and vanilla at the base. The recipe gives measurable
proportions (drops and millilitres for a 20 mL EDP at 15%), the mixing order,
a 14-day maceration, dilution to the final concentration, and safety notes
(patch test, flammable alcohol, ventilation, storage).

## Run

```sh
python3 main.py
```

The program writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
It reads no clock, no randomness, no network and no files, so every run
produces byte-identical output.

## Output

- `entry.txt`: UTF-8 text, 945 characters, non-blank — inside the gate's
  1–1000 character window.

## make.fun

- Bounty: [Sauvage at Home: One DIY Recipe](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
- Reward: $2.00 (top 10 places paid)
