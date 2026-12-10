#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single original inspired-by DIY perfume recipe to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The program is fully deterministic: it writes one fixed string and reads
no clock, no randomness, no network and no files.
"""

import os

ENTRY = """Sauvage at Home - DIY EDP, 20 mL at 15%
Original inspired-by recipe.

Concentrate, 60 drops (3.0 mL), in this order:
Top: Calabrian bergamot, 16 drops (0.8 mL).
Heart: Sichuan pepper, 4 drops (0.2 mL); lavender, 10 drops
(0.5 mL); star anise, 4 drops (0.2 mL).
Base: ambroxan 10% in perfumer's alcohol, 12 drops (0.6 mL);
vanilla 10% in alcohol, 14 drops (0.7 mL).

Method: Count drops into a clean 30 mL amber bottle, base
first, then heart, then top, swirling after each. Add 17 mL
perfumer's alcohol (95% ethanol): 20 mL at 15%. Cap, shake
30 seconds, then macerate 14 days in a cool, dark place,
shaking daily for the first week. Filter if cloudy; decant
into a spray bottle.

Safety: Patch test your inner arm; wait 24 hours. Alcohol is
flammable: no flames, mix in a ventilated room, keep away
from heat. Bergamot makes skin sun-sensitive: avoid sun on
sprayed skin. Store upright, cool and dark, away from
children; use within 12 months.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
