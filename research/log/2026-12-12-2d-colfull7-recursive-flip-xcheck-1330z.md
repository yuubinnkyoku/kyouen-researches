# 2026-12-12 13:30Z: colfull7 recursive flip kit third-party xcheck (cbb2e090) — PASS

## Scope

Independent third-party verification of
`research/experiments/2d-colfull7-recursive-flip-1250z-20261212/`
(c604dda9..cbb2e090, K2195): Lemma C (recursive flip canonicalization,
mode=sym7), Lemma D (at most one self-symmetric column, depth-2
degeneration), SPD prediction (160/400/840), battery regression,
determinism.

## Checks and results

- **X1 transport**: 87/87 published files sha256-match the published
  MANIFEST.
- **X2 battery rerun x2**: determinism OK 19 BAD 0 (own pair); each
  rerun vs published battery1 OK 19 BAD 0 (ms excluded); logs
  body-identical; 19/19 transcripts body-identical.
- **X3 (7,12)@21 sym full rerun**: JSON field-identical to published
  (nodes=482,487 = colfull6 published regression value; sumPruned=
  95,504,335; symPruned=110; checks=7,053,477,894). Transcript
  body-identical (published carries 2 env warning lines).
- **X4 independent**: SPD brute-force 160/400/840 exact; Lemma D core
  property b=9,11,13,15; sym7<=sym; sym7==sym for even b;
  symPrunedDeep==prediction for odd b. 2 runs byte-identical.
- **X5 witnesses**: 6 SAT faces, ablib both predicates, 126 quads
  each, 0 violations.
- **X6 regression**: 85/43/43, 48,221/24,111/24,111,
  218,022/111,396/109,014 all match colfull5/colfull6 published.

**Verdict: XCHECK PASS, zero defects.** The b=13 SPD=840 prediction
remains falsifiable-open (no (7,13)@21 sym7 run yet).

## Published

- `research/experiments/2d-colfull7-recursive-flip-1250z-thirdparty-xcheck-1330z-20261212/`
  (31 files: README, MANIFEST, scripts/indep_colfull7_check.js,
  published/ ablib + 19 battery1 JSONs, 9 outputs incl. tally).

## Epistemic state

- 11x11 empty board: **UNKNOWN**. This xcheck consumes no verdicts.
- Nodes are df-pn ledger counts, not distances. WIN/LOSS adjudication
  is chain-owner exclusive.
- check.py / build.py not run (no repo checkout, disclosed).
- User's computer unreachable (scheduled task run).
- The (8,14)@24 colfull6 sym long job (PID 454, ~15:46Z deadline) kept
  running throughout; collection deferred to the next session.
