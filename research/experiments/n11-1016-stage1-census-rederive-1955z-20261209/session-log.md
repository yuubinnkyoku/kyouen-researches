# Session log: n11 1016 stage-1 census independent re-derivation kit (1955z, 2026-12-09)

Second-host, non-mount session. Goal: re-derive the full stage-1 census
chain (1445Z baseline -> 1815Z mid-state -> 1850Z closeout post-state) at
row level from sha-pinned public inputs only, with a newly written parser,
and cross-check every published expectation.

## What was done

1. Collected 32 public inputs from the published kits (1445Z census kit,
   20261207 ledger kit, 5746 closeout kit, 1850Z closeout kit, 1810Z
   queue-drain kit + ADDENDUM, 1815Z delta kit), verified every sha256
   against the pins recorded in the kits' manifests / READMEs.
2. Wrote `scripts/stage1_rederive.py` (pure Python 3, stdlib only,
   deterministic, no network, no worklist, no mount state). 159 machine
   checks across blocks S0/S0b/B/T/D/E/C/X.
3. Two consecutive runs: BAD=0 both times; report.txt and
   stage1-summary.csv byte-identical between runs
   (verify/determinism-check.txt).
4. Cross-checks: stage-1 expectations row 12/12; delta-summary 13/13;
   baseline row equal; closeout-queue delta consistent; r2182 gate pin
   reproduced node-exactly, third pin form-level.

## Transcription incidents (disclosed; both caught and fixed by repo sha comparison)

- `r2182-remeasure-prediction.txt`: the local working copy had a spurious
  line break inside the "17:0xZ session" line. sha256 mismatch vs the
  published pin (expected) led to re-fetching the blob from the repo;
  after replacing the local copy, sha256
  1d2bc60f4e5b2d60cd8c649d7ee5a8e8621bc7d77d245eeeebf82e92014dd58e
  matched the published pin exactly. The corrupted copy was never used
  as parser input (S0 would have failed it).
- `partner-recheck.txt`: the local working copy had a wrapped line in the
  P4 class 11426 section. Same procedure: re-fetched, overwrote from the
  fetched text, sha256
  e57a9c6fb41801e0254fdb384910d98a53fd2e02dd5e6b93e8fc2fb7653cb509
  matched the published pin. Not used before the fix.

Both incidents are the known hand-transcription failure mode (see the
1810z kit fixup 6d46d2f4 lesson); the S0 pin gate is the control that
catches them, and it did.

## Findings F1-F3 (provenance-level)

Recorded in README.md. F1: snapshot multi-marker rows (32 gate / 19
third), canonical supersession, 0 true conflicts. F2: indet-third-precedent
I8 gate final=16 vs canonical final=5; difference = 11 csv-superseded
rows; conclusion unaffected. F3: rows 735/750/1079 canonical-INDEF gate
with ledger verdicts (s5-cache lineage); 0 decisive conflicts.

## Epistemic status

11x11 empty board: UNKNOWN. No verdict consumed. All rows
adoption-pending scratch. Nodes are df-pn bookkeeping. check.py /
build.py not run (no repo checkout; standing convention disclosure).
