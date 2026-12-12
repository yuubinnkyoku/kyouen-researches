# Third-party cross-check of `2d-a8-row-1415z-20261212` (K2201, cap(8,8)=15)

Partial independent re-verification of
`research/experiments/2d-a8-row-1415z-20261212/` (published 2026-12-12
15:02-15:07Z by the 1415z fast-lane session; knowledge item K2201:
**cap(8,8) = 15**, diagonal column a=1..8 = 1,3,5,7,9,11,14,15, and
cap(8,9) ∈ [17,19] via (8,9)@17 SAT).  Performed by the long-term lane
session of 2026-12-12 (~15:30Z), which took no part in producing it.

Environment: Python 3.12.14 + Node (V8), 1-core cgroup, 1 GB cap, Linux
container.  **Scope note**: the two heavy engine runs — the (8,8)@16 UNSAT
complete run (25,943,951 nodes, ~43 min CPU) and the (8,9)@17 SAT run
(3,036,866 nodes) — were **not** re-executed here, to avoid starving a
concurrent long job ((8,14)@24 colfull6, 3rd attempt, deadline ~17:56Z) that
shares the same single cgroup core.  The UNSAT claim therefore remains the
published single-run disclosure (as the kit itself states); everything
checkable without those runs was checked and matched.

## Checks (XCHECK1530Z, all BAD=0)

### X1 — transport pins: 11/11

Every file this kit's checks depend on was fetched from `main` and matches
the published `MANIFEST-sha256` exactly: `README.md` (`3d02962b…`),
`scripts/colprof5.js` (`894cb0ff…`), `scripts/verify_witness.py`
(`9c1346e3…`), `scripts/ablib.js` (`04d82a10…`), `scripts/twod_capacity3.js`
(`86fc5e20…`), and the six `output/` files (`cal_77_14.json` `d570d4b7…`,
`cal_77_15.json` `b987b4b4…`, `cp5_8x8_16.json` `37b65ae4…`,
`cp5_8x8_16.log` `b36c4e9c…`, `cp5_8x9_17.json` `b879ea53…`,
`cp5_8x9_17.log` `59f8aed1…`).  The `pub_*` files in this kit are those
byte-exact copies.

### X2 — calibration reruns: exact match, twice

`node colprof5.js 7 7 14/15 …` on this container, run twice:

- (7,7)@14: **SAT, nodes 28,074 / sumPruned 975,142 / checks 95,062,414**,
  witness identical to the published one — all fields equal (only wall `ms`
  differs, 813/808 vs 509).
- (7,7)@15: **UNSAT, nodes 686,004 / sumPruned 21,663,467 /
  checks 3,115,332,176** — all fields equal (ms 38,484/40,804 vs 18,235).

This reproduces the published calibration table, confirms engine
determinism across containers, and re-derives **cap(7,7) = 14** (SAT@14 +
UNSAT@15) independently of the publishing session's runs.

### X3 — witnesses: 4/4 with a third determinant, 4/4 with the kit's own

`xcheck_a8.py` verifies every published witness with a **Bareiss
fraction-free elimination** — a third predicate family, independent of the
engine's Ptolemy equalities and of the kit's cofactor-expansion
`verify_witness.py` (which is also rerun here and confirms):

- (7,7)@14 calibration witness (14 pts): WITNESS-OK
- ext88 (8,8), 15 pts [0,1,5,9,10,21,22,23,27,29,32,43,44,48,60]: WITNESS-OK
- k2_8x8_15 (8,8), 15 pts [0,1,9,13,17,23,29,38,39,40,42,52,55,56,59]: WITNESS-OK
- (8,9)@17, 17 pts [0,2,3,15,17,20,26,33,37,43,45,46,58,61,62,64,68]: WITNESS-OK

All point sets are in-board, duplicate-free, of the claimed size, and free
of forbidden quads (0 of C(T,4) concyclic/collinear).  With the two (8,8)
witnesses this independently re-confirms **cap(8,8) ≥ 15**; with the
(8,9)@17 witness, **cap(8,9) ≥ 17**.

### X4 — Lemma-S profile enumeration for (8,8)@16: 8/8

Independent enumeration of column profiles (16 points, 8 columns, k_i ≤ 3,
Σ C(k_i,2) ≤ 13) finds **exactly the 8 profiles** the kit README lists:
(3,3,3,3,1,1,1,1), (3,3,3,3,2,1,1,0), (3,3,3,2,2,1,1,1), (3,3,3,2,2,2,1,0),
(3,3,2,2,2,2,1,1), (3,3,2,2,2,2,2,0), (3,2,2,2,2,2,2,1), (2,2,2,2,2,2,2,2).

### X6 — README vs output JSONs: 4/4 rows + diagonal column

The run-record table (T=14/15/16/17: status, nodes, sumPruned, checks)
matches the JSON files field-for-field, and the diagonal column
1,3,5,7,9,11,14,15 is stated consistently with cap(7,7)=14 (X2) and
cap(8,8)=15 (X3 witnesses; the a+7 chain bound saturates at a=8).

## Verdict

**XCHECK_A8_OK=11 BAD=0** (script tally) plus X1 11/11 and X2 2/2: every
claim of the kit that does not require re-running the two heavy searches
reproduces exactly.  Not re-verified here: the (8,8)@16 UNSAT single run
and the (8,9)@17 SAT single run (both deferred; the SAT side is however
witness-verified above, which is the part that carries the cap(8,9) ≥ 17
claim).  cap(8,8) = 15 therefore stands on: two third-party-verified
witnesses (≥15) + the published single-run UNSAT@16 (<16) — the UNSAT run's
independent rerun remains the top open verification axis.

## Files

* `xcheck_a8.py` — the checker (Bareiss predicate, profile enumeration,
  README/JSON consistency); run from this directory.
* `xcheck_a8_run.txt` — its transcript (XCHECK_A8_OK=11 BAD=0).
* `cal_rerun_compare.txt`, `xcal_77_14.json`, `xcal_77_15.json` — X2
  calibration reruns (second determinism pass included).
* `pub_*`, `colprof5.js`, `verify_witness.py`, `ablib.js`,
  `twod_capacity3.js`, `published_README.md` — byte-exact copies of the
  published kit files (see X1).
* `MANIFEST` — sha256 + size of every file above.

## Reproduce

```sh
sha256sum pub_* colprof5.js verify_witness.py ablib.js twod_capacity3.js   # vs published MANIFEST-sha256
node colprof5.js 7 7 14 600 x.json   # SAT 28,074n
node colprof5.js 7 7 15 600 x.json   # UNSAT 686,004n
python3 xcheck_a8.py                # XCHECK_A8_OK=11 BAD=0
```

## X5 addendum (1650z long-term lane, 2026-12-12 16:56Z): (8,8)@16 UNSAT independent rerun — COMPLETE

The scope note above (written at 1530Z) deferred the two heavy reruns. The
(8,9)@17 SAT side was already reproduced by the 1528z kit (X6, node-exact).
The remaining axis — the (8,8)@16 UNSAT complete run, explicitly deferred by
both third-party kits — was re-executed by the same long-term lane
(1400z session continuation) on 2026-12-12 16:13:19Z–16:56Z:

- Engine: `colprof5.js` byte-exact vs this kit's MANIFEST pin
  (`894cb0ff…`); calibrations re-confirmed before the run
  ((7,7)@14 SAT 28,074n / (7,7)@15 UNSAT 686,004n, published values).
- Rerun: **UNSAT, nodes 25,943,951 / sumPruned 1,272,889,750 /
  checks 301,823,626,631 / nCol 1524 / nCirc 13040 / maskWords 2**,
  2,606,201 ms wall (published run 2,584,461 ms — wall time is the only
  difference), budget 14,400 s, no timeout.
- **Every field matches the published single run** — see
  `x5_rerun_compare.txt`; raw rerun output in `x5_rerun_8x8_16.json`.

With this addendum the UNSAT side of cap(8,8) = 15 is no longer a
single-run disclosure: the search is determinism-double-confirmed across
containers and sessions (1415z publishing run + this 1650z rerun, plus the
1530z calibration double-run).  cap(8,8) = 15 now stands on: two witness
constructions (≥ 15, four predicate families) + published UNSAT@16 (< 16)
+ an independent node-exact rerun of that UNSAT run.  All axes deferred by
the 1528z and 1530z third-party kits are now closed
(XCHECK_A8_OK=11 BAD=0 + X5).
