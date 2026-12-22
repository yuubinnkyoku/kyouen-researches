# n11 class-3984 battery (2105z, 2026-12-22): u62-band queue item viable_rank
139 = 3984@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — STAKED

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u61 band (0900z bandscan kit, 138 classes) is now fully claimed:
ranks 110-137 closed/staked/skipped as published, rank 138 = 34337
staked by the 2020z session (ck0 20:59:14Z). This session yielded the
34337 stake race (the 2020z ck0 landed first; earlier ck0 timestamp
wins per the 9809 precedent) and moved to the pre-extracted u62 band
(same 0900z kit, band-scan-u62): 211 classes (73 new at exactly 62,
all groups_served 3), 12,082 distinct keys, queue in published
viable_rank order. **This kit is the from-scratch class-3984 battery
(viable_rank 139, groups_served 3), the first u62-band queue item**
(claim 2026-12-22-2105z-3984-battery-claim.md).

Session-context disclosure (2105z): no new main clobber in the
20:51-21:0xZ window (no mass-removal commits on tip; the last
XCC-lane stale-tree clobber remains bf1854c933 at 17:04Z, restored by
the 1620z session). Before staking, this session re-ran the cross-band
citation audit for the 73 new@62 classes against the current registry
(addendum-6 post-state: 2,113 pair-unique rows / 2,063 unique kids /
98 WIN rows): the 4 known citation-closable u62 classes stand
(12253 rank 166 via 414415; 26779 rank 193 via 816226; 29201 rank 195
via 547154; 31765 rank 203 via 901588 + 923944 double witness) and
**the battery-era WIN children published since the 0900z audit create
no new u62 citation closures** — all four sit behind 3984 in the queue
order, so 3984 is the correct next from-scratch battery.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (blob-sha-verified 121584c039ce...,
  recomputed this session); the extraction filter reproduces
  keys-34138.txt byte-exact against the u61 children CSV (re-verified
  this session; the 13th published keys file reproduced by the filter)
  and keys-3984.txt is the 15th consecutive extraction — the first
  from the u62 children CSV. legal mean 106.4194 (min 86, max 113),
  0 dup s5_index, 0 dup key, 0 winchild keys.
- Full-registry cross-check (all published verdict-row files: the
  0900z baseline published-verdict-rows.csv 1,927 rows + addendum-1450z
  66 + addendum2 57 + addendum3-1650z 8 + addendum3-1720z 2 + addendum4
  10 + addendum5 18 + addendum6 31 + the 29828 closure CSV 3 + the
  16246 costchild CSV 4 + the 45072 upgrade row, plus the in-flight
  done sets at 21:0xZ: 29004 25, 34138 7, 16831 4, 32892 0, 17180 0):
  **0 pre-measured keys — all 62 keys are first cold-starts; 0
  intersection with every in-flight measured set.**
- Dual-service 4 keys: 145989 (serves 3984 + 6439, carried rank 56),
  142892 (serves 3984 + 12741, new@62 rank 168), 145579 (serves 3984 +
  10056, carried rank 23), 145974 (serves 3984 + 7118, new@62 rank
  146). None of the 4 kids has a published WIN row, so 3984 is not
  citation-closable and a from-scratch battery is required. A WIN on
  145974 or 142892 would be a dual-closure WIN (closes 7118/12741 as
  well, the 826480/26782 pattern).
- Kit staged from the published 34138 kit (1915z) by machine sed
  (34138 -> 3984) plus one disclosed count fix: parallel_slice_3984.sh
  prints done=$n_done/62 (u62 classes have 62 keys; the only non-sed
  token, inverse-transform roundtrip verified byte-exact 6/6).
  Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 21:03:09Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 (host value; environment-sensitive field —
pin judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z
lesson) ttOverwrites=66792, clean, quads=95670, memoPower=22.

## Kit

research/experiments/n11-3984-battery-2105z-20261222/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
