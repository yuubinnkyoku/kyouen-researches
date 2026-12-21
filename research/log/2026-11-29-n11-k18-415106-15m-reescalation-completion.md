# Completion: n11 25th selection tenth probe k18 415106 15M reescalation

Completion log of the long-term 11x11 lane's k18 reescalation Part.
Declaration commit 0dfd47f9 (canonical copy
research/log/2026-11-29-n11-k18-415106-15m-reescalation-declaration.md,
HEAD pin 7652e83b, single-owner publish-then-execute).  Kit commit
238e3664: research/experiments/n11-twentyfifth-remainder-k18-415106-15m-reescalation-20261129/
(18 files, DECLARATION byte-identical to the canonical copy,
fetch-back 18/18 byte-exact at full length, FRESH-RUN-OK: a fresh
gate pair re-run from the PUBLISHED kit bytes reproduces the
published raws byte-identically, 04975a19...).

## Result (all MEASURED, fail-closed)

- **k18 (s5 index 415106, key 1152921504606848033:268435456, legal
  88, cost-unknown child of the serving class 12264, ladder rank 1
  unknown_now 24 after the k17 adoption; head basis 5d4106a5...
  6,925 rows WIN 234 / LOSS 6,691) resolves LOSS(2) at nodes
  2,794,769 = 18.6% of the 15M exact-replay budget.  This is the
  TENTH consecutive worklist-head row of the k01-k18 chain to
  resolve LOSS (k09, k10, k11, k12, k13, k14, k15, k16, k17, k18).
  WIN-stop did NOT fire (it is WIN-specific).**
- Fresh post-publication C++ scrutiny gate pair (pinned gate
  sources at commit 154f3b7a: root 9193f5b6, residual micro
  5976935d, quarantine 2e36d694; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary rebuilt on this host sha facd5eb8,
  host-dependent bookkeeping; fresh cold process per pass):
  p1 = p2 = LOSS(2) nodes 2,794,769 (wall_s 5/5), node-identical,
  raws byte-identical
  04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12
  and byte-identical to the disclosed pre-declaration scratch pair -
  4 cold passes total on this host, all byte-identical.
  GATE-PASS 88,15000000,2,2794769 (gate_runner.sh, FAIL-closed,
  machine-adapted from the published k17 kit runner).
- Gate-binary calibration BEFORE the k18 scratch: the rebuilt
  binary reproduces the published k17 raw node-exactly (k17 input,
  budget 15M, replay row 88,15000000,2,3052694, matching the
  published k17 kit raws f9fbc1cc... on (legal, budget, result,
  nodes); this host wall_s 5 vs the published 6 - wall_s is
  bookkeeping, not pinned).
- Second-implementation corroboration (AMENDMENT, disclosed before
  execution, inherited from the k11-k17 reescalation declarations):
  the published canonical third_impl.js (sha 08ea958f, republished
  in the kit scripts/) agrees on the result.  Fresh
  post-publication pair (--row=k18 --stones=5 --legal=88
  --lo=1152921504606848033 --hi=268435456 --cap=400000000
  --wallcap=260 --memo-power=22): p1 = p2 = LOSS(2), nodes
  3,206,199, expansions 1,825,665, ttOverwrites 66,792, quads
  95,670, wall_s 9.86 / 10.23, legalDerived 88 == legalIn, reason
  clean - identical passes on all node-level fields and identical
  to the disclosed scratch passes (scratch wall_s 9.62 / 9.54).
  All pre-registered expected values of the declaration confirmed
  with ZERO deviation.  The jsreplay replica runner (sha 84585617)
  remains NOT republished anywhere in main; supersede this
  amendment if a later lane republishes it.
- There is NO earlier stage-1 2M record for k18 (fresh selection
  row); this Part is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second), k11 21.9%
  (third), k12 15.8% (fourth), k13 23.8% (fifth), k14 29.6%
  (sixth), k15 13.6% (seventh), k16 25.4% (eighth), k17 20.4%
  (ninth), **k18 18.6% (TENTH consecutive LOSS)**.
- Parallel-lane note: the ag2q finite-geometry fast lane published
  K1424/K1425 items (7652e83b, 0b956de4, 1f90297c) around this
  Part's declaration and kit pushes - subject-disjoint
  (finite-geometry bookkeeping, no kyouen-game verdict), no
  interference; this lane's k18 chain is path-independent.

## LOSS-row semantics (no verdict consumed)

The k18 LOSS row is an experiment fact about ONE s5 position.  It
is NOT a verdict for the serving class 12264, NOT a win-hit, and
NOT a coverage event: LOSS rows do not drive owner-class exclusion
in the update8/refresh machinery.  The canonical adoption effects
(census unknown/loss-known deltas, serving-class 12264 unknown_now
24 -> 23 expectation, ladder membership, and the MEASURED owner
union of s5 415106 to be recomputed at the frozen graph per the
k11 reaudit ERRATUM precedent) MUST be pre-measured fresh at the
then-current head before any adoption declaration.

## Resume (before touching work, re-fetch the latest main; hourly
parallel runs possible)

- Next: k18 415106 15M LOSS-row canonical adoption chain = adoption
  premeasure (BASE = head of record 5d4106a5 6,925/234/6,691 +
  the k18 LOSS row `s5verdict,1152921504606848033,268435456,5,2,2794769`
  inserted in (lo,hi) order; expected shape 6,926/234/6,692, worklist
  64,229 -> 64,228 with new head s5 415107 key
  1152921504606848033:4 legal 87; owner union to be MEASURED at the
  frozen graph, never inherited) -> adoption (G6 expected-merged-sha
  gate; maker/battery templates from the k17 adoption kit 3107e06d)
  -> adoption reaudit (templates from the k17 reaudit kit parts
  1ad90396/57229000/0b32eee8/426cb884, completion log 86883d63).
- Working tree /home/user/lane46/ (gate sources 154f3b7a pins
  verified: root 9193f5b6 = kyouen_dfpn_root.cpp, micro 5976935d =
  kyouen_residual_micro.hpp, quarantine 2e36d694 =
  n11_s5_quarantine.hpp; zig 0.13.0 d45312e6; gate binary facd5eb8;
  k17 template kit; k18 kit) may vanish on environment reset - all
  published artifacts are reconstructible from main pins (declaration
  0dfd47f9, kit 238e3664).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
