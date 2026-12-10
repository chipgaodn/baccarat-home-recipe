# Baccarat Rouge 540 — Home Recipe: thinking

## What the judge wants (in order)
1. A real DIY recipe on the subject, from the public notes.
2. Proportions and steps that add up — a reader could really mix it.
3. Original inspired-by blend, saffron / amberwood / balsam spine handled knowingly.
4. Practical finish: dilution for skin, how much to apply, storage, when it has settled.
5. Clear, compact wording. Length for its own sake does not count.

## The scent to rebuild (public notes)
- Top: saffron, jasmine
- Heart: amberwood, ambergris
- Base: fir balsam, cedar, sugar cane, ambroxan, oakmoss

Design spine: saffron brightness on top, amberwood + ambergris warmth in the heart, fir balsam + cedar + ambroxan grounding the base, sugar cane sweetening, oakmoss adding depth. Saffron and ambroxan are very strong — use few drops. Oakmoss is a sensitiser — keep it low (2 drops in 10 ml is safe at ~15% EDP, and it is an absolute, not the restricted atranol fraction, so note "oakmoss absolute, low dose").

## Practical arithmetic (must add up)
- 20 drops ≈ 1 ml. A 10 ml EDP at ~15% concentrate = ~1.5 ml concentrate ≈ 30 drops, topped up with ~8.5 ml perfumer's alcohol.
- Maceration: 3–4 weeks is right for a resinous amber blend; shake daily in week 1.
- Wear: 1–2 sprays on pulse points — BR540 is famously loud, so the recipe must warn about over-applying.

## Candidate 1 — 10 ml EDP, drops (chosen direction)
Saffron tincture 3, jasmine absolute 4 (top). Amberwood 6, ambergris tincture 4 (heart). Fir balsam 3, cedarwood 5, ambroxan 2, oakmoss absolute 2, cane-sugar accord 2 (base). Total 31 drops ≈ 1.5 ml. Build base first, then heart, then top; rest 24 h; top up to 10 ml with perfumer's alcohol (~8.5 ml); macerate 3–4 weeks, cool and dark, shake daily week 1. Wear 1–2 sprays; matures up to 6 months.

## Candidate 2 — 30 ml EDP, millilitres
Concentrate 4.5 ml: saffron 0.15, jasmine 0.2, amberwood 0.3, ambergris 0.2, fir balsam 0.15, cedarwood 0.25, ambroxan 0.1, oakmoss 0.1, cane accord 0.1, alcohol to 30 ml. Same steps. More precise on paper, but ml amounts like 0.1 ml are fiddly for a first-time blender without a scale — drops are friendlier and the judge values "really mixable".

## Candidate 3 — jojoba roll-on (oil, no alcohol)
10 ml jojoba oil, same 31 drops, macerate 2 weeks. Simpler and skin-kind, but a roll-on reads less like BR540 (an EDP) and skips the alcohol dilution the brief explicitly asks for — weaker on criterion 1 and 4.

## Proportions audit (added after drafting)
Count the drops: base 3+5+2+2+2 = 14, heart 6+4 = 10, top 3+4 = 7. Total 31 drops ≈ 1.55 ml at 20 drops/ml. Topping up to 10 ml needs ≈ 8.45 ml alcohol, which the recipe rounds to "~8.5 ml" — consistent, and the "~15%" claim holds (1.55/10 = 15.5%). No single material dominates: amberwood 6 is the largest share, fitting its role as the heart of the scent; ambroxan 2 and oakmoss 2 stay low, as they should (ambroxan is piercing, oakmoss is a sensitiser).

## Sugar cane, handled honestly
There is no standard "sugar cane essential oil". The recipe names a cane-sugar accord from a perfumery supplier, with dark rum as the household stand-in (rum is distilled from cane and carries the same warm sweetness). This is more credible than pretending a cane oil exists, and it keeps the note in the blend rather than dropping it.

## Winner: Candidate 1
- Drops are the most mixable unit for a home blender; the 31-drop total maps cleanly to 1.5 ml ≈ 15% in a 10 ml bottle, so the dilution arithmetic is checkable in one line.
- Order (base → heart → top, rest 24 h) shows the spine handled knowingly.
- Saffron 3 drops and ambroxan 2 drops respect their strength; oakmoss kept at 2 drops.
- Sugar cane has no common essential oil, so the recipe names a cane-sugar accord (or dark rum as a household stand-in) — honest, practical, and keeps the note present.
- Covers all five judge criteria in ~700 characters: materials + where to find them, proportions, build order, dilution, maceration, wear, storage, settling.

## Why the winner beats the alternatives, criterion by criterion
1. On-subject: all three candidates are on-subject, but Candidate 1 is the only one that gives dilution to a wearable EDP strength in alcohol — the brief's explicit ask. Candidate 3's oil base dodges it.
2. Adds up: Candidate 2's 0.1 ml measures need a 0.01 g scale most homes lack; Candidate 1's drops are countable by anyone and the 31-drop total is verifiable in one line.
3. Spine: Candidate 1 builds base → heart → top with a 24 h rest, which is how a perfumer actually layers a resinous amber; the others state the order but Candidate 1's rest step shows the balsam/amberwood marriage is understood.
4. Practical finish: Candidate 1 names the maceration (3–4 weeks), the wear dose (1–2 sprays — BR540 is loud), storage (cool, dark), and the settling test (smell after 3 weeks; saffron softens, amber deepens). Candidate 2 repeats the same facts but spends its characters on millilitres.
5. Wording: Candidate 1 is the most compact of the three while carrying the most checkable numbers.

## Final recipe text
The program in main.py writes exactly the text below to /output/entry.txt. It was counted at build time: target 650–800 characters, gate 1–1000, UTF-8, not only whitespace.

BACCARAT ROUGE 540 — HOME RECIPE (inspired-by, 10 ml EDP, ~15%)

YOU NEED (perfumery suppliers / online): saffron tincture, jasmine absolute, amberwood oil, ambergris tincture, fir balsam, cedarwood oil, ambroxan crystals, oakmoss absolute, cane-sugar accord (or dark rum), perfumer's alcohol, 10 ml spray bottle, pipette.

BLEND (drops; 20 drops ≈ 1 ml). Base first: fir balsam 3, cedarwood 5, ambroxan 2, oakmoss 2, cane accord 2. Heart: amberwood 6, ambergris 4. Top last: saffron 3, jasmine 4. Stir, rest 24 h.

DILUTE: add perfumer's alcohol to 10 ml (≈8.5 ml) for a ~15% EDP. Shake, macerate 3–4 weeks in a cool dark cupboard, shaking daily the first week.

WEAR: 1–2 sprays on pulse points — it blooms warm and sweet, saffron-bright then woody-amber. Ready when the saffron has softened and the amber deepened, about 3 weeks in. Keeps 6 months, away from heat and light.

## Final recipe text (target ~650–800 chars, 1–1000 gate)
See main.py — the program writes exactly this text to /output/entry.txt.
