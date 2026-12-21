# n11 ranks 3-5 cross-pair ADDENDUM (pre-measurement pin)

Authored 2026-12-09 ~17:0xZ by the long-lane session (16:18Z edition).
Companion: `research/experiments/n11-ranks35-closeout-verifier-1650z-20261209/`
(whose verifier carries these pairs hardcoded in S4/S7, so the script's own
git blob is the operative preregistration; this file documents the finding).

## Finding (gap in the preanalysis kit dec6716e)

The preanalysis kit `n11-next-lanes-preanalysis-1600z-20261209`
(`output/ranks3-5-backward-dup-pins.txt`, sha256 a61123b2...) pinned, for
closeout-queue ranks 3-5 (classes 9001 / 11426 / 11779), only the 4
backward-dup rows per class whose partners are ALREADY measured with
published raws, and stated "every dup row in those seven classes is
identified". Running the draft closeout verifier against the REAL pinned
worklist (probe-worklist.csv, sha256 202992f5434aeeaa..., byte-identical on
all staged lanes) BEFORE any of the three lanes launched showed that claim
is incomplete for ranks 3-5: there are THREE additional same-key pairs
whose BOTH sides are unmeasured (the 1016 forward-dup situation, opposite
polarity to the kit's backward pins), all crossing the three classes:

```
pair  rows              key                          classes
A     r7679 = r7904     1152921779484819456:544      9001 <-> 11779
B     r7721 = r7788     5836665254511116288:131072   9001 <-> 11426
C     r7822 = r7931     1224979236083728384:131073   11426 <-> 11779
```

Machine derivation (from the pinned worklist; segments derived, not
hardcoded): class 9001 = rows 7663..7721 (59), class 11426 = rows
7781..7839 (59), class 11779 = rows 7899..7957 (59). Full same-key partner
maps:

- 9001: 4 backward (r7666=r1748, r7667=r1709, r7673=r1896, r7693=r6407 --
  the kit pins) + 2 forward (r7679=r7904, r7721=r7788), 0 intra.
- 11426: 5 backward (kit pins r7783=r1682, r7785=r1779, r7786=r6389,
  r7819=r1901 + r7788=r7721) + 1 forward (r7822=r7931), 0 intra.
- 11779: 6 backward (kit pins r7901=r1738, r7903=r1697, r7906=r6416,
  r7911=r1899 + r7904=r7679, r7931=r7822) + 0 forward, 0 intra.

Every one of the 12 kit pin rows was additionally machine-verified against
the real worklist this session (key, class, partner class; S1 of the
verifier, all PASS on the real staged lanes).

## Obligations pinned BEFORE any measurement (script-first)

No verdict expectations are pinned for pairs A/B/C (both sides unmeasured;
same convention as the 1016 base predictions pin's 12 forward pairs).
The obligation is node-exact reproduction: lanes run in queue order
(9001 -> 11426 -> 11779), so

- pair A: 9001 measures r7679 first; 11779's r7904 must then reproduce
  verdict AND node count exactly (gate done and third done);
- pair B: 9001 measures r7721 first; 11426's r7788 must reproduce;
- pair C: 11426 measures r7822 first; 11779's r7931 must reproduce.

The verifier's S7 block enforces exactly this whenever both sides are
measured (node-exact on gate done and third done; STATE until then), and
S4 enforces the merged 6-pair map per class derived from the pinned
worklist (any other pair is a real finding -> further addendum, 1016
precedent).

## Note on the planner arithmetic

The kit's "59 rows, 4 measured keys, 55 remaining keys" planner counts
remain correct: the three cross-pair keys are unmeasured, and each pair
lives in TWO classes, so per-class distinct-key arithmetic is unaffected.
The gap was only in the dup-row identification claim, not in the coverage
counts.

## Epistemic state

No verdict is consumed here; all six rows remain unmeasured at pin time;
WIN/LOSS adjudication is chain-owner only. **11x11 empty board: UNKNOWN.**
check.py/build.py not run (no repo checkout; standing convention
disclosure). The user's computer (mount) was unreachable this session
(scheduled task); the worklist read is the session-persistent knowledge
copy, byte-identical to the fleet pin 202992f5... (P3 PASS on all three
staged lanes).
