# n11 10056 battery (0530z, 2026-12-19): class-10056 battery — WIN child
350840 two-impl confirmed, 10056 excluded projection, stop-at-first-WIN halt
7/57 (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch
  measurements. WIN/LOSS adjudication is chain-owner only. "10056
  excluded_now" is a projection conditional on measurement adoption, not a
  class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Session context

- Target: class 10056 (viable_rank 23 under ifadopted_r6/r6w, unknown_now
  57, groups_served 4, lo=1152921504609011712, hi=0) — the next UNCLAIMED
  r6 fail-closed queue item after 1924 (0500z, in flight) and 34217 (0515z,
  in flight), following the WIN-excluded
  5343/13342/15601/5473/16957/11566/11602/23426/29046/13080 and 8816
  (r6w-excluded).
- Claim-before-battery: `research/claims/2026-12-19-0530z-10056-battery-claim.md`
  (commit 49e51291; claim-time HEAD a572b4dc2d, no 10056 activity on main).
- Keys: the 57 class-10056 rows of the u57 worklist
  (`n11-next-bracket-r6-u57-worklist-0530z-20261219`, published immediately
  before the claim in this session). All 57 serves_count 1 (class-exclusive),
  priorities 16..2564, mean legal 98.2 (min 76, max 104). Machine-checked at
  staging: 0 key-level overlap against the u56 worklist and against every
  other u57 row.
- Engines: jsreplay.js sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
  (primary, node-exact replica of the cpp exact-replay path; no C/C++
  compiler in this sandbox) and third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (third), both staged from the published 0315z 13080 kit (3c7631a4) and
  sha-verified byte-exact before any measurement.
- Driver: the 0315z 13080 driver (resume-safety hardened per-pass skip grep
  anchored on data rows) with the class id and header replaced
  (K10056 markers, NKEYS=57, keys-10056.txt). Run with STOP_AT_WIN=1 only.

## Result: WIN child at the 7th key (05:34-06:08Z)

- **k18cal START bracket**: both pins byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes node-exact; third
  `third,k18cal,5,88,88,2,3206199,1825665` with ttOverwrites=66792).
- **6 keys LOSS(2) two-impl** (gate 4/4 fresh-cold node-exact @15M, third
  A/B pair-identical clean): 350839 (legal 100, gate @5,603,320, third
  @6,560,332) - 350833 (97, @5,348,989, @6,345,716) - 350835 (102,
  @9,733,737, @11,577,420) - 350842 (103, @6,897,082, @8,209,639) - 350834
  (104, @8,112,172, @9,676,770) - 350841 (92, @7,841,949, @9,229,588).
  Legal probes 7/7 matched the worklist values (0 mismatches).
- **WIN child (7th key, priority 303)**: **350840
  (`1152921504609011712:4`, legal 90) WIN(1) two-impl confirmed** —
  gate 4/4 fresh-cold node-exact all result 1 @13,730,913 nodes @15M cap;
  third A/B @15M INDET pair-identical (runlimit:cap, 15,000,001 nodes /
  7,605,496 expansions both, ttOverwrites=10,805,686) -> mechanical A30/B30
  escalation @30M (0015z protocol note): **both result 1, pair-identical,
  @16,376,261 nodes / 8,310,750 expansions, clean, ttOverwrites=12,181,957
  both**. This is the first key in the lane where the primary gate resolves
  WIN at 15M while the third needs the 30M escalation to confirm (the
  reverse of the 0315z 449938 INDET case: there the gate was INDET; here
  the gate is decisive and the third's 15M run is the cap-limited one).
  -> **stop-at-first-WIN halt 7/57** (STOP_AT_WIN=1 only, as claimed).
  The remaining 50 keys are 10056-exclusive (serves_count 1): no stranded
  frontier value.
- **k18cal END bracket**: run manually after the halt (known stop-exit
  gap, 2315z/2330z lesson), both pins byte-exact again.

## Projection (adoption-pending)

- class 10056: **excluded_now under measurement adoption** (WIN cost child
  1, two-impl).
- **11th consecutive queue-head battery WIN child** (5343 first-key,
  13342 3-key, 15601 2-key, 5473, 16957, 11566 first-key, 11602 13-key,
  23426 2-key, 29046 4-key, 13080 25-key, 10056 7-key).
- r6 fail-closed queue after this session (all projections): WIN-excluded
  5343/13342/15601/5473/16957/11566/11602/23426/29046/13080/**10056** +
  8816 (r6w). In-flight: 3392, 6547, 9211, 25487+26776, 17061, 7948,
  10814, 12914, 1924 (0500z), 34217 (0515z). **Next unclaimed: viable_rank
  24 = 11598@57** (u57 band; 11598 also holds one of the 10 new
  cross-band dual-service keys with 11602, priority 16 in the u57
  worklist).
- Structural observation (no guarantee, cohort-scoped): the WIN child
  350840 has lo = 1152921504609011712 = the class lo itself, while the 6
  measured LOSS keys all sit in the lo=11529215046068469xx cohort with
  shared hi=36318243454976. As at 13080, this is a class-specific
  observation; no lane-wide "WIN children share the class lo" lift is
  claimed.

## Files

- `scripts/measure_10056.sh` — the battery driver (13080 template, class
  id replaced; resume-safe, per-key done markers, append-only raw).
- `scripts/build_verdict_10056.py` — verdict CSV builder (13080 template).
- `scripts/jsreplay.js`, `scripts/third_impl.js` — pinned engines
  (sha-verified at driver start, fail-closed).
- `input/keys-10056.txt` — the 57 keys in worklist priority order.
- `input/gate-*.csv` — per-key gate inputs (7 measured keys).
- `input/k18.csv` — k18cal calibration input.
- `output/costchild-verdict-10056.csv` — 7 rows (6 LOSS + 1 WIN), gate ==
  third verdicts, pairs identical, 0 mismatches; builder run twice
  byte-identical.
- `output/raw/` — append-only transcripts: raw-gate-passes.txt (112
  lines), raw-third.txt (16 lines), raw-k18cal-gate.txt,
  raw-k18cal-third.txt (START + END brackets), per-key done/legal markers,
  stop-first-win.txt.

## Reproduce

```sh
bash scripts/measure_10056.sh [budget_seconds]   # resume-safe slices
python3 scripts/build_verdict_10056.py
```

The engine sha pins are enforced inside the driver (fail-closed exit on
drift). The k18cal pins: gate `88,0,15000000,2,2794769`, third
`third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792.
