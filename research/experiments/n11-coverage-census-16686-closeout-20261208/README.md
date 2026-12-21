# n11 coverage census refresh: class-16686 closeout (2026-12-08 ~00:37-00:52Z gather, long-term-lane session)

Fresh union re-run of the published dup-key ledger v2 + class-closeout
planner scripts (byte-identical copies, sha-pinned below) over a NEW
raw done-marker snapshot, taken right after the class-16686 segment
(rows 1946-2000) completed on the 208th lane (`LANE16686_DONE`
00:20:30Z) and was published as the 217th-host battery kit. No new
methodology: this kit is a timestamped measurement point that
machine-verifies the queue-top closeout and refreshes the closeout
queue used for lane coordination. Verdicts are NOT consumed; every row
stays adoption-pending scratch; WIN/LOSS adjudication remains with the
chain owner. The standard 11x11 empty board and all closure classes
remain UNKNOWN.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 2,195 raw done markers (rNNN.done + rNNN.third.done) from
  29 lane/battery output dirs, gathered 2026-12-08 00:37-00:52Z
  (per-dir batched; see Incidents).
- raw gate rows 1,100 / raw third rows 964 / ledger coverage rows 1,259
  (ledger coverage-only, verdict not consumed); measured rows
  (union) 1,802; measured keys 1,628 of 59,962.
- same-row gate true conflicts: 0. dup groups: 3,597 (all cross-class,
  unchanged structural fact).
- **closed dup-key groups: 11 (was 10), all PASS node-exact, FAIL 0.**
  New closure: `1153203529339371520:288` rows [845, 1998] PASS
  node-exact (gate+third): gate result=1 @2,933,699 nodes @15M, third
  result=1 @3,309,259 @15M — exactly reproducing the 153rd-host
  class-16901 lane's original r845 measurement and the 217th kit's
  r1998 (the "upcoming free cross-check" from the ledger v2 kit).
- **class 16686: 55/55 rows measured, remaining_keys 0, row-secured
  AND key-secured — the first closeout-queue #1 completion since the
  queue was created.** Row-secured classes: 27 (was 26), key-secured
  27; free cross-class completions still 0 (key-secured-gain.txt).
- fresh closeout queue (closeout-queue.csv, active window rows 1..2165):
  1. 14338: 4 remaining (r1942-1945; 205th lane active at snapshot)
  2. 30565: 13 remaining (r1062-r1074; 160th lane relaunched this session)
  3. 6040: 16 remaining (173rd lane active)
  4. 11641: 19 remaining (174th lane active)
  5. 25835: 30 remaining (r992-r1021; 156th lane relaunched this session)
  6. 23960: 34 / 7. 22637: 36 / 8. 11490: 41 / 9. 34912: 48 /
  10. 5160: 50 — all stalled since ~21:30-22:40Z Dec 7 at snapshot
  time (drivers dead, resume-safe relaunch pending).
- pending dup groups: 227 with exactly 1 raw member (155 of them
  ledger-only counterparts, not cross-checkable without verdict
  consumption), 3,359 with 0 raw members.

## Reproduction

Scripts are unchanged copies of the published ledger v2 kit
(`research/experiments/n11-dupkey-ledger-v2-class-planner-20261207/`):
dupkey_ledger_v2.py sha256 f935090d4350e02b48aa37aef1b483e23a6f1f6e0fa6f1ef85afa162e6d40f97,
class_planner.py 1c2b071db103192f918e0b09438835b1e04ead56e8d5f28d771658c69c958173,
gather_snapshot_v2.sh fee141738f4056a88c3f4813881839b49025647b036eb6012836f956c027a024.
gather_one_dir.sh is new (per-dir wrapper, same snapshot format).

Static inputs are the ledger v2 kit's pinned files, sha256-verified
copies: probe-worklist.csv
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
results-170th-kit.md
868320c39a2f0f008be454b404449cb7c9dd079c8755a65baaafad5e6263e9ed,
results-180th-shv.md
1776dd8781b671af029e666f780ec5514097ee2a5a5c29a231a0ce94645ddbf1,
ledger-measured-rows.csv.part1of2
d0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596 /
part2of2
26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add.

To reproduce the outputs from this kit:

```sh
cat input/raw-done-snapshot.txt.part1of2 input/raw-done-snapshot.txt.part2of2 \
  > input/raw-done-snapshot.txt.part1of1        # scripts glob part*
# place the five pinned static inputs above into input/
python3 scripts/dupkey_ledger_v2.py             # writes output/ledger-v2-report.txt, closed-groups.csv
python3 scripts/class_planner.py                # writes class-planner.csv, closeout-queue.csv, key-secured-gain.txt
```

verify/determinism-check.txt records that an immediate second run of
both scripts reproduced all five outputs byte-identically. Note: the
report header inside ledger-v2-report.txt says "gathered 2026-12-07
~22:30-22:45Z" — that string is hardcoded in the pinned script and
refers to the ORIGINAL ledger v2 snapshot; THIS kit's snapshot was
gathered 2026-12-08 00:37-00:52Z (the script was run unchanged).

## Snapshot contents / caveats (auditor notes)

- The snapshot deliberately contains TWO sections each for
  `_n11-160th-class30565-lane/output` and `_n11-156th-class25835-lane/output`:
  the initial gather (00:37-00:42Z) plus a fresh re-gather (00:47Z) to
  capture the rows those lanes completed after the first pass
  (r1059-r1061, r989-r991). Duplicate identical records are harmless
  by design: records are per-row lists, identical duplicates collapse
  in the row-keyed dicts and pass the same-row pair checks.
- One dangling `### DIR _n11-165th-class8956-lane/output` header with
  no content lines follows the 164th section: the first gather was
  killed by the environment timeout right after writing that header.
  A complete 165th section follows it. Harmless (header-only).
- The 208th lane dir was gathered in its post-completion state, i.e.
  including the duplicate-driver-era re-measured third A/B files for
  r1959/r1965 (node-identical to the originals; see the 217th kit's
  incident archive). The third.done guard files carry the original
  values; the closure and conflict checks are unaffected.

## Incidents (this session)

1. **First driver launch without setsid died silently at the bash-call
   boundary** (00:32Z): START lines were written, headers of the first
   pass files appeared, then nothing — loadavg ~0, no processes. The
   documented lesson (setsid is mandatory for lane drivers) was
   re-confirmed the hard way. Second launch (00:35Z) with
   `setsid nohup nice -n 19 ... &` survived across calls.
2. **A single-call full gather hit the 280s execution timeout and the
   environment was reset, killing both freshly relaunched drivers**
   (~00:42Z). Measurement loss: zero — the drivers had completed
   30565 r1059+r1060 and 25835 r989+r990 (all node-exact, .done
   guards written) before dying, and the resume-safe relaunch at
   00:43Z skipped them. The per-dir batching in gather_snapshot_v2.sh
   is per-DIRECTORY, which was still too coarse for one call on this
   mount (~0.15-0.2s per file open, 2,195 files). Fix: the new
   gather_one_dir.sh wrapper ran the remaining 16 dirs in 5 batched
   calls (25-60s each), plus the fresh re-gather of the two active
   lanes. The gather remains resumable via .gather-progress.txt.
3. Environment resets kill lane drivers (twice re-confirmed); the
   shared-log START lines plus output-dir mtime remain the only
   reliable liveness evidence, as previously documented.

## Epistemic state

All numbers above are coverage/bookkeeping measurements over raw
df-pn done markers; nodes are df-pn bookkeeping. No verdict is
consumed, no WIN/LOSS adjudication is made here, and the standard
11x11 empty board (19 roots, two-stone root {60,27}, third moves
{100,108}) and every closure class remain UNKNOWN at all times.
