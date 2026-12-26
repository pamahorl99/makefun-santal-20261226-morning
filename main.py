import os

ENTRY = """Santal 33-Inspired Perfume (100g)
Need 0.1g scale, beaker, dark spray bottle.
79.0g perfumer's alcohol (190-proof ethanol)
6.0g sandalwood oil
2.5g cedarwood oil
4.0g ambroxan 10% in ethanol
2.0g leather accord
1.0g papyrus (cypriol) oil
2.0g iris/orris accord
1.5g violet accord
0.5g cardamom oil
1.5g dipropylene glycol (DPG)
Total 100.0g; inspired by Santal 33, not a copy.
1. Tare beaker; weigh DPG/scent oils first, cardamom last; stir 1 min. Sandalwood leads, cardamom sparkles, iris/violet soften, leather/papyrus/cedar dry it down, ambrox warms it.
2. Add alcohol slowly, stir, funnel into bottle and date-label it.
3. Macerate/cure cool and dark 14 days minimum, ideally 4 weeks; shake gently daily in week 1. Sniff on paper weekly as edges round out. Never add water.
Start with 1-2 sprays; it blooms on skin after 20 min.
Patch test first: dab inside elbow, wait 24h; don't use if red, itchy or burning. Keep from eyes, flames and children; follow suppliers' skin-use limits.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
