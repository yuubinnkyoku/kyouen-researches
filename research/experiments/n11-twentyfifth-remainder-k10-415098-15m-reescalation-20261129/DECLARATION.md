# Declaration: n11 25th selection second probe k10 415098 15M reescalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh post-publication solver runs of this Part.  Any
parallel lane must not run the k10 reescalation until this Part's
completion log appears.  Declaration HEAD pin:
`9e49f34a1a9dd9dfaca86ba2c30bcf3f030ee9cf` (re-fetched immediately
before this push; it is this lane's own k09 adoption reaudit
completion log, path-independent of this Part).

## Scope

Second 15M-budget exact-replay escalation probe of the 25th fresh
closure-ladder-top selection.  Probe k10 = the new worklist
probe_order 1 row after the k09 canonical LOSS-row adoption = s5
index 415098, key `1152921504606880801:0`, legal 85, a
cost-unknown child of the serving class 12264 (ladder rank 1,
unknown_now 32 after the k09 adoption), exactly as pinned by the
published k09 adoption reaudit (worklist 64,238 -> 64,237; new
worklist head s5 415098, key `1152921504606880801:0`, legal 85;
reaudit kit `2fb0350c`, completion log `9e49f34a`).  There is NO
earlier stage-1 2M record for k10 (fresh selection row); the
fresh pairs of this Part are the first published record for this
row.  Head basis of this Part: `f532e6ed...` (6,917 rows WIN 234 /
LOSS 6,683, k09 415097 15M canonical adoption kit `97390d06`,
completion log `d88d62be`); concurrently-owned lanes may move the
head in parallel - path-independent of this Part.

## Pre-declaration scratch (disclosed)

- jsreplay replica pair (runner sha `84585617`, byte-identical
  to the published k09 reescalation kit's pinned runner; fresh
  cold solver per pass, budget-pinned --only=5 --memo=22):
  p1 = p2 = **LOSS(2), nodes 3,787,250**, wall_s 18 / 18, raws
  byte-identical (`9ddb7f44...` both, wall_s included).
- C++ scrutiny gate pair (gate binary built from the pinned gate
  sources at commit `154f3b7a` (root `9193f5b6`, residual micro
  `5976935d`, quarantine `2e36d694`), zig 0.13.0 tarball
  `d45312e6`, `zig c++ -std=c++20 -O2`, same reproduced
  configuration, 2 fresh cold passes): p1 = p2 = **LOSS(2), nodes
  3,787,250**, wall_s 7 / 7, raws byte-identical (`255af8f9...`
  both) - **2-implementation node-exact LOSS agreement, 4 cold
  passes total**.
- k10 resolved at nodes 3,787,250 = **25.2% of the 15M budget**
  (chain so far: k01 36.4% @50M-budget lane, k02 53.6%, k03
  17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%, k08 14.9%,
  k09 15.8% first LOSS); recorded as an experiment fact, not a
  prediction about any later row.

## Second consecutive worklist-head LOSS

k01-k08 all resolved WIN(1) and were adopted as WIN rows.  k09
was the FIRST worklist-head row of this chain to resolve LOSS(2)
and was canonically adopted as a LOSS row.  k10 is the SECOND
consecutive worklist-head row to resolve LOSS(2) at the 15M
budget.  This is an experiment fact about ONE s5 position; it is
NOT a verdict for the serving class 12264, NOT a win-hit, and
NOT a coverage event: a resolved LOSS child removes one unknown
from the census without excluding any owner class (LOSS rows do
not drive owner-class exclusion in the update8/refresh
machinery).  WIN-stop did NOT fire (it is WIN-specific); the
k10 LOSS row's canonical adoption effects (census
unknown/loss-known deltas, serving-class 12264 unknown_now 32 ->
31 expectation, ladder membership) MUST be pre-measured fresh at
the then-current head before any adoption declaration.

## Pre-registered expected values (SSOT = the fresh runs)

- Fresh jsreplay pair post-publication: LOSS(2), nodes 3,787,250,
  node-identical pair, byte-identical to the scratch pair except
  possibly wall_s.
- Fresh C++ gate pair post-publication: LOSS(2), nodes 3,787,250,
  node-identical pair, agreeing node-exactly with the jsreplay
  pair.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
