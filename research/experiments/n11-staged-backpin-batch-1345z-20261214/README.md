# n11 staged-lane backward-pin batch side measurement (2026-12-14 1345z, 1230z session addendum)

Early discharge, by side measurement, of the three backward dup
pins of staged-but-unstarted lanes whose partners carry FULL
node-count ledgers (batch of 3 rows; same method as this session's
r7026/r7027/r2464/r2558 side kits):

1. **r3087 == r1515** — class-10237 lane's only backward pin
   (partner class 14743, 169th-class14743 lane).
2. **r6369 == r1843** — class-8522 lane backward pin
   (partner class 14295, 199th-class14295 lane).
3. **r6370 == r1315** — class-8522 lane backward pin
   (partner class 8956, 165th-class8956 lane).

Claim published BEFORE measurement start:
`research/log/2026-12-14-n11-staged-backpin-batch-claim-1345z.md`
(commit 65dcc8d6). Excluded (recorded in the claim): the
class-11566 lane's r5626==r189 / r5627==r230 and the class-7948
lane's r4535==r246 have cache-sourced partner verdicts with no
node-count pin — no node-exact reproduction is possible from a
cache entry.

## Result (all machine-checked)

| row | gate fields 4-8 (4/4 node-exact @15M) | third pair @15M | partner ledger |
|-----|--------------------------------------|-----------------|----------------|
| r3087 | `78,0,15000000,2,6064545` | result=2 nodes=6,931,559, sec 4,057,728, ttOw 2,740,073, clean | r1515 identical |
| r6369 | `74,0,15000000,1,3648189` | result=1 nodes=4,152,176, sec 2,449,328, ttOw 372,529, clean | r1843 identical |
| r6370 | `84,0,15000000,2,4581245` | result=2 nodes=5,290,559, sec 2,999,883, ttOw 1,173,404, clean | r1315 identical |

**WIN/LOSS conflict: 0** across all three pins. All three dup
groups are FULLY-VERIFIED (two-implementation, two-context). The
staged lanes' future lane-side measurements of these rows must
reproduce the same values (r2312 precedent; third independent
confirmation). The staging READMEs already list these pins.

## Incident record (honest)

The first driver version was not resume-safe; a 300s bash-call
timeout killed it mid-r3087-third (13:31-13:36Z) and an
environment reset wiped the kwork scratch (also killing this
session's three lane drivers, which were relaunched resume-safe
from their knowledge-mount state, zero completed-pass loss). The
driver was then hardened with per-pass `# replay_done`, per-side
third and per-row done guards (same guard set as the lane
drivers) and the batch completed across three foreground chunks
(13:38-13:55Z). The published measure.log carries the full
multi-chunk history including the SKIP lines; all raws in the
bank/kit are from the pinned binaries (sha256 re-verified at
every chunk start).

## Files

- `input/r{3087,6369,6370}.input.csv` — 11-field measurement
  inputs derived from the pinned worklist.
- `input/worklist-lines-*.txt` — pinned-worklist header + the dup
  pair lines (witness, both directions).
- `input/*.witness` — partners' third raws (cross-row ledger
  witnesses).
- `output/` — measure.log, per-row gate 4-pass raws (+empty
  .err), third A/B raws, done markers, gate fields files.
- `scripts/measure_batch.sh` — the measurement driver (hardened +
  resume-safe).
- `scripts/verify_batch.py` — self-contained verifier.
  **BATCHDUPPIN_OK checks=199 BAD=0, run twice byte-identical.**

## Reproduction

```
bash scripts/measure_batch.sh   # ~15 min, 1 process at a time, nice 19
python3 scripts/verify_batch.py <kit-dir>   # expect OK BAD=0
```

Pins: bin/host_bin 36542394eb3f7ab0..., third/third_impl.js
08ea958f..., worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
(re-verified at run time by the driver).

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). result values are
per-row df-pn gate results for specific probe positions, not board
verdicts; nodes are df-pn ledger counts, not distances; all rows
remain adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. check.py / build.py not run (no
repo checkout in sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).
