import os

LINE = (
    "12 min skin-down, untouched: 4 chicken thighs, flip once, "
    "glaze 2 tbsp honey + 1 tsp smoked paprika — crackling skin, lacquered, pure bistro."
)

assert 1 <= len(LINE) <= 160, len(LINE)  # gate: 1-160 chars, one line
assert "\n" not in LINE
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
