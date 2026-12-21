# n11 pin-horizon b37+b40 third-party xcheck kit (+ b41 second-chain corroboration) — 0419z session, 2026-12-16

Third-party cross-verification of the last three un-xchecked
pin-horizon forward-side kits, by a session that took no part in
creating any of them:

- **b37** (`n11-pinhorizon37-crosscap-0321z-20261216`, published
  c8508521/af5df2c0 by the 0329z session; original claim 00593845 by
  the 0253z continuation, reclaim claim 8c5987ae by 0329z). This kit
  is the primary third-party xcheck of b37: the parallel 0329z-cont
  session ran its own independent b37 xcheck but, seeing this
  combined kit in flight, published its results as a corroboration
  log only
  (`research/log/2026-12-16-n11-pinhz-b37-xcheck-corroboration-0450z.md`,
  commit 4c85e72, X0 27 + X1 237 + X2 49 + X3/X4 20 + X5 26, BAD=0).
  The two implementations agree on every layer.
- **b40** (`n11-pinhorizon40-crosscap-0338z-20261216`, published
  1a1c72b9/5740e291 by the 0329z session, claim 07a523ff). This kit
  is the first and only third-party xcheck of b40.
- **b41** (`n11-pinhorizon41-indefesc-0350z-20261216`, published
  4319ab40/e1648475 by the 0315z continuation, claim 715c1da2). A
  full b41 xcheck kit was published by the parallel session at
  04:20Z (4f87eb1/54258fa/6214b1c), so per the K2426 precedent this
  kit does NOT duplicate it: the b41 layers below are the
  independent second-chain corroboration (X1 PINHZ41_OK checks=71
  BAD=0 x3 byte-identical, same count and verdict as the published
  kit; X2/X3/X4/X5 re-derived here with an independent
  implementation, all BAD=0, no discrepancy known).

## Layer results (all BAD=0, all scripts 3-run byte-identical, stderr empty)

- **X0** (bank vs main, git blob SHA + size): b37 27 + b40 27 + b41
  26 = 80 output files, `X0BLOB374041_OK files=80 BAD=0`. The three
  banks on the knowledge mount are byte-identical to the kit output
  listings on main (fetched fresh this session, listings pinned in
  `evidence/main-listings.json`). Kit non-output files re-fetched
  from main: 23/23 git blob SHA identical at fetch.
- **X1** (published verifiers, independent staging): staged from
  bank output + main non-output only, then each published verifier
  run 3x: `PINHZ37_OK checks=79 BAD=0`, `PINHZ40_OK checks=77
  BAD=0`, `PINHZ41_OK checks=71 BAD=0`, rc=0, stderr empty,
  byte-identical triple runs.
- **X2** (independent re-implementation, NOT the published
  verifiers): `X2PARTNER374041_OK checks=166 BAD=0`. Partner ledgers
  re-read from lane raws (r1632 = `_n11-171st-class16008-lane`,
  r1033 = `_n11-160th-class30565-lane`, r1768 =
  `_n11-173rd-class6040-lane`, r2026 = `_n11-210th-class22637-lane`);
  far-vs-partner gate 4-pass node-exact on replay fields 4-8; third
  A/B pairs node-identical (fields 1-8,10-, wallS excluded) and
  far-vs-partner node-exact (fields 3-8,10-, rowid + wallS
  excluded); done/third.done/fields4-8 files consistent; keys,
  legal, stones vs the pinned worklist; input.csv printf form;
  worklist lines verbatim; UNSTAGED serving classes (32729, 19752,
  31584, 31328, 22309: no lane dir); b37 split-origin shape
  (original pp1/pp2 == reclaim pp3/pp4 node-exact, measure.log
  resume shape counted from the actual lines: START r43784 x2, SKIP
  x1, PINHZ37_START x1, PINHZ37R_START x1, append-only); b41
  escalation (partner lane thirds INDEF at both caps with
  runlimit:cap, escalated third @40M pair-identical result=1
  nodes=34,311,625 clean, far r30015 both gate batteries
  node-for-node == partner (15M INDET `90,0,15000000,0,15000000`,
  30M `90,0,30000000,1,29074428`), far third pair == partner
  escalated third, cross-impl verdict agreement third=1 == gate=1,
  third/host ratio 1.180 inside the predicted band).
- **X3/X4** (claims, pins, selection): `X3X4CLAIM374041_OK
  checks=40 BAD=0`. All four claim docs byte-identical between main
  and their claim commit (re-fetched at 00593845, 8c5987ae, 07a523ff,
  715c1da2 with get_commit, committer dates 03:21:13Z / 03:43:59Z /
  03:37:23Z / 03:51:47Z). Claim-before-measure holds for all four
  orderings (original, reclaim, b40, b41). Driver sha256 pins
  re-verified (b37 29b6155a..., b40 38b8579d..., b41 b2f08caf...).
  Fleet pins re-hashed from the 160th lane copies (host_bin
  36542394..., third_impl.js 08ea958f...). Pinned worklist sha256
  202992f5... with the 154th lane copy identical. Group membership
  re-derived from the worklist by string key: r1632/r1033/r2026
  groups exactly-2-member, r740/r1749/r1768 groups 3-member; the
  b37 selection was exactly the two remaining exactly-2-member
  groups, cheapest-first order (r1632 14,248,170 then r1033
  14,413,212, both < r1749 14,876,707 < r1768 14,993,767);
  claim ordering b37 03:21:13 < b38 03:21:49 < b39 03:33:10 < b40
  03:37:23 with b40 the last remaining cross-cap group; the b41
  claim discloses the 40M/60M third-cap ladder as outside the pinned
  protocol and defers r634 to the 185th class-14102 lane (r3338 in
  queue, key identical to the r634 group).
- **X5** (current open set, fresh walk): `X5CURRENT374041_OK
  checks=34 BAD=0`. Whole-mount walk at 2026-12-16T04:34:03Z
  (`walk-index-0419z.txt`, 6,576 marker lines = std 3,381 + third
  3,177 + esc 13 + variant 5, this kit's own session directory
  excluded). The +14 delta vs the 03:54:04Z closeout walk is fully
  accounted: b41 bank +3 (r30015.done, r30015.third.done,
  r2026.third.esc.done) + 185th class-14102 lane in-flight +11
  (r3284-r3289.done, r3284-r3288.third.done). Open set == 1 group /
  1 far row only (r634 group, far r3338, gate-only); qualifying
  same-cap == 0; the r2026==r30015 group is CLOSED (both members
  done); all 8 cross-cap partners and all 11 cross-cap far rows
  marked; r3338 still open with the 185th lane running (launched
  04:10:00Z by the 0315z continuation, claim 282feb1b, not touched
  by this session).

## Check totals

X0 80 + X1 227 (79+77+71) + X2 166 + X3/X4 40 + X5 34 = 547 checks,
BAD=0. All five xcheck scripts 3-run byte-identical, stderr empty.

## Contents

- `evidence/` — kit non-output files re-fetched from main (b37kit
  8, b40kit 8, b41kit 7, all git blob SHA verified at fetch), claim
  docs at main and at their claim commit (4 + 4), fresh main output
  listings (`main-listings.json`), and the published X5 closeout
  kit pinned verbatim (`x5kit/`, x5_closeout.py sha256 3969d2f5...).
- `output/` — X1 verifier rerun logs (3 batches x 3 runs), X2, X3/X4
  and X5 run logs (3 runs each), all byte-identical within their
  group, stderr files all 0 bytes.
- `scripts/` — `x2_partner_reimpl.py`, `x3x4_claim.py`,
  `x5_current.py` (independent implementations; no kit verifier code
  reused).
- `walk-index-0419z.txt` — the 04:34:03Z whole-mount marker walk.
- `MANIFEST-sha256` — sha256 of every kit file (MANIFEST excluded).

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
No win/loss claims are made. The 11x11 empty board remains UNKNOWN.
check.py/build.py not run (no repo checkout; customary disclosure).
User PC unreachable (scheduled task run).
