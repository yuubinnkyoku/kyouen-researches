# n11 x5current snapshot — forward-side open set re-derived at 14:10Z (1410z, 2026-12-16)

Fresh whole-mount walk + dynamic open-set re-derivation by the 1305z
long-lane session, adapting the published `x5_current_1233z.py`
semantics (1230z session kit `n11-x5current-1233z-20261216`) with
targeted per-dir raw lookups (mount-wide recursive globs are too
slow; partner dirs are taken from the walk index itself).

## Result

**X5CURRENT1410Z_OK checks=12 BAD=0** (run log
`output/x5-run-1410z.txt`).

Forward-side open set at 14:10Z: **5 qualifying / 0 excluded**,
far rows `r4772, r11063, r12981, r17433, r63237`.

- The 4 known qualifying (born 11:0xZ from 10237 partners
  r3064/r3065/r3067/r3073, same-cap 15M pair-identical) all
  persist.
- **NEW since the 1233z walk (12:36Z)**: far row **r63237**
  (class 10297) vs partner **r3093** (class 10237), same-cap
  15M. The 1250z session's 10237 lane resume-1 crossed the
  frozen frontier r3077 and measured r3093 at 14:07:51Z (gate
  4/4 node-exact result=2 @2,562,127) with the third pair
  completing 14:08:09Z (result=2 @2,889,750, pair-identical,
  A/B node-identical: `third,3093,5,92,92,2,2889750,1760734,...`
  both passes). This was one of the two "disclosed-but-unborn"
  forward dups in the 1233z kit (r3093=r63237); the obligation
  is now born and pin-verified against the live lane raws
  (check D-newborn-63237-3093-pin).
- Still unborn: r3101=r18018 (partner r3101 not yet measured);
  8816-lane dups r2651=r5494 and r2667=r12397 (lane was at
  r2647 at walk time, partners unmeasured).

## Walk snapshot

Whole-mount marker walk completed 14:09:59Z: 6,915 `r*.done`
markers (3,546 std + 3,344 third + 13 esc + 12 variant), up
from ~6,788 r-markers at the 1233z walk (12:36Z), consistent
with lane progress (8247 lane completed 14:01:59Z, 8816 at
r2646, 10237 at r3093+, 4725/6239 resumed rows).

The full walk-index (334,301 bytes, sha256
`da8d80268aff4cfa363d32b7c15233b4c47f9325a70e3948c2ae7f62ef01916a`)
is **not inlined** in this kit (publish payload limits).
`output/walk-summary-1410z.txt` pins its hash, line count,
per-lane breakdown, and the exact regeneration command; anyone
with mount access can regenerate it byte-identically at the
same file-set state and hash-verify.

## Reproduction

```
# on the knowledge mount:
cd /home/user/knowledge/kyouen-research
for d in _*; do [ -d "$d" ] && find "$d" -type f -name 'r*.done'; done | sort
#   -> walk-index (hash-pin above), then:
python3 scripts/x5_current_1410z.py   # expects IDX at /home/user/work/walk-index-1410z.txt
```

Primary sources: pinned probe worklist (sha256 202992f5...,
63,758 rows, 3,597 dup groups; re-hash-verified this run) and
the live lane raws on the mount.

## Epistemic status

11x11 empty board: **UNKNOWN** (unchanged). Verdicts NOT
consumed; qualifying far rows are reproducible-pin obligations
(adoption-pending scratch), not adjudicated results; WIN/LOSS
adjudication is chain-owner-only. `result=2` values are per-row
df-pn engine results under the stated budget. check.py /
build.py not run (no repo checkout; n11-lane convention).
Scheduled task; user PC unreachable this session.
