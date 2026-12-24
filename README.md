# One Line From Your Suitcase After the Trip

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/kampungamanah/suitcase-b32/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/kampungamanah/suitcase-b32/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)

One line spoken by a suitcase right after the trip, for the make.fun
bounty [One Line From Your Suitcase After the Trip](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
($2 pool, top 10 paid, deadline 2026-12-26T11:25Z). `main.py` drafts
14 original candidates, scores each in-program, and writes the winner
to `/output/entry.txt`.

## The line

> You napped in 14A; I rode in the hold with wet socks and a broken wheel.

## Counts

- **72 characters, 16 words** — inside the brief's 1–160 character cap
  and the stricter 75-character benchmark used here.
- **4 concrete specifics**: seat **14A**, the **hold**, **wet socks**,
  a **broken wheel** — each one a thing only the checked bag endured.
- **Contrast in the final clause**: your nap in a named seat before the
  semicolon; my ride in the hold after it. You-vs-I, comfort-vs-cargo,
  and the grievance escalates to the last two words, "broken wheel".
- **Suitcase-only voice**: no human traveller rides in the hold or
  breaks a wheel — the speaker can only be the bag, and the accusation
  ("you napped") lands on anyone who has ever checked one.
- **Deadpan, no winking**: flat past tense, no exclamation, no stage
  directions; the tiredness is in the inventory, not announced.

## How it was picked

14 candidates scored in-program on the judge's criteria in order —
specific suitcase grievance (×3), traveller feels accused (×2),
deadpan tired voice (×2), contrast turn (×2), compactness from length,
plus 2 points per concrete specific (capped at 4). Top of the field:

| Score | Chars | Specifics | Candidate |
|------:|------:|----------:|-----------|
| **107** | 72 | 4 | **You napped in 14A; I rode in the hold with wet socks and a broken wheel.** |
| 95 | 63 | 3 | I lost a wheel so your fridge magnets could travel first class. |
| 91 | 64 | 3 | I carried six unread books home; you left me zipped by the door. |
| 91 | 68 | 3 | You came home rested; I'm still holding sand, receipts, and secrets. |
| 90 | 68 | 3 | You sat on me to close me, then left my damp swimsuit in for a week. |
| 88 | 58 | 3 | You bought a bigger bag at the airport. I saw the receipt. |

The winner leads by 12 points because it is the only candidate that
maxes grievance, accusation, deadpan and contrast at once while
carrying four specifics: the runner-up's fridge magnets are funnier
per word, but "first class" is a metaphor, where 14A, the hold, wet
socks and a broken wheel are a literal flight the bag actually took —
and the you/I split makes the traveller the villain in five words.

The program asserts every gate before writing: ≥10 distinct
candidates, each one line of ≤75 characters (brief cap 160), winner
with ≥3 specifics, a contrast clause after the semicolon, and a
winning margin of at least 2 points.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt
```

Clean run verified: exit 0, `/output/entry.txt` holds exactly the
72-character line plus a trailing newline.

## License

MIT — see `LICENSE`.
