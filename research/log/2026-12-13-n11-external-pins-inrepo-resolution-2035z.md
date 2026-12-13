
## Addendum 6 (21:35Z): 4725 frozen-state raw-level audit kit
(FROZEN4725_OK=706 BAD=0, two runs byte-identical)

The 4725 lane's mount snapshot froze at 14:17Z (r2347 mid-gate) and the
lane deadline (16:24:22Z) passed with no completion kit published. After
the r2341 side-escalation closure (addendum 5 / commit 860aecbb), this
session audited the entire frozen state read-only with a from-scratch
parser (kit n11-4725-frozen-state-rawlevel-audit-2135z-20261213):

1. 15 done rows r2332-r2346: gate 4-pass batteries node-exact at every
   cap (30M escalations for 6 rows, 15M-prefix INDET verified), third
   A/B pairs node-identical (wallS excluded) with 15M runlimit prefixes
   for the 6 escalated thirds, .done/.third.done markers, two-impl
   agreement 13/13, facts/input/key/legal consistency. Frozen verdicts:
   WIN-form 4, LOSS-form 9, INDET 2 (r2340/r2341 - both side-resolved
   off-lane by the watcher esc and the addendum-5 re-execution).
2. k18cal == standard pin; lane log per-row consistency; r2340/r2341
   lane30m raws + inputs re-hash 26/26 == the published watcher-kit
   MANIFEST pins (mount snapshot == publication).
3. r2347 partial state documented (pp1 complete, no .done).
4. The stale 13:29Z consolidate artifacts (12-row CSV +
   verify-report with the r2343 mid-measurement BAD) machine-reconciled
   against the frozen state: snapshot artifact, not a lane defect.
   Dupkey notes (r2377==r363 backward, r2380==r7038 forward) carried
   as pending-row observations.

Result: FROZEN4725_OK=706 FROZEN4725_BAD=0, exit 0, two runs
byte-identical. Five parser-side false BADs during development (regex
greediness, INDEF marker form, k18cal row id, CSV None conventions,
str/int compare); zero lane-data defects.

11x11 empty board UNKNOWN (unchanged). Read-only audit: no verdict
consumed, no WIN/LOSS adjudication, no lane writes. check.py/build.py
not run (no repo checkout, scheduled-task convention).

## Addendum 7 (21:20Z): 4137 frozen-state raw-level audit kit

The 174th class-4137 lane (rows 2276-2331) is likewise unreachable;
mount frozen at 14:28Z (r2312 mid-third, 30M escalation pending), and
its extended deadline (21:04Z) passed unpublished. The 4725 audit
parser was adapted to this lane's conventions (watcher-1002z pins,
0829z quarantine, r2280 triple-START, r2312 partial) and the whole
frozen state audited read-only (kit
n11-4137-frozen-state-rawlevel-audit-2120z-20261213):

1. 36 done rows r2276-r2311: gate 4-pass node-exact at every cap (13
   rows escalated to 30M, 15M prefixes INDET), third pairs
   node-identical 29/29 (20 at 15M, 9 at 30M), .done/.third.done
   markers (INDEF forms for 4 gate-indef + 7 third-indef rows),
   two-impl agreement 29/29. Frozen verdicts: WIN-form 9, LOSS-form
   23, gate INDEF 4 (r2281/r2288/r2301/r2302).
2. k18cal == standard pin; lane log per-row consistency incl. the
   r2280 triple-START (doublewrite restarts, all key/legal identical);
   r2288/r2289 cross-pins 22/22 == watcher-kit MANIFEST; quarantine
   artifact headers-only; r2312 partial documented (gate done @15M,
   third 15M runlimit, no .third.done).
3. Off-lane context: r2280/r2281/r2288/r2289 already side-resolved by
   published kits; r2292/r2301/r2302 remain open esc triggers.

Result: FROZEN4137_OK=1544 FROZEN4137_BAD=0, exit 0, two runs
byte-identical.

11x11 empty board UNKNOWN (unchanged). Read-only audit: no verdict
consumed, no WIN/LOSS adjudication, no lane writes. check.py/build.py
not run (no repo checkout, scheduled-task convention).
