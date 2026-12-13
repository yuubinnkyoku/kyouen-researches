# class-4137 residue 60M side-escalation (r2292 / r2301 / r2302 / r2312) — third host, RESOLVED

The 174th class-4137 lane (probe worklist rows 2276-2331, 56 rows, FULL
CLASS) is unreachable: the lane container froze at 14:28Z (r2312
mid-third) and its extended deadline (21:04Z) passed unpublished. The
2120z frozen-state raw-level audit (kit
`n11-4137-frozen-state-rawlevel-audit-2120z-20261213`, FROZEN4137_OK=1544
BAD=0) verified the 36 done rows read-only and left exactly three open
esc triggers — r2292 (WIN-form gate @30M, third INDET at 30M), r2301 and
r2302 (gate-indef-30m, third INDET at 30M) — plus the partial r2312
(gate resolved WIN @15M, third INDET at 15M, no .third.done).

This kit closes all four rows by re-executing the published escalation
protocol on a third host (this sandbox, x86-64, sequential foreground
invocations; the script's content-validated resume consumed completed
passes across invocation boundaries, visible as `cached:` lines in the
esc logs).

## Protocol

`scripts/esc_one.sh` is the byte-exact escalation script of the 1002z
watcher kit (`n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213`,
sha256 1ddda5f9... — the same script family the 4725 watcher kit
re-published as esc_one4725.sh and that closed r2340/r2341).

- mode=full (r2301, r2302): gate 60M 4-pass battery (node-exact on
  replay fields 4-8) -> third A/B 60M pair (node-identical on fields
  1-8,10-, wallS excluded) -> auto-extension to a 90M pair on INDET.
- mode=thirdonly (r2292, r2312): the gate verdict comes from the lane
  log (already resolved at 30M / 15M); third A/B 60M pair -> 90M on INDET.

Assets re-verified before the runs: host_bin 36542394... (full lane
pin), third_impl.js 08ea958f... (k07 kit pin), per-row input CSVs
(sha256 == lane-mount pins, key/legal == the pinned worklist facts),
probe-worklist.csv 202992f5... (fleet-common pin). All outputs under a
scratch work dir; the lane dir was never written (read-only mount).

## Results (all rows two-impl row-closed, gate-decided + third-agreeing)

| row  | key                    | legal | gate                          | third                                   | esc.done |
|------|------------------------|-------|-------------------------------|-----------------------------------------|----------|
| 2292 | 1729945206863826944:0  | 95    | 1 @26,006,514 (lane 30M 4/4)  | 1 @30,758,630 (60M pair, clean)         | WIN-form |
| 2301 | 1729949604910206976:0  | 102   | 2 @51,649,725 (esc 60M 4/4)   | 2 @62,108,435 (60M INDET -> 90M pair, clean) | LOSS-form |
| 2302 | 1729947405886951424:0  | 102   | 2 @40,008,003 (esc 60M 4/4)   | 2 @48,402,489 (60M pair, clean)         | LOSS-form |
| 2312 | 3531385057812938752:0  | 91    | 1 @13,734,851 (lane 15M 4/4)  | 1 @16,337,165 (60M pair, clean)         | WIN-form |

- r2301: third 60M A/B pair node-identical INDET (runlimit:cap,
  60,000,001 nodes, ttOverwrites 55,805,687 on both sides) -> protocol
  auto-extension -> third 90M A/B pair node-identical result=2, clean.
- r2312 protocol note: the esc third ladder starts at 60M, so the
  lane's next rung (30M) was skipped; a 60M-resolving pair measurement
  is strictly more informative than an INDET-at-30M one. The lane-side
  15M raws are published under `r2312/lane/` for provenance.
- Node ratios (third/gate, observation): r2292 1.1827, r2301 1.2025,
  r2302 1.2098, r2312 1.1895. r2302 slightly exceeds the prior
  observed upper (1.206, r2341); recorded as an observation, not a
  defect — the protocol's hard requirements (gate 4/4 node-exact,
  third pair node-identical, two-impl agreement) all hold.

## Verification

`scripts/verify_esc_4137.py <kit-dir>` re-derives everything from the
kit's own published files: pinned asset hashes, input-CSV/facts
consistency, lane-side gate 4/4 node-exactness at every published cap,
lane third INDET ladder forms, esc gate 60M 4/4 node-exactness, esc
third pair identity per rung, two-impl agreement, esc.done/esc.gate
marker consistency, esc.log START/DONE key-legal lines and
conflict-marker absence, and the key/legal carried by every replay and
third line.

Result: **ESC4137_OK=136 BAD=0**, exit 0, two runs byte-identical
(`output/verify-run1.txt`, `output/verify-run2.txt`). One verifier-side
bug was fixed during development (final-rung tuple unpack order —
8 false BADs on the first run); zero defects in the esc data itself.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed, no WIN/LOSS
adjudication (chain-owner only); nodes are df-pn ledger counts, not
distances. All rows remain adoption-pending scratch. check.py/build.py
not run (no repo checkout, scheduled-task convention). The lane
container is unreachable (scheduled task); the lane dir on the mount
was read-only for this work.

## Remaining class-4137 state (for the chain owner)

- 36 done rows: audited (2120z kit).
- r2280/r2281/r2288/r2289: side-resolved by previously published kits.
- r2292/r2301/r2302/r2312: closed by this kit (two-impl row-closed).
- Unmeasured: r2313..r2331 (19 rows, queue never reached them), plus
  the r2317==r350 (class 5830) cache-agreement pincheck obligation that
  the completion toolchain enforces at assembly time. Relaunching the
  lane driver for the remaining rows is the owner's call.
