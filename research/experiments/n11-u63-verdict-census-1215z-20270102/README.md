# n11-u63-verdict-census-1215z-20270102

Updated snapshot of the u63-band battery-campaign verdict census
(extends n11-u63-verdict-census-0445z-20270102), refreshing the two
audit sources that moved since the 0445z snapshot:

- 12166: ck40 audit (59) -> post-takeover10 completion audit
  `audit-complete-takeover10-1211z.log` (63/63 COMPLETE, fetched
  byte-exact from the completion commit 8343496c; this closes the
  battery the 1130z takeover10 lane completed).
- 14711: takeover7 audit (24) -> ck23 audit `audit-ck23-1205z.log`
  (32 done, fetched byte-exact; the 1100z takeover8 drive is active).

The other 19 battery audit logs verified sha256-identical to the
0445z kit MANIFEST entries (19/19 OK).

Result (kit `research/experiments/n11-u63-verdict-census-1215z-20270102/`):

- 441 unique kids / 447 measurements across 21 batteries (was
  408/414). +33 measurements: 12166 +25 completion-wave keys (38 ->
  63), 14711 +8 (24 -> 32), all LOSS(2).
- Row-stability: every previously present audit row reappears
  byte-identical in the refreshed logs (12166 59/59 old rows present,
  14711 24/24 old rows present; additions only, zero verdict-row
  modifications).
- Duplicate-measured kids: 6 (unchanged set), all CONCORDANT and
  NODE-EXACT. 349728 (12166+14711) is now a completed-battery
  cross-check, node-exact 9,715,371 on both sides.
- **WIN/LOSS conflicts: 0. CENSUS CLEAN** (fail-closed script, exit
  0; deterministic rerun byte-identical).
- LOSS(2)-only: 426. WIN(1) candidates: 15 (unchanged list), all
  adjudication-pending. Tripwire record 33003:944703 unchanged, not
  counted.
- Per-battery: 12016 63, 12243 63, 30645 63, 31764 63, **12166 63
  (FIFTH battery COMPLETE)**, 23769 44, 14711 32, and 14 more
  batteries at 1-7 done.
- Milestone: FIVE of 21 batteries now COMPLETE 63/63; every row in
  the five completed batteries is LOSS(2) except 31764's single
  925556 WIN(1) candidate row (adjudication pending, unchanged).

Campaign note: the census cross-checks the merging discipline (no
WIN/LOSS conflict across any pair of batteries after 447
measurements). This is NOT an adjudication. 11x11 empty board
UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right.
