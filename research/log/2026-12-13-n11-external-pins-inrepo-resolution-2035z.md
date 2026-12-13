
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
