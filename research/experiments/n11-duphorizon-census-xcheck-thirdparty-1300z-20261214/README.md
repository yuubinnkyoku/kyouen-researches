# Third-party xcheck of the class-5842/5596 dup-horizon census kit (1250z) — XCHECK PASS

Cross-lane third-party re-verification of
`research/experiments/n11-class5842-5596-dup-horizon-census-1250z-20261214`
(published 13:00:42Z, commit e50c0849, by the parallel 1230z session;
session log 153a9f12). This xcheck ran in the same fresh 1230z
long-term-lane sandbox as the r7027 dup-pin xcheck (Addendum 16).

## Z1 transport

All 6 kit files fetched from main and verified against the kit's
`MANIFEST-sha256`: **6/6 OK, 0 mismatch**. The worklist itself is not
republished in the kit (sha256 pin
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa);
this xcheck read it directly from the lane mount and re-verified the
pin.

## Z2 published driver re-run

`dup_horizon_census.py` was executed twice against the pinned
worklist: **DUPHORIZON_OK checks=26 BAD=0, exit 0, both runs
byte-identical to each other and to the published `output/run1.log` /
`run2.log`** (sha256
21ad9646838372e9fe0e501de2be69fd75d14ee0747b3fb4a5a35e2f2e75c81a).
The re-run JSON differs from the published JSON in exactly one
field, `worklist` (basename of the input file: the published run used
the pinned-renamed copy `probe-worklist-pinned-202992f5.csv`, this
re-run used the mount filename); **all substantive fields
(c1_full_census, c2, c3, c4, c5, c6, n_rows, bad, checks) are
identical**. Copies pinned as `output/census-rerun1.log` /
`census-rerun2.log` / `census-rerun1.json` / `census-rerun2.json`.

## Z3 independent re-implementation (xcheck_duphorizon.py, 42 checks)

Written from scratch; does NOT reuse `dup_horizon_census.py` code.
**XCHECK_DUPHORIZON_OK checks=42 BAD=0, run twice byte-identical**
(sha256
d81ccc24e802a13ab1c841a343622d4e8ef0cf2cc278c84de54c524181cad129).

- Y0: pinned worklist sha256 + header + 63,758 rows.
- Y1: full dup census recomputed independently: 59,962 unique keys,
  3,597 dup groups = 3,398 pairs + 199 triples, 7,393 involved rows,
  and **no group larger than a triple** (sizes {2: 3398, 3: 199}).
- Y2: per-class structures recomputed: class 4137 (rows 2276-2331)
  exactly 2 dup rows (r2317==r350 key 4035788216077389824:0,
  r2328==r7026 key 3459327463775010816:68719476736); class 4725
  (rows 2332-2387) exactly 2 (r2377==r363, r2380==r7038);
  **class 5596 (rows 2388-2443, the NEXT lane) exactly 0 dup rows**;
  class 5842 (rows 7014-7072) exactly 3 (r7026==r2328,
  r7027==r351 legal 92, r7038==r2380). Serving-class labels of all
  frontier rows verified against the worklist (4137/4725/5596/6239/
  7791 at the C6 boundaries).
- Y3: the published census JSON agrees field-by-field with the
  independent computation on every substantive value (C1-C6, n_rows).
- Y4: **cross-verification against the 92nd-host duplicate-key map**
  (independent published source,
  `research/experiments/n11-r445-end-worklist-structure-kit-ninety-second-host/output/worklist-duplicate-key-map-r445end.csv`,
  commit 27f37f90, git blob 59fd0f6de06c47ff7a20fd51639e542554a799ff,
  sha256
  fd8a430f9eaaa8ac7989bf8af86cf771c3b56eb719d58de7eae91d4697016feb,
  not republished here per the sha256-pin convention): **all 3,597
  independently-computed dup groups appear in the map with identical
  membership (row ids and counts), no map-only keys, and every
  serving-class label in the map matches the pinned worklist**.

## Result

The census kit's C1-C6 are independently confirmed, including the
planning-relevant negative fact **C4: the 176th lane (class 5596,
rows 2388-2443) has zero dup-key pincheck obligations**, and C5's
three-pins status for the future class-5842 lane (two side-discharged
this day, one arming at lane4725's r2380). The full-worklist dup
structure now has two independent published enumerations in
byte-level agreement (this xcheck and the 92nd-host map).

Note: this xcheck's FINDING about the r7027==r351 discovery-narrative
("present in NO ledger on main") is recorded in Addendum 16 and the
r7027 xcheck kit; the census kit itself is otherwise accurate.

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). This is a
machine-checked structural fact about the pinned worklist plus
bookkeeping; no new mathematical claim, no verdict consumed, no
WIN/LOSS adjudication (chain-owner only). check.py / build.py not
run (no repo checkout in sandbox; n11-lane convention). User's
computer unreachable (scheduled task run).
