import os

TEXT = """Good Girl-inspired kitchen perfume (not the real product), 50 g batch.
Use cosmetic-grade, skin-safe extracts/absolutes only; follow each supplier's max rate.
Shape: almond+coffee top, tuberose+jasmine sambac heart, tonka+cacao+vanilla base.
Weigh: tuberose 1.2 g, jasmine sambac 1.0 g, coffee 0.8 g, cacao 0.9 g, almond 0.6 g, tonka bean 1.1 g, vanilla 1.4 g, perfumer's alcohol 42.0 g.
1) In a clean glass jar, stir cacao, tonka, vanilla and almond until smooth.
2) Add coffee, then tuberose and jasmine sambac; swirl gently, never shake hard.
3) Pour in alcohol slowly, cap, label with the date. This is maceration: rest 3-4 weeks in a cool dark cupboard, swirling once daily in week 1.
4) Chill 2 hours, filter through a coffee filter into a dark spray bottle; rest 48 hours more.
Safety: patch-test one drop inside the elbow, wait 24-48 hours; stop if redness/itching. Never on broken skin, eyes or children. Flammable: keep from flame."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
