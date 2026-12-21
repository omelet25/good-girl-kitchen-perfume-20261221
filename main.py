"""Write the inspired-by kitchen perfume recipe to /output/entry.txt."""

import os

LINES = [
    "Good Girl, Inspired: kitchen perfume (inspired-by only)",
    "Makes 30.00g, ~15% fragrance (EDP); obey lower supplier IFRA/SDS limits.",
    "Weigh (0.01g scale): bitter almond oil, 10% stock in alcohol, 0.45g (0.045g neat); coffee CO2 0.36g; tuberose absolute 0.90g; jasmine sambac absolute 0.75g; tonka bean absolute 0.45g; cacao absolute 0.72g; vanilla CO2 1.32g; perfumer's alcohol 25.05g.",
    "Almond/tonka stay tiny (0.15%/1.5%), under benzaldehyde/coumarin caps; do not add more.",
    "1. Gloves, ventilated, no flame. Stir vanilla, tonka, cacao (warm-water bath if thick); add tuberose, jasmine, coffee, almond last.",
    "2. Add alcohol, cap, shake clear. Label ingredients/date.",
    "3. Macerate 4 weeks cool/dark, shake weekly; chill 24h, coffee-filter if hazy, dark bottle.",
    "4. Patch test: 1 spray, forearm, wait 24-48h; wash off/stop if red/itchy/burning. Avoid broken skin/eyes; store cool/dark, from children/flame.",
    "Almond-coffee opening, tuberose-jasmine heart, cacao-tonka-vanilla base; don't sell as original.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
