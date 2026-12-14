from pathlib import Path

RECIPE = """Sicilian Dawn (10 ml, inspired by Coco Mademoiselle, not a copy)
You need: a 10 ml spray bottle, a small glass, perfumer's alcohol (or 190-proof vodka), a dropper.
Blend in the glass, in this order: 6 drops sweet orange, 5 drops bergamot, 4 drops rose absolute (or rose geranium), 3 drops jasmine, 2 drops lychee fragrance oil, 3 drops patchouli, 2 drops vetiver, 2 drops vanilla extract, 2 drops white musk fragrance oil.
Top up with 8 ml alcohol, swirl gently, funnel into the bottle. Rest 48 hours in a cool dark place, shake once, rest 5 more days; if citrus shouts, add 1 drop patchouli and rest 2 days. Spray on pulse points; citrus opens bright, rose-jasmine-lychee blooms, patchouli-vetiver-vanilla-musk stays soft. Patch-test first; keep off broken skin and away from flame."""

out = Path('/output')
out.mkdir(parents=True, exist_ok=True)
(out / 'entry.txt').write_text(RECIPE, encoding='utf-8')
