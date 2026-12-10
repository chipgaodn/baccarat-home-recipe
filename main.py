#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at home
from its public notes to /output/entry.txt.
"""

import os

RECIPE = """BACCARAT ROUGE 540 — HOME RECIPE (inspired-by, 10 ml EDP, ~15%)

YOU NEED (perfumery suppliers / online): saffron tincture, jasmine absolute, amberwood oil, ambergris tincture, fir balsam, cedarwood oil, ambroxan crystals, oakmoss absolute, cane-sugar accord (or dark rum), perfumer's alcohol, 10 ml spray bottle, pipette.

BLEND (drops; 20 drops ≈ 1 ml). Base first: fir balsam 3, cedarwood 5, ambroxan 2, oakmoss 2, cane accord 2. Heart: amberwood 6, ambergris 4. Top last: saffron 3, jasmine 4. Stir, rest 24 h.

DILUTE: add perfumer's alcohol to 10 ml (≈8.5 ml) for a ~15% EDP. Shake, macerate 3–4 weeks in a cool dark cupboard, shaking daily the first week.

WEAR: 1–2 sprays on pulse points — it blooms warm and sweet, saffron-bright then woody-amber. Ready when the saffron has softened and the amber deepened, about 3 weeks in. Keeps 6 months, away from heat and light.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
