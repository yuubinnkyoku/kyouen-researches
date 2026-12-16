---
id: K2528
title: "4x23 q=5 row-deficient maximal nonexistence (class-split cover complete: 78 direct UNSAT + 60 exhaustive disjoint second-stone x2 sub-bucket UNSAT deciding the three resistant class-0 k3 buckets) — witness-free width set of (4,5) is {21,22,23}: M_{4,5} = 21 or >= 25"
kind: proposition
status: computed
topics: [rectangles, maximal-safe]
aliases: []
relations:
- type: depends_on
  target: K1197
  note: "(4,22,5) deficient nonexistence; this item decides the frontier K1197 explicitly named, instantiating the same 9-class cover / krow x minpos decomposition / exhaustive disjoint x2 second-stone split protocol at width 23 (minpos bound widened to p in 0..11 via min(x1,22-x_k) <= 11; k=3 x2 buckets B in p+1..21)"
- type: depends_on
  target: K0833
  note: "the (4,5) witness band m=5..20 (all SAT, dual/triple-verified); last witness width 20, so the free set {21,22,23} yields M = 21 or >= 25 under the K0821 convention; the m=20 witness is the positive-control board here (CNF md5 362034b2, SAT 375,415 conflicts bit-exact). K1501's SA-based remark 'm>=20 open' is superseded on the m=20 point by K0833's machine-verified m=20 witness"
- type: depends_on
  target: K0318
  note: "the curve-packing upper bound for (4,5) (substitution); the sweep-era value 140 was sharpened to 138 by K1789 before this promotion, so the current combined form is M_{4,5} = 21 or M_{4,5} ∈ [25,138]"
- type: depends_on
  target: K1789
  note: "U_{4,5}=138 (per-stone 2-(N,3,2) packing parity, proved 2026-12-07); the sweep's own 2026-11-21/23 claim string cites the then-current 140 and is retained as historical"
- type: depends_on
  target: K0821
  note: "the witness-free width-set audit convention: M = last-witness+1; a reappearing witness must sit at m >= 24, forcing M >= 25, so M=22,23,24 impossible"
artifacts:
- path: research/experiments/four-row-q5-m23-class-split-20261121/README.md
  role: proof
  note: "claim, coverage-completeness argument (9 canonical classes mod row-mirror V; k in 0..3 x minpos in 0..11 sound H-split; x2 split exhaustive disjoint on the k3 p0/p1/p2 buckets), calibration chain, single-owner declaration, decided-status update 2026-12-16"
- path: research/experiments/four-row-q5-m23-class-split-20261121/output/records.jsonl
  role: data
  note: "30 records (2026-11-21 first session): positive control SAT + 29 UNSAT incl. the c01 900-cap decision (5,321,676 conflicts / 444.4s)"
- path: research/experiments/four-row-q5-m23-class-split-20261121/output/records23.jsonl
  role: data
  note: "111 records (2026-11-21/23 sessions): the remaining decisions incl. all 60 x2 sub-buckets; the c0k2p0 duplicate is bit-exact against the first session (739,879 conflicts); the c01 220s INDET is an honest negative superseded by the 900-cap UNSAT"
- path: research/experiments/four-row-q5-m23-class-split-20261121/output/xcheck-20261216.json
  role: data
  note: "third-party promotion-gate verification (2026-12-16, independent session): X0 byte-exact fetch pins, X1 published coverage_check.py rerun (claim_complete), X2 from-scratch audit of the expected instance set (139=139, 138 deciding UNSAT, x2 bucket sets exact), X3 byte-exact CNF regeneration of the full md5 ledger from the pinned encoders (138/138, 0 mismatch), X4 independent exact-arithmetic census re-derivation (4 lines + 656 circles = 660 curves, hist 5:212/6:424/8:20, matches sat.js), kissat-rerun impossibility disclosed"
- path: research/experiments/four-row-q5-m23-class-split-20261121/scripts/sat3.js
  role: solver
  note: "class-split / --krow / --minpos encoder for the 78 directly-decided instances (md5 d03f908e, byte-identical to the m21/m22 lane encoders)"
- path: research/experiments/four-row-q5-m23-class-split-20261121/scripts/sat4.js
  role: solver
  note: "k-aware x2 second-stone encoder for the 60 sub-bucket instances (md5 df472efc; k=3 keeps B <= m-2 = 21)"
- path: research/experiments/four-row-q5-m23-class-split-20261121/scripts/audit_independent.py
  role: proof
  note: "X2 from-scratch audit script (expected-set re-derivation, per-key decision logic, x2 completeness, duplicate-key and field sanity checks)"
- path: research/experiments/four-row-q5-m23-class-split-20261121/scripts/regen_all.py
  role: proof
  note: "X3 CNF regeneration script: rebuilds every ledger CNF from sat3.js/sat4.js and compares md5"
- path: research/experiments/four-row-q5-m23-class-split-20261121/scripts/census_check.py
  role: proof
  note: "X4 independent census re-derivation (pure Python exact arithmetic, no sat.js reuse)"
scope: "'finite machine verification (kissat 4.0.4: 78 direct instances + 60 x2 sub-bucket instances, all UNSAT; positive control SAT). 4x23 q=5 only.'"
evidence: "'complete-enumeration-by-class-split with exhaustive disjoint second-stone case splits on the resistant buckets (deterministic-machine verification: per-instance CNF md5 ledger, byte-exact CNF regeneration 138/138, cross-session bit-exact conflict reproduction, positive-control calibration, third-party xcheck X0-X4 2026-12-16). See README.md and xcheck-20261216.json.'"
---

# 4x23 q=5 row-deficient maximal nonexistence — class-split cover complete, witness-free width {21,22,23}

## Claim

1. On the 4x23 integer grid (q=5), for each of the 9 row-mirror-canonical deficiency
   classes D ⊆ {0,1,2,3} (canonical representatives of the 15 non-empty subsets under
   y -> 3-y), the class-split SAT instance — rows in D hold at most 3 stones (q−2),
   rows outside D held FULL (exactly 4, since a row is a line of length 23 ≥ q caps
   safety at 4), safety ≤ 4 stones per census curve, maximality (every empty cell
   covered by a ≥5-stone curve) — is **UNSAT**:
   - 7 multi-element canonical classes decide directly (c01/c02/c03/c12/c012/c013/
     c0123; c01 via its 900-cap run, 5,321,676 conflicts / 444.4s — a later 220s
     re-run reaching cap is retained as an honest negative, superseded, same CNF).
   - Singletons {0},{1} decompose by exact deficient-row count k ∈ 0..3 and minpos
     p ∈ 0..11 (sound H-split: min(x1, 22−x_k) ≤ 11; H preserves rows):
     k=0 (2 instances), k=1 (24), k=2 (24) decide directly, UNSAT;
     k=3 class {1} decides directly (12 UNSAT, hardest c1k3p0 4,609,707 / 382.3s);
     k=3 class {0} splits: p3..p11 decide directly (9 UNSAT, hardest c0k3p3
     6,227,772 conflicts / 486.1s, the sweep maximum) and the three resistant
     buckets p0/p1/p2 are decided by the **complete disjoint second-stone split**:
     row 0 = {a, b, c} with a pinned by minpos, split on b:
     c0k3p0: b ∈ 1..21 (21 buckets, 12,970,532 conflicts);
     c0k3p1: b ∈ 2..21 (20 buckets, 11,175,243);
     c0k3p2: b ∈ 3..21 (19 buckets, 9,824,271).
     All **UNSAT** (k=3 keeps b ≤ m−2 = 21; the split is exhaustive and disjoint).
   - Total: 78 direct + 60 x2 = **138 deciding instances, all UNSAT**, plus the
     positive control (4,20,5) c0k3p1 **SAT** (375,415 conflicts / 19.9s), the
     m=20 witness V-image, as calibration. Deciding conflicts sum to
     119,387,678; per-instance caps escalated 100..900s and every deciding
     instance finished under cap (max 486.1s).
2. Therefore the witness-free width set of (4,5) is **{21, 22, 23}** and, by the
   K0821 audit convention with last witness width 20 (band m=5..20, K0833):
   **M_{4,5} = 21 or M_{4,5} ≥ 25** (M = 22, 23, 24 impossible; a reappearing
   witness must sit at m ≥ 24). The upper bound is U_{4,5} = 138 (K0318's
   curve-packing bound as sharpened by K1789's per-stone packing parity; the
   sweep's own claim string cites the then-current 140, historical). Combined:
   **M_{4,5} = 21 or M_{4,5} ∈ [25, 138]**. K1501's SA-based interval
   [20,140] is sharpened to this form.

## Verification

- Calibration (pre-sweep, sweep environment): positive control ctrl_4x20_c0k3p1 —
  CNF md5 362034b210d89ed3a25d34072995f3a6 byte-exact, kissat SAT, 375,415
  conflicts bit-exact (the m21/m22/takeover cross-calibration value).
- Cross-session determinism: c0k2p0 UNSAT 739,879 conflicts reproduced bit-exact
  in two sessions (2026-11-21T11:23Z and 19:36Z, same CNF md5 302ebace).
- Third-party promotion-gate xcheck (2026-12-16, independent session, no reuse
  of sweep-session state; xcheck-20261216.json):
  - X0: all kit files byte-exact against main (md5 pins recorded).
  - X1: the published coverage_check.py re-run verbatim on the concatenated
    ledger: 141 records, 139 keys, undecided [], sat_keys [] (control excluded),
    claim_complete true.
  - X2: from-scratch audit re-deriving the expected instance set (9 V-canonical
    classes; k ∈ 0..3 × minpos 0..11; x2 buckets B ∈ p+1..21) — 139 expected =
    139 present, 138 m=23 deciding UNSAT, x2 bucket sets exactly complete
    (21/20/19), duplicate-key rows agree on cnf_md5, field sanity clean.
  - X3: every unique ledger CNF regenerated from the pinned sat3.js/sat4.js
    encoders — 138/138 byte-exact md5 matches, 0 mismatches.
  - X4: independent exact-arithmetic census re-derivation for (4,23,5):
    4 lines (one per row, 23 points) + 656 circles (5-point: 212, 6-point: 424,
    8-point: 20) = 660 curves, matching the sat.js buildCensus output.
  - Disclosure: kissat was NOT re-run in the verification environment (binary
    unavailable); the decision layer rests on the published deterministic
    records, the CNF md5 ledger with byte-exact regeneration, the
    positive-control calibration, and the cross-environment kissat
    determinism precedent of the m21/m22 lanes.

## Scope

Finite machine verification up to the correctness of the K0810 census, the
sat3/sat4 encodings and kissat 4.0.4; not a number-theoretic proof.
Persistence at m ≥ 24 remains open: the exact value of M_{4,5} needs witness-free
verification for all widths up to U=138 or a universal tail argument. The 11x11
empty board and the two-stone roots are unaffected (UNKNOWN as recorded).
Next frontier 4x24: the m22→m23 hardening of the direct k3 instances (~1.2x on
c0k3p3: 5.16M→6.23M conflicts) suggests m=24 direct k3 may still fit under a
900s cap, but the multi-class direct instances thicken (c01-class 444s at m23);
the x2 split remains the fallback. mwq_stabilization.csv is not updated
(K1201 precedent); the K0795 cross-table carries a dated addendum for M_{4,5}.
