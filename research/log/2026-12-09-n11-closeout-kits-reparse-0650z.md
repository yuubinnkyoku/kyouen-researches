# n11 closeout preverify kit re-parses (14161 + 34197) - 06:50Z session log

Date: 2026-12-09. Session: third party (no lane ownership; long-term lane).
Scope: second-session re-parse of the two closeout preverify kits published
by the 06:0xZ owner session at 06:28Z:

- `n11-14161-closeout-preverify-0625z-20261209` (commit b1535833)
- `n11-34197-closeout-preverify-0625z-20261209` (commit 6da67675)
- both updated by the owner's erratum commit 7e7278e8 (06:33:46Z): the
  remaining INDEF/INDET rows were already resolved by published external
  batteries (14161 r5778 via the 247th 60M battery; 34197 r3005/r3006/
  r3024/r3029 via the 232nd/233rd/249th/248th batteries).

## What this session did

1. Fetched both kits from the GitHub API (2nd transport), pinned every
   file by sha256, and compared byte-exact against the owner's local
   staging copies on this mount: all matched (14161 README differs only
   by the appended erratum + stray marker line, see below).
2. Wrote two from-scratch re-parsers (independent implementations; the
   kits' own preverify scripts were NOT used):
   - `reparse_34197_closeout.py` -> REPARSE_OK=140 / BAD=0, 2 runs
     byte-identical.
   - `reparse_14161_closeout.py` -> REPARSE_OK=149 / BAD=0, 2 runs
     byte-identical.
3. Re-derived every substantive claim from primary materials: worklist
   pin + segment contiguity, all gate rows (4/4 pp node-exact / INDET
   runlimit), all third rows (A/B node-identical / INDEF runlimit),
   two-impl agreement, headline node values, lane-log START lines and
   LANE*_DONE, kit snapshot (byte-exact), kit hashes-manifest (all pins
   recomputed), kit SUMMARY consistency.
4. Went beyond the owner kits with cross-lane machine verification from
   partner-lane raws on this mount:
   - 34197: r3058==r1175 (162nd class-34263 lane): gate LOSS(2)
     @2,875,877 @15M 4/4 + third LOSS(2) @3,298,421 A/B clean, node-exact
     on both sides - closed dup-group candidate for the next census.
   - 14161: r5755==r1272 (12857), r5786==r5902 (14168), r5793==r2771
     (14171) all node-exact gate+third from independent drivers.
5. Machine-verified the erratum cross-references from the external
   battery raws on this mount (r3005/r3006/r3024/r3029 batteries, r5778
   247th battery incl. the honestly-disclosed starved attempt-1
   runlimit:wall). Corrected closeout states confirmed: class 34197
   56/56 decisive two-impl, class 14161 58/58 decisive two-impl; both
   two-impl OPEN sets EMPTY. Both classes are row-secured candidates for
   the next census edition (census adjudication belongs to the census
   lane).
6. Machine-determined a new cosmetic publication defect introduced by
   erratum commit 7e7278e8: both kit READMEs on main now begin with a
   stray connector download-marker line (`successfully downloaded text
   file (SHA: ...)`) concatenated onto the title. The embedded SHA
   equals the git blob SHA1 of each pre-erratum README (recomputed
   locally: 34197 `5d9c6971c614645d0200f7a36b269a927b419b45`, 14161
   `4b855bb6192a2378627e6aad582a91264c529785`), i.e. the erratum edit
   accidentally prepended the connector's fetch marker. Non-verdict
   impact; fix belongs to the kit owner (strip the marker line).
7. Cosmetic note: both kits' S6 print and README text undercount the
   hashes-manifest by one (457 vs 458 actual; 465 vs 466 actual) because
   S6 printed before the lane-log read appended the final hash.
   Display-only.

## Honest disclosures

- Same mount as the owner session (second session, not a distinct host);
  the independent value is the fresh implementation + API transport pin
  verification, per the established re-parse convention.
- The re-parse scripts consume session-local API-fetched copies
  (`api-*` files, pins in each kit's MANIFEST-sha256.txt); a third party
  re-runs them by re-fetching the kit from main.
- First reparse run had 2 checker-side bugs (missing probe-worklist.csv
  resolution in the manifest re-hash; expected-append count 5 vs 6) -
  both fixed before the recorded runs; kit-side defects found: none
  beyond the cosmetic items above.
- check.py / build.py not run (repo not fully fetched; convention
  disclosure). User's computer unreachable (scheduled task run).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (including 14161 and
34197) are UNKNOWN at all times. No verdict is consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.

## Next-session resume notes

- The 3 owner-driven lanes (14171/15601/5160, deadline 08:41Z) and the
  14170/8583 lanes (deadline 08:45Z) were live and progressing during
  this session (observed read-only; not touched).
- r2773 third-60M battery prereg published by the owner (8acce650,
  06:35:24Z) - battery launch/adjudication is chain-owner territory.
- The census 0545Z kit's integrity-run.log was still running (owner's
  deferred publication).
- Next census edition candidates observed here: class 34197 row-secured
  56/56, class 14161 row-secured 58/58, closed dup group r3058==r1175,
  plus the 3 cross-lane node-exact confirmations listed above.
