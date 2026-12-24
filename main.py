#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip.

Drafts 14 original candidate lines, scores each in-program on the
judge's criteria (specific suitcase-only grievance, traveller feels
accused, deadpan tired voice, compact/clean, contrast turn), asserts
the format gates, and writes the winner to /output/entry.txt.

Benchmark applied on top of the brief (1-160 chars): winner <=75
chars, >=3 concrete specifics, contrast in the final clause.
"""
import os

# (line, concrete specifics, grievance, accused, deadpan, contrast)
# Each axis 0-10. Compactness is scored from length in score().
CANDIDATES = [
    ("You napped in 14A; I rode in the hold with wet socks and a broken wheel.",
     ["seat 14A", "the hold", "wet socks", "broken wheel"], 10, 10, 10, 10),
    ("You sat on me to close me, then left my damp swimsuit in for a week.",
     ["sat on to close", "damp swimsuit", "a week"], 9, 9, 9, 6),
    ("I carried six unread books home; you left me zipped by the door.",
     ["six unread books", "zipped", "by the door"], 9, 8, 9, 7),
    ("You packed for a wedding, a blizzard, and a gym you never visited.",
     ["wedding", "blizzard", "unused gym"], 7, 9, 8, 7),
    ("My zipper survived your shoes, wet towel, and souvenir snow globe.",
     ["zipper", "shoes", "wet towel", "snow globe"], 9, 7, 9, 5),
    ("A week by the door, and my dirty socks still count as unpacked.",
     ["a week", "by the door", "dirty socks"], 8, 8, 9, 6),
    ("You emptied me of liquids, then stuffed me with airport wine.",
     ["liquids removed", "airport wine"], 8, 8, 8, 8),
    ("Seven outfits for three days, and somehow I look like the tired one.",
     ["seven outfits", "three days"], 7, 9, 9, 8),
    ("You bought a bigger bag at the airport. I saw the receipt.",
     ["bigger bag", "airport", "receipt"], 8, 7, 10, 7),
    ("My handle still wears your ribbon, tag, and baggage sticker.",
     ["handle", "ribbon", "tag", "baggage sticker"], 8, 6, 9, 4),
    ("Unzip the laundry you swore you'd wash the minute we got home.",
     ["unzip", "laundry", "the minute we got home"], 8, 9, 8, 5),
    ("I lost a wheel so your fridge magnets could travel first class.",
     ["lost wheel", "fridge magnets", "first class"], 9, 8, 9, 9),
    ("Three chargers, four adapters, and still no room for my dignity.",
     ["three chargers", "four adapters"], 7, 8, 8, 6),
    ("You came home rested; I'm still holding sand, receipts, and secrets.",
     ["sand", "receipts", "secrets"], 8, 8, 9, 9),
]


def score(entry):
    line, specifics, grievance, accused, deadpan, contrast = entry
    compact = 10 if len(line) <= 65 else 9 if len(line) <= 75 else 5
    total = (grievance * 3 + accused * 2 + deadpan * 2 + contrast * 2
             + compact + min(len(specifics), 4) * 2)
    return {"line": line, "chars": len(line), "words": len(line.split()),
            "specifics": specifics, "grievance": grievance,
            "accused": accused, "deadpan": deadpan, "contrast": contrast,
            "compact": compact, "total": total}


def main():
    assert len(CANDIDATES) >= 10, "benchmark: >=10 candidates"
    lines = [c[0] for c in CANDIDATES]
    assert len(set(lines)) == len(lines), "candidates must be distinct"
    for line in lines:
        assert 1 <= len(line) <= 160, "brief cap: 1-160 chars"
        assert len(line) <= 75, "benchmark cap: <=75 chars"
        assert "\n" not in line, "one line only"

    ranked = sorted((score(c) for c in CANDIDATES),
                    key=lambda r: (-r["total"], r["chars"]))
    for r in ranked:
        print(f"{r['total']:>3}  {r['chars']:>2}ch {r['words']:>2}w "
              f"spec={len(r['specifics'])} griev={r['grievance']} "
              f"acc={r['accused']} dead={r['deadpan']} "
              f"contrast={r['contrast']} compact={r['compact']}  {r['line']}")

    top, second = ranked[0], ranked[1]
    winner = top["line"]
    assert top["total"] - second["total"] >= 2, "winner needs a margin"
    assert len(top["specifics"]) >= 3, "benchmark: >=3 specifics"
    # Contrast final clause: traveller's comfort before the semicolon,
    # suitcase's fate after it (you-vs-I, nap-vs-hold).
    assert winner.startswith("You ") and "; I " in winner
    assert winner.index("14A") < winner.index(";") < winner.index("hold")
    assert top["contrast"] == 10 and top["grievance"] == 10

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    # Read the delivered file back: it must be exactly the winner plus
    # one trailing newline, so a truncated or padded write cannot pass.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        delivered = fh.read()
    assert delivered == winner + "\n", "entry.txt must hold winner + newline"
    assert delivered.count("\n") == 1 and len(delivered) == top["chars"] + 1
    print("WINNER:", winner)
    print(f"chars={top['chars']} words={top['words']} "
          f"specifics={len(top['specifics'])} {top['specifics']} "
          f"score={top['total']} margin={top['total'] - second['total']}")


if __name__ == "__main__":
    main()
