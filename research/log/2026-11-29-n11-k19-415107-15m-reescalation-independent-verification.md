# n11 k19 415107 15M reescalation: independent verification (2026-11-29)

Independent verification of the published k19 415107 15M reescalation
(kit research/experiments/n11-twentyfifth-remainder-k19-415107-15m-reescalation-20261129,
declaration `a3c53165`, kit `c7329b1a`, completion log `0939fb5d`) by a
parallel long-term-lane session.  This session rebuilt the C++
scrutiny gate from the pinned gate sources and re-measured the k19
row BEFORE and independently of the owner kit's publication; every
pre-registered value of the declaration was reproduced node-exactly.
Bookkeeping only; NO root verdict claimed or consumed; the standard
11x11 empty board and all 19 central-reply roots stay UNKNOWN.

## (a) Gate binary rebuilt from the pinned sources

- Gate sources fetched at the pinned commit `154f3b7a` (full sha
  `154f3b7a67b97e13acbaee8b04dc74ddca728d19`) and sha256-verified:
  root kyouen_dfpn_root.cpp `9193f5b6...`, residual micro
  kyouen_residual_micro.hpp `5976935d...`, quarantine
  n11_s5_quarantine.hpp `2e36d694...` - the exact trio pinned by the
  chain kits.
- Built with zig 0.13.0 (ziglang.org tarball, `zig c++ -std=c++20
  -O2`); host binary sha256 `b8690de0...` (host-dependent
  bookkeeping, not pinned).
- Calibration BEFORE the k19 run: the k18 415106 row replayed at 15M
  reproduced the published raw BYTE-IDENTICALLY on this host
  (output sha `04975a19...` == the published k18 raw/scratch/gate
  four-pass pin, including wall_s 5): `88,15000000,2,2794769`
  node-exact.  The rebuilt gate is byte-faithful to the published
  chain evidence.

## (b) k19 input derived mechanically and byte-identically

This session constructed input/k19.input.csv independently from the
worklist head key (lo `1152921504606848033`, hi `4`, stones 5, legal
87): the result is byte-identical to the published
input/k19.input.csv (sha `f2d82e59...`).

## (c) k19 gate fresh cold pair: pre-registered values reproduced

Two fresh cold passes on this host (one process per pass):
BOTH LOSS(2) nodes 2,543,598 - node-exact the declaration's
pre-registered `87,15000000,2,2543598` (GATE-PASS fields).
Cross-host byte identity: this session's pass-1 raw (wall_s 4, sha
`dbe1d3dd...`) is byte-identical to the published FORMAL pair
raws/gate-at15m-k19-fresh-p1/p2.out and raws-at15m-k19-p1/p2.raw
(all `dbe1d3dd`), and this session's pass-2 raw (wall_s 5, sha
`d4ffb682...`) is byte-identical to the published pre-declaration
scratch pair (raws/scratch-k19-at15m-disclosed-p1/p2.raw, both
`d4ffb682`).  All six cold passes across the two hosts agree on
(legal,budget,result,nodes); the wall_s 4/5 straddle is the k16
wall_s-straddling precedent, disclosed and bookkeeping-only.

## (d) third_impl.js fresh pair: node-level fields reproduced

Published canonical third_impl.js (sha `08ea958f`, fetched from the
k19 kit and byte-verified) run twice fresh on this host:
`third,k19,5,87,87,2,2889644,1727390,...,clean,quads=95670,
ttOverwrites=29038,memoPower=22` on BOTH passes (wall_s 8.62/8.64)
- result 2 (LOSS), nodes 2,889,644, expansions 1,727,390,
ttOverwrites 29,038, quads 95,670, legalDerived 87 == legalIn,
reason clean, pair node-identical: ALL node-level fields exactly the
declaration's pre-registered third_impl pair and byte-equal on
node-level fields to the published raws/ti-k19-fresh-p1/p2.txt
(wall_s 9.00/8.98 differs only in that bookkeeping field).

## (e) Fetch-back: 17/17 byte-exact

All seventeen MANIFEST-sha256.txt entries of the published k19 kit
fetched from main and sha256-verified: 17/17 MATCH at full length
(DECLARATION, README, batch-summary, input, 11 raws, gate_runner,
third_impl).

## Result status

k19 = s5 415107 (key `1152921504606848033:4`, legal 87, serving
class 12264 ladder rank 1 unknown_now 23) resolves LOSS(2) at nodes
2,543,598 = 17.0% of the 15M budget - the ELEVENTH consecutive
worklist-head LOSS of the k01-k19 chain (WIN-stop did NOT fire;
WIN-specific mechanism), now confirmed by TWO independent host
lineages with byte-identical raws.  A LOSS row is an experiment fact
about one s5 position, NOT a class verdict, NOT a win-hit, NOT a
coverage event.

## Resume

Next chain steps: k19 adoption premeasure -> adoption -> reaudit on
the k18 template (BASE `0efa02ca` 6,926/234/6,692; increment row
`s5verdict,1152921504606848033,4,5,2,2543598`; expected merged shape
6,927/234/6,693; the owner session that published the k19 kit is
expected to take these Parts - check latest main before starting).
Work tree `/home/user/lane46/` (gate binary, pinned sources, k19
raws) may vanish on environment reset; every verification input is
re-derivable from published bytes as done here.  The standard 11x11
empty board, all 19 central-reply roots, the two-stone root {60,27},
the third-move pair {100,108} and every closure class (12264
included) remain UNKNOWN; nodes/wall_s are bookkeeping.  This lane
runs without access to the user's computer (scheduled task);
publication is via the GitHub API only.
