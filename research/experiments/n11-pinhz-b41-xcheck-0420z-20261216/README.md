# n11 pin-horizon b41 third-party xcheck kit — 0329z-cont session, 2026-12-16

Independent third-party xcheck of the batch 41 kit published by
the parallel 0315z-cont session:

- batch 41: research/experiments/n11-pinhorizon41-indefesc-0350z
  -20261216 (claim 715c1da2, 2026-12-16T03:51:47Z): the r2026
  INDEF-third standing-exclusion group resolved via the first
  third-cap escalation in the pin-horizon program (partner third
  @40M result=1 nodes=34,311,625, A/B pair-identical) + far row
  r30015 full dup pin (gate 15M INDET + 30M result=1 @29,074,428
  batteries, 4/4 node-exact vs partner; third pair @40M
  node-identical vs the partner's escalated third).

The xcheck session (0329z-cont, the same session that xchecked
b38/b39) had no involvement in producing the b41 kit. Primary
sources only: the bank output copy on the knowledge mount, the
published kit on main (re-fetched this session), the partner lane
raws (r2026: _n11-210th-class22637-lane), the pinned probe
worklist, and a fresh whole-mount marker walk taken this session
(2026-12-16T04:17:07Z).

## Results (all rerun scripts 3-run byte-identical)

- X0 (bank vs main, git blob SHA + size, 26 files):
  X0BLOB41_OK files=26 BAD=0
- X1 (independent staging: bank output + kit non-output re-fetched
  from main, git blob SHAs verified against main; published
  verifier 3x, rc=0, stderr empty, byte-identical):
  PINHZ41_OK checks=71 BAD=0 x3, X1RERUN41_OK
- X2 (independent re-implementation, not the published verifier):
  X2PARTNER41_OK checks=37 BAD=0
  - far gate 15M/30M batteries 4/4 node-exact == partner ledgers
    (90,0,15000000,0,15000000 INDET / 90,0,30000000,1,29074428)
  - partner pre-escalation thirds INDEF (runlimit:cap, budget.n
    15,000,001 / 30,000,001; third.done "0 30000001 30000000
    indef")
  - partner escalated third @40M A/B pair-identical, result=1
    nodes=34,311,625, clean (no runlimit), esc.done agrees
  - far third @40M == partner escalated third (fields 3-8,10-)
  - cross-implementation verdict agreement (third=1 == gate30=1);
    third/gate node ratio 1.180 inside the predicted ~1.19 band
  - key/stones/legal, input.csv, worklist lines (classes 22637 /
    22309, shared s5_index 719957)
- X3/X4 (claim-before-measure re-derived from get_commit; claim
  log identical at claim commit and at main; worklist copies
  sha256-pinned; worklist lines verbatim; far-row serving class
  22309 has no lane dir (UNSTAGED); fleet + driver sha256 pins):
  X3X4CLAIM41_OK checks=15 BAD=0
  - claim 715c1da2 2026-12-16T03:51:47Z < START 03:52:13
- X5 (fresh walk 04:17:07Z, 6,567 marker lines; open-set
  re-derivation with the published X5 closeout method):
  X5CURRENT41_OK checks=15 BAD=0
  - open set == 1 group / 1 far row only: the r634 group (far
    r3338, partner gate-only)
  - qualifying (same-cap) == 0; r2026 and r30015 both marked;
    the 3 b41 bank markers present in the walk
  - the 185th class-14102 lane is running (r3284 done inside the
    lane; r3338 pending in its queue)

Check totals: X0 26 + X1 213 (3 verifier runs x 71) + X2 37 +
X3/X4 15 + X5 15.

## Contents

- evidence/ - kit non-output files re-fetched from main (b41kit/:
  input 3 + scripts 2 + README + MANIFEST, git blob SHAs verified
  against main), main output listing (main-output-listing-b41.txt),
  claim log at the claim commit and at main (byte-identical), and
  the fresh walk index (walk-index-0417z.txt).
- scripts/ - the five xcheck scripts (x0_blob, x1_verify_rerun,
  x2_partner, x3x4_claim, x5_current).
- output/ - run logs (3-run byte-identical) + empty .err files.
- MANIFEST-sha256 - sha256 of every file above (MANIFEST itself
  excluded).

## Epistemic status

This kit certifies measurement bookkeeping and reproducibility
only. result values are per-row engine results at pinned caps,
NOT board verdicts. Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. The 40M escalation cap is outside the pinned
15M/30M lane protocol and stays a disclosed protocol extension
whose acceptance is the chain-owner's call. The 11x11 empty
board remains UNKNOWN.
