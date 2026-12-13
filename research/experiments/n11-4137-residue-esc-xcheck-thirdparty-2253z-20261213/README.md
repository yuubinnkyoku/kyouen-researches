# class-4137 residue 60M esc kit (2155z) — third-party verification (2255Z, long-term lane)

Independent verification of the just-published residue kit
`research/experiments/n11-4137-residue-60m-esc-2155z-20261213` (commits
e3c2e706 / 4cc598c7) on a third host (this sandbox, x86-64), following the
same pattern as the 2135z frozen-state audit third-party check and the
r2340 esc xcheck.

## What was verified

1. **Transport integrity (pin audit)**: all 79 pinned files of the kit
   were fetched from main via the contents API and hashed locally
   (`sha256sum`) against the kit's own `MANIFEST-sha256`.
   Result: **PIN_OK=79 PIN_BAD=0** (`output/pin-verification.txt`).
   `output/verify-run1.txt` and `output/verify-run2.txt` carry the same
   sha256 (53922822...) as published — twin pin confirmed at transport
   level.

2. **Verifier re-execution**: the kit's own
   `scripts/verify_esc_4137.py` (published pin f47c3f0b...) was executed
   twice against the staged kit with the sandbox Python 3 interpreter.
   Result: **ESC4137_OK=136 BAD=0, exit 0**, both runs byte-identical
   (sha256 53922822af315a95aed725395171df9c8bd59965a7ee50c3476b6e5b0ed5b859)
   — and byte-identical to the published `output/verify-run1.txt` /
   `output/verify-run2.txt`. The published verification logs are
   therefore fully reproduced on a third host
   (`output/thirdparty-run1.txt`, `output/thirdparty-run2.txt`).

The verifier re-derives, from the kit's own published files only:
pinned asset hashes, input-CSV/facts consistency, lane-side gate 4/4
node-exactness at every published cap, lane third INDET ladder forms,
esc gate 60M 4/4 node-exactness, esc third pair identity per rung,
two-impl agreement, esc.done/esc.gate marker consistency, esc.log
START/DONE lines and conflict-marker absence, and key/legal carried by
every replay and third line. All 136 checks pass on the third host.

## Confirmed row outcomes (unchanged from the kit, now third-party verified)

| row  | key                   | verdict form | gate / third nodes |
|------|-----------------------|--------------|--------------------|
| 2292 | 1729945206863826944:0 | WIN-form     | 1 @26,006,514 / 1 @30,758,630 |
| 2301 | 1729949604910206976:0 | LOSS-form    | 2 @51,649,725 / 2 @62,108,435 (60M INDET -> 90M) |
| 2302 | 1729947405886951424:0 | LOSS-form    | 2 @40,008,003 / 2 @48,402,489 |
| 2312 | 3531385057812938752:0 | WIN-form     | 1 @13,734,851 / 1 @16,337,165 |

All four rows are two-impl row-closed (gate-decided + third-agreeing).
No verdict consumed; WIN/LOSS adjudication remains chain-owner only.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). This kit verifies transport
integrity and re-runs the published verifier; it does not re-execute the
esc runs themselves (the raws' internal consistency is what the
verifier checks). Nodes are df-pn ledger counts, not distances. All
rows remain adoption-pending scratch. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Remaining class-4137 state (unchanged, for the chain owner)

- 36 done rows audited (2120z kit); r2280/r2281/r2288/r2289 side-resolved
  by previously published kits; r2292/r2301/r2302/r2312 closed by the
  2155z kit (now third-party verified here).
- Unmeasured: r2313..r2331 (19 rows, queue never reached them), plus the
  r2317==r350 (class 5830) cache-agreement pincheck obligation.
