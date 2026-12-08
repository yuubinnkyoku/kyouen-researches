# n11 234th host kit independent second-host re-parse: ALL PASS (11/11 sha pins byte-exact, r1564 third-60M pair node-identical re-derived, class-15453 lane gate records cross-checked from mount raws, REPARSE_BAD=0)

Experiment date: 2026-12-08 (~17:20Z long-term-lane session; same
session as the 221st kit re-parse 00dc5e28, the 231st extended
re-parse 596e06a8, the 25835/16008/34912 reclaim 62bed4cb, the
233rd kit re-parse f448cf24, the 232nd kit re-parse a06a439f, and
the 34912 in-flight preverify 28e0081f). Subject:
`research/experiments/n11-third60m-battery-r1564-two-hundred-thirty-fourth-host/`
(published 17:14:39Z, commit 50e457ef, by the parallel 15453-lane
session; r1564 third-60M escalation battery closing the
class-15453 segment's one gate-only WIN corroboration gap). No
host ordinal claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (15453
included) UNKNOWN at all times. No verdict is consumed; the row
remains adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping.**

## What was done (all machine-checked on this second host,
independent of the kit's own verify-third60m-234th.py)

1. **Fetch-back**: all 12 files (11 pinned kit files +
   MANIFEST-sha256) fetched from main via resource-text
   extraction; sha256 computed by a pure-TypeScript
   implementation (self-tested against the empty/abc vectors
   before use); pin verify **11/11 byte-exact** (the manifest
   does not self-pin, by design); `scripts/third_impl.js`
   re-hashed = fleet pin
   `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`.
2. **Verdict re-derivation from the kit raw transcripts**: the
   A/B pair is node-identical on every field except wall_s
   (454.62 A / 468.59 B); **result=1 (WIN), 31,268,647 nodes,
   status clean, within the 60M budget**;
   third-60m-summary.txt consistent with both raw sides; .err
   sidecars benign (UNDICI experimental warning only);
   third60m.log START 16:57:44 -> A done 17:05:20 -> B done
   17:13:10 -> DONE.
3. **Cross-check vs knowledge-mount class-15453 lane records**
   (not the kit README): `r1564.done` gate record
   `1 26023001 30000000` -> full two-implementation agreement
   (gate result 1 == third result 1); `r1564.third.done`
   `0 30000001 30000000 indef` confirms the kit's premise (the
   lane's third run hit the 30M runlimit: budget insufficiency,
   not a verdict conflict); lane log START 07:51:35
   `key=5764888998010945792:16777216 legal=93` matches the kit
   facts; the lane's own third/third_impl.js re-hashed = the
   same fleet pin.

With this re-parse, the class-15453 segment's r1564 corroboration
gap closure is independently confirmed from the published
artifact by a second host.

REPARSE_BAD=0. check.py / build.py not run (no repo checkout in
sandbox; n11-lane convention). No knowledge item created or
changed.
