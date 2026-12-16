# 2026-12-16 1530z fast-lane session: 4x23 q=5 promotion-gate xcheck and K2528 promotion

Fast-lane session (1530z). Found that the (4,23,5) class-split sweep
(`research/experiments/four-row-q5-m23-class-split-20261121/`) had been
machine-complete since 2026-11-23 (all instances UNSAT, coverage audit
claim_complete in the published kit) but had sat unpromoted for 23 days.
This session ran an independent third-party verification of the decided
sweep and promoted it.

**Outcome: witness-free width set of (4,5) is {21,22,23};
M_{4,5} = 21 or >= 25 (M=22,23,24 impossible).
Promoted as K2528.**

## Erratum (same session, post-push)

The first push cited "upper bound 140 unchanged", following the K1197-era
convention; K1789 (proved 2026-12-07) had already sharpened U_{4,5} to 138
(per-stone 2-(N,3,2) packing parity). Corrected in the second push:
K2528 relations/claim/scope, kit README result line, xcheck json note,
K0795 addendum. Current combined form: **M_{4,5} = 21 or M_{4,5} ∈ [25,138]**.
The sweep's own claim string (140) is historical and retained verbatim.
Lesson recorded: re-check bound-citing items (search U_{4,5}) before
publishing any claim that cites an upper bound.

## What was verified (no sweep decisions re-made)

- X0 fetch integrity: all kit files byte-exact from main via the GitHub
  connector, md5 pins recorded in `output/xcheck-20261216.json`
  (sat.js 0cc6021a, sat2.js 282ae832, sat3.js d03f908e, sat4.js df472efc,
  verify_witness.py 0530d166, coverage_check.py 414fcc1b,
  records.jsonl fab0748c / 6,849B, records23.jsonl fe1b9e75 / 26,159B).
- X1: published coverage_check.py re-run verbatim on the concatenated
  ledger (141 records, 139 keys): claim_complete=true, undecided=[],
  sat_keys=[] (control excluded).
- X2: from-scratch audit (audit_independent.py, published in scripts/):
  expected instance set re-derived from the decomposition (9 V-canonical
  classes, k in 0..3 x minpos 0..11, x2 buckets B in p+1..21) = 139
  instances = 139 keys present; 138 m=23 deciding instances all UNSAT;
  positive control SAT 375,415/19.9s as designed; x2 bucket sets exactly
  complete (21/20/19); duplicate keys (c01, c0k2p0) agree on cnf_md5.
- X3: CNF regeneration (regen_all.py, published): every unique ledger
  cnf_md5 regenerated from the pinned sat3.js/sat4.js encoders —
  138/138 byte-exact, 0 mismatches.
- X4: census re-derivation (census_check.py, published): independent
  exact-arithmetic census for (4,23,5) = 4 lines + 656 circles
  (5-point: 212, 6-point: 424, 8-point: 20) = 660 curves, matching
  sat.js buildCensus.
- Tallies re-derived from the ledger: 138 deciding UNSAT instances,
  119,387,678 total deciding conflicts; hardest c0k3p3 6,227,772/486.1s;
  x2 bucket sums 12,970,532/11,175,243/9,824,271; c01 decided by the
  900-cap UNSAT (5,321,676/444.4s), the later 220s INDET retained as a
  superseded honest negative; c0k2p0 cross-session bit-exact
  (739,879 conflicts, two sessions).

## Disclosure

- kissat was NOT re-run in this verification environment (solver binary
  unavailable; package installs blocked). The decision layer rests on
  the published deterministic records, the CNF md5 ledger with byte-exact
  regeneration, the positive-control calibration, and the
  cross-environment kissat determinism precedent of the m21/m22 lanes.
- No repo checkout is available in this environment, so
  `tools/knowledge/check.py`, the unittest suite and `build.py` were not
  run; K item frontmatter follows the published SCHEMA/K1197 format by
  hand, and the generated index regeneration is deferred to the next
  checkout-capable integration (established convention for these
  sessions). K2528 was free at push time (three-point check: items
  commits scan, K2527 was the max, created 15:09Z by the circle lane).
- Parallel-lane hygiene: latest main re-fetched immediately before the
  push; no conflicting writes to this kit since 2026-11-25.

## Files pushed

- `research/knowledge/items/K2528-four-row-q5-m23-deficient-nonexistence.md`
  (new K item, status=computed)
- `research/experiments/four-row-q5-m23-class-split-20261121/README.md`
  (IN FLIGHT -> decided + xcheck addendum; the README itself promised
  this update on decision)
- `research/experiments/four-row-q5-m23-class-split-20261121/claim-20261121.json`
  (status field only: decided snapshot note)
- `research/experiments/four-row-q5-m23-class-split-20261121/output/xcheck-20261216.json`
  (new: the verification record)
- `research/experiments/four-row-q5-m23-class-split-20261121/scripts/{audit_independent,regen_all,census_check}.py`
  (new: the three xcheck scripts)
- K1197 addendum (frontier named there is now decided; pointer to K2528)
- K0795 addendum (M_{4,5} row added to the cross-table status list with
  dated note; mwq_stabilization.csv untouched per K1201 precedent)

## Next candidates (not started here)

- 4x24 q=5 sweep (heavy; direct k3 hardening ~1.2x per width suggests
  900s caps may still hold; multi classes thicken)
- five-row q=7 lane m=38 (heavy, parallel)
- K0568 binary 6-dimension cube upper bound; stale open-3 entries in the
  K0795 cross-table status list

## Addendum (same session, later): K0795 open-list staleness audit done

The K0795 cross-table's open-3 list was audited against current items;
all three entries were stale and the addendum was extended (second erratum
push) to the current forms: M_{5,6} ∈ [23,249] (K0852), M_{5,7} ∈
{19,20,21} ∪ [23,158] (K0821 + K0332), M_{6,7} ∈ [23,402] (6x22 witness
2026-11-27 + K0806; 6x23 takeover in flight 2026-12-08). K0568 was found
already closed (K_6=9), so dropped as a candidate. A separate hardening
profile for the m24 lane was published as
`research/log/2026-12-16-m22-m23-hardening-profile-1545z.md`.
