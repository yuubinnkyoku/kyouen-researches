# n11 class-4508 battery (2115z, 2026-12-22): u62-band queue item viable_rank
140 = 4508@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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

The u61 band (0900z bandscan kit, 138 classes) is fully claimed: rank
138 = 34337 is in flight with the 2020z session (ck0 20:59:14Z, ck1
21:20:07Z keys 2/59). The u62 band (same 0900z kit, band-scan-u62) has
211 classes (73 new at exactly 62, all groups_served 3), 12,082
distinct keys, queue in published viable_rank order. Rank 139 = 3984
was staked and closed by the 2105z session lineage (STOP_AT_WIN
terminal 1/62, WIN child 145989, adoption-pending projection; ck2
21:12:43Z). **This kit is the from-scratch class-4508 battery
(viable_rank 140, groups_served 3), the second u62-band queue item**
(claim 2026-12-22-2115z-4508-battery-claim.md).

Session-context disclosure (2115z): this session first completed the
fetch-back verification of the 3984 ck1/ck2 publications (17+4 files,
all byte-exact against the local git blob SHAs), then staked 4508. No
new main clobber in the 21:0x-21:2xZ window (no mass-removal commits
on tip; the last XCC-lane stale-tree clobber remains bf1854c933 at
17:04Z). The 4 citation-closable u62 classes (12253 rank 166 /
26779 rank 193 / 29201 rank 195 / 31765 rank 203) sit behind 4508 in
the published viable_rank order and remain adjudication-pending;
battery-era WIN children published to date (including the 3984 WIN
child 145989) create no new u62 citation closures, so 4508 is the
correct next from-scratch battery.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (blob-sha-verified 121584c039ce...,
  recomputed this session against the published CRLF form); the
  extraction filter reproduces keys-3984.txt byte-exact against the
  same u62 children CSV (re-verified this session) and keys-4508.txt
  is the 16th consecutive extraction — the second from the u62
  children CSV. legal mean 106.2419 (min 86, max 113), 0 dup s5_index,
  0 dup key, 0 winchild keys.
- Full-registry cross-check (all published verdict-row files: the
  0900z baseline 1,927 rows + addendum-1450z 66 + addendum2 57 +
  addendum3-1650z 8 + addendum3-1720z 2 + addendum4 10 + addendum5 18
  + addendum6 31 + the 29828 closure CSV 3 + the 16246 costchild CSV 4
  + the 45072 upgrade row + the 3984 costchild verdict CSV (145989)
  + the 34337 ck1 rows (958349/958373); union 2,066 unique kids):
  **0 pre-measured keys — all 62 keys are first cold-starts.**
  In-flight done sets at 21:2xZ: 34337 2, 3984 1 (STOP_AT_WIN
  terminal, closed), 29004 25, 34138 7, 16831 4, 32892 0, 17180 0 —
  **0 intersection with the 62 keys.**
- Dual-service 4 keys: 169244 (serves 4508 + 9274, carried rank 51),
  143353 (serves 4508 + 13170, new@62 rank 169), 166805 (serves 4508 +
  10502, new@62 rank 159), 169215 (serves 4508 + 7626, new@62 rank
  147). None of the 4 kids has a published WIN row, so 4508 is not
  citation-closable and a from-scratch battery is required. A WIN on
  143353, 166805 or 169215 would be a dual-closure WIN (closes
  13170/10502/7626 as well, the 826480/26782 pattern).
- Kit staged from the published 3984 kit (2105z) by machine sed
  (3984 -> 4508) with **0 non-sed tokens** (the done counter already
  reads /62; the 34138->3984 staging needed a /61 -> /62 fix, this one
  needs none); the inverse-transform roundtrip (4508 -> 3984) was
  verified byte-exact 6/6 on the staged scripts. Engines sha-pinned
  byte-exact (jsreplay 845856175d3c..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce...). Protocol unchanged: gate 4 fresh-cold
  @15M, 4/4 INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 21:18:35Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 (host value; environment-sensitive field —
pin judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z
lesson) ttOverwrites=66792, clean, quads=95670, memoPower=22.

## Kit

research/experiments/n11-4508-battery-2115z-20261222/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
