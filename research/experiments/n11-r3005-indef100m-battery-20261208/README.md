# n11 r3005 indef-100m battery - RESULT (class-34197, first gate-indef-30m row)

Staged and pre-registered by the 15:07Z session on 2026-12-08 (owner of
the 34197 lane, claim 21872379). Pre-registration, pushed BEFORE launch
(commit 58cb5a62f7):
research/log/2026-12-08-n11-r3005-indef100m-battery-staging.md

## Result (2026-12-08 16:13:18Z, BATTERY100M_R3005_ALL_COMPLETE)

r3005 = LOSS(2) at cap 100M, by two independent implementations.

- Gate (primary impl, host_bin 36542394eb3f7ab0...): 4/4 fresh-cold
  passes at budget 100,000,000, node-exact on replay fields 4-8:
  99,0,100000000,2,41580593 (legal=99, is_or=0, budget=1e8,
  result=2, nodes=41,580,593). The 30M gate-indef is resolved: the
  verdict flips INDET -> 2 inside 100M (r3005.done).
- Third impl (third_impl.js, sha256 08ea958ff59c3234...): A/B pair
  node-identical on fields 1-8,10- (wallS excluded): result=2,
  nodes=49,313,183, cap=100M, key 10376293542535364609:67108864,
  legal=99, quads=95670, ttOverwrites=45,118,879, memoPower=22
  (r3005.third.done: 2 49313183 100000000 pair-identical).
- Cross-implementation: same verdict, result=2 (the LOSS code in the
  lane corpus semantics: 1=WIN, 2=LOSS, the same code the k18 pin
  carries); node counts differ across implementations as expected.
- k18 calibration ran first and passed: gate 2/2 node-exact
  88,0,15000000,2,2794769 (13s / 27s) + third prefix
  third,k18cal,5,88,88,2,3206199,1825655 (k18cal.gate.ok).

## Kit contents

16 evidence files under scripts/ input/ output/ (see MANIFEST-sha256).
The third implementation is NOT duplicated here: the pinned
third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
git blob sha1 75fe206adf8fba5a37b4154b43ffaeb7d1bfc385) is byte-identical
to the already-published copy at
research/experiments/n11-k07-958080-thirdimpl-20261129/scripts/third_impl.js
(verified via git blob sha1 at publication time). The primary binary
host_bin (14,559,624 bytes, sha256
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb) is
pinned but not published (size); it is the fleet binary of the 34197
lane kit, also pinned in the pre-registration log.

## Honest disclosures

- pp2.out and pp4.out are byte-identical (sha256 3d21b0bc...),
  including the integer wall_s=302 field. They were separate
  sequential invocations inside the logged window 15:35:17 ->
  15:55:29 (266+302+334+302 = 1204s, consistent with the log
  timestamps); node-exactness is checked on fields 4-8, which
  exclude wall_s. Identical integer wall time is a load coincidence,
  disclosed here rather than hidden.
- All six stderr captures (.err: k18cal.pp1/pp2, r3005 pp1-pp4) are
  0 bytes (sha256 of the empty string); they are not published as
  files.
- The battery ran in the same sandbox as the 15601 + 34197 lane
  drivers (3 CPU-bound processes, all nice -n 19, on ~1 core), within
  the modest-parallelism budget; wall times are load-inflated and
  are excluded from all exactness checks.

## Verdict consumption

NOT consumed. The r3005 row of the class-34197 segment remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. This battery resolves the row's indef-30m flag (both
implementations give result=2 within 100M), subject to the owner's
adoption pass.

## Reproduction

Restore bin/host_bin per the pre-registration pin, then:

  bash scripts/battery100m_r3005.sh <deadline-epoch>

Resume-safe (per-pass .out with a replay_done marker is skipped;
.done skipped). Reset-safe: outputs on a persistent mount. Wall time
for the row: ~40 min on 1 core at nice 19 (gate 4 passes ~20 min +
third pair ~18 min).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. All 19 roots / closure classes
UNKNOWN at all times. Verdicts not consumed; all rows
adoption-pending scratch. check.py / build.py not run (no repo
checkout in the sandbox; n11-lane convention).
