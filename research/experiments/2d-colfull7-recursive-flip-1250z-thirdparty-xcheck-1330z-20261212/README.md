# Third-party xcheck of `2d-colfull7-recursive-flip-1250z-20261212` (cbb2e090)

## What this is

Independent third-party verification of the published kit
`research/experiments/2d-colfull7-recursive-flip-1250z-20261212/`
(commits c604dda9..cbb2e090, K2195), which reports Lemma C (recursive
height-flip canonicalization, mode=sym7, sound) and Lemma D (at most one
self-symmetric column; the recursion degenerates at depth 2), with the
SPD prediction SPD = ((b-1)/2) x (C(b,3) - (b-1)/2)/2 (b=9: 160, b=11:
400, b=13: 840 falsifiable), battery regression against colfull5/colfull6
published values, and determinism (battery x2, DETERMINISM_OK=19 BAD=0).

This xcheck ran in a separate container, re-fetching all 87 published
files from main and pin-checking before any rerun.

## Checks

- **X1 transport integrity**: 87/87 published files sha256-match the
  published MANIFEST (README ae13a834, colfull7.js db80badd, battery.sh
  3b81b90e, determinism_check.js 997b5252, ablib 04d82a10,
  twod_capacity3 86fc5e20, 81 output files).
- **X2 battery rerun**: `battery.sh` executed twice in this container
  (~26 s wall each). `determinism_check.js(rerun1, rerun2)` =
  OK 19 BAD 0; rerun1 vs published battery1 = OK 19 BAD 0 (all JSON
  fields, ms excluded); rerun2 vs published battery1 = OK 19 BAD 0.
  Both battery logs are body-identical to the published logs; all 19
  transcripts are body-identical (ms stripped).
- **X3 (7,12)@21 regression rerun**: full independent rerun of
  `colfull7.js 7 12 sym`. JSON field-identical to the published
  `o_7x12_sym.json` (ms excluded): UNSAT nodes=482,487, sumPruned=
  95,504,335, symPruned=110, checks=7,053,477,894 — the colfull6
  published value, confirming mode=sym tree identity on the largest
  regression instance. Transcript body-identical (the published
  transcript carries 2 UNDICI-EHPA env warning lines from the
  publisher's container; this rerun's transcript lacks them).
- **X4 independent implementation** (`scripts/indep_colfull7_check.js`,
  written for this xcheck, sharing only ablib.js):
  - SPD formula recomputed from first principles by brute enumeration:
    b=9: 4 roots x 40 = 160; b=11: 5 x 80 = 400; b=13: 6 x 140 = 840.
    All exact.
  - Lemma D core: every self-symmetric triple {i, m, b-1-i} contains
    the pair sum b-1 (verified b=9,11,13,15); self-symmetric count =
    (b-1)/2. Hence two self-symmetric columns always collide on sum
    b-1 (at most one such column).
  - sym7 vs sym sanity from published outputs: same verdict, sym7 <=
    sym in nodes, sym7 == sym exactly for even b (43==43, 24111==24111),
    and observed symPrunedDeep == SPD prediction for odd b (160, 400).
  Two runs byte-identical, exit 0.
- **X5 witness re-verification**: the 6 SAT faces ((3,7)/(3,9)/(3,11)@9
  in sym and sym7) re-verified with ablib authoritative predicates:
  C(9,4)=126 quads each, 0 violations, column-full, in-board.
- **X6 regression values**: (3,6)@9 85/43/43, (5,10)@15 48,221/24,111/
  24,111, (5,11)@15 218,022/111,396/109,014 all match the colfull5/
  colfull6 published values (K2164/K2185).

## Verdict

**XCHECK PASS.** No defects found. Lemma C's regression claims, Lemma
D's SPD decomposition, the determinism claim, and all witnesses
reproduce exactly in an independent container. The falsifiable b=13
prediction (SPD=840) remains open for a future (7,13)@21 sym7 run.

## Epistemic state

- 11x11 empty-board weak solution: **UNKNOWN** (unchanged; this xcheck
  consumes no verdicts; nodes are df-pn ledger counts, not distances).
- Lemma C/D are universal paper proofs; machine checks here are
  corroborating evidence, per the kit's own epistemic framing.
- check.py / build.py not run (no repo checkout; per-repo convention).
- User's computer unreachable (scheduled task run).
- Go toolchain was not needed for this kit (Node.js only).

## Reproduce

```
node scripts/indep_colfull7_check.js    # X4/X5/X6 (self-contained)
# original kit fetched alongside:
sh battery.sh <outdir>                  # x2, then determinism_check.js
node colfull7.js 7 12 900 out.json sym  # X3 regression
```

`published/battery1/` contains the 19 pin-verified battery1 JSONs from
the original kit (sha256-pinned there) so the check script is
self-contained. See `output/xcheck-tally.txt` for the one-line summary.
