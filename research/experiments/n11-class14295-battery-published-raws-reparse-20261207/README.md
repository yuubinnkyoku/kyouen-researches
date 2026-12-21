# n11 class-14295 battery: independent re-parse of the published raw transcripts (2026-12-07)

Point-in-time verification record, not a host kit (no host ordinal
consumed; same precedent as the union census and the snapshot3
census). Published by the same ~22:2xZ session that published the
216th-host battery kit (commits `c0a36a2e` kit 1/2 + `c05caeea`
MANIFEST-sha256).

**Standard 11x11 empty board: UNKNOWN. No verdict is consumed here;
all rows remain adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner; nodes are df-pn bookkeeping.**

## What this is

`verify_published_raws.py` re-derives the complete per-row record of
the 216th-host kit (class-14295 segment 1836-1890, 55 rows) from the
PUBLISHED kit files alone - `output/raw-gate-passes.txt`,
`output/raw-third.txt`, `output/results-gate-14295.csv` and the
per-row `input/rNNN.input.csv` - with no access to lane-local state
(no `.done` markers, no per-pass `.out` files, no lane workdir).

Checks per row (all 55 rows):

- gate: exactly 4 passes per cap, node-exact across the 4 passes
  (legal,is_or,budget,result,nodes identical);
- escalation rule: 15M 4/4 INDET implies a 30M 4-pass battery and
  the decisive cap is 30M (exactly 1 row: r1886);
- third: A/B pair node-identical on all fields except wallS; if a
  15M third A exists it must be INDET and the 30M pair is decisive
  (exactly 2 rows: r1840, r1886);
- gate verdict == third verdict (two-implementation agreement);
- input key (lo:hi) and legal agreement vs the gate passes;
- full agreement with every column of results-gate-14295.csv
  (key, legal, cap, verdict, nodes, third_verdict, third_nodes,
  third_cap).

## Result (reparse-output.txt)

- rows checked: 55, BAD=0.
- WIN rows re-derived: [1838, 1843, 1846, 1871, 1886] (matches the
  kit README).
- gate resolving node sum re-derived: 290,007,344 (matches).
- third resolving node sum re-derived: 336,300,699 (matches).

## Reproduce

```
python3 verify_published_raws.py <clean-checkout-of-the-216th-kit-dir>
```

The verified local copy was byte-identical to main (fetch-back
full-text comparison 69/69 files at publication time, including
MANIFEST-sha256).
