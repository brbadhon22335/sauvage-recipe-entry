import os

ENTRY = """Sauvage-inspired (original, not Dior's formula), 20 ml at 18% perfume oil.
Oil concentrate 3.6 ml: ambroxan 10% solution 1.20 ml; bergamot FCF 0.80; lavender 0.50; Sichuan pepper oil 0.25; star anise 0.10; vanilla absolute 10% 0.35; hedione 0.25; Iso E Super 0.15. Total 3.60 ml.
In glass, mix base first (ambroxan, vanilla, hedione, Iso E Super), then lavender, anise and pepper, bergamot last; swirl 2 minutes. Rest sealed and dark 48 hours. Add 16.4 ml perfumer's alcohol (96% ethanol) slowly; shake gently. Macerate sealed 14 days cool and dark, shaking daily the first week. Chill 24 hours, paper-filter if cloudy, fill a dark spray bottle, rest 3 more days.
Safety: patch-test the diluted spray and wait 24 hours; keep every oil within supplier/IFRA limits. Alcohol is flammable: no flame, ventilate, wear gloves and eye protection. Never ingest or spray eyes or broken skin. Label and date it; store cool, dark, away from children. Tune the next batch by only 0.05 ml at a time."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
