# n11 pin-horizon b38/b39 third-party xcheck kit — 0329z session, 2026-12-16

Independent third-party xcheck of the two parallel-session cross-cap
closure kits published on main:

- batch 38: research/experiments/n11-pinhorizon38-crosscap-0322z
  -20261216 (0315z session, claim 25501e7f, r740 group far rows
  r30418/r49628)
- batch 39: research/experiments/n11-pinhorizon39-crosscap-0333z
  -20261216 (0315z cont. session, claim 9b29d39f, r1749 group far
  rows r39243/r56312)

The xcheck session (0329z, the same session that closed b40,
reclaimed the b37 orphan, and published the X5 closeout) had no
involvement in producing either kit. Primary sources only: the bank
output copies on the knowledge mount, the published kits on main
(re-fetched this session), the partner lane raws (r740:
_n11-150th-class31600-lane, r1749: _n11-173rd-class6040-lane), the
pinned probe worklist, and the published X5 closeout kit.

## Results (all 3-run byte-identical where rerun)

- X0 (bank vs main, git blob SHA + size, 54 files):
  X0BLOB3839_OK files=54 BAD=0
- X1 (independent staging: bank output + kit non-output re-fetched
  from main; published verifier 3x per kit, rc=0, stderr empty,
  byte-identical): PINHZ38_OK checks=75 BAD=0 x3,
  PINHZ39_OK checks=75 BAD=0 x3, X1RERUN3839_OK
- X2 (independent partner-ledger re-implementation, not the
  published verifier): X2PARTNER3839_OK checks=80 BAD=0
- X3/X4 (claim-before-measure re-derived from get_commit; claim
  logs identical at claim commit and at main; worklist copies
  sha256-pinned; worklist lines verbatim; UNSTAGED serving classes
  have no lane dirs; fleet + driver sha256 pins):
  X3X4CLAIM3839_OK checks=28 BAD=0
  - b38: claim 25501e7f 2026-12-16T03:21:49Z < START 03:22:07Z
  - b39: claim 9b29d39f 2026-12-16T03:33:10Z < START 03:33:25Z
- X5 (published X5 closeout re-run from pinned evidence; b38/b39
  rows and partners marked in the certified open-set state):
  X5CURRENT3839_OK checks=15 BAD=0

Check totals: X0 54 + X1 450 (6 verifier runs x 75) + X2 80 +
X3/X4 28 + X5 15.

## Contents

- evidence/ - kit non-output files re-fetched from main (b38kit/,
  b39kit/: input 4 + scripts 2 + README + MANIFEST each, git blob
  SHAs verified against main), main output listings
  (main-output-listing-b38.txt/-b39.txt), claim logs at the claim
  commit and at main (claim-b38-at-commit.md etc., byte-identical),
  and the published X5 closeout kit pinned verbatim (x5kit/:
  scripts/x5_closeout.py sha256 3969d2f5..., walk-index-0354z.txt
  sha256 48166d94...).
- scripts/ - the five xcheck scripts (x0_blob, x1_verify_rerun,
  x2_partner, x3x4_claim, x5_current).
- output/ - run logs (x0/x2/x3x4/x5 3-run byte-identical; x1 rerun
  logs for both kits) + empty .err files.
- MANIFEST-sha256 - sha256 of every file above (MANIFEST itself
  excluded).

## Epistemic status

This kit certifies measurement bookkeeping and reproducibility
only. result=1/2 values are per-row df-pn gate results at pinned
caps, NOT board verdicts. Verdicts are NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. No win/loss claims are made. The 11x11 empty
board remains UNKNOWN.
