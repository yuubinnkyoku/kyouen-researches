# n11 235th host kit independent second-host re-parse: ALL PASS (33/33 sha pins byte-exact, r985 + r1009 indef-100M verdicts re-derived, class-25835 lane records cross-checked from mount raws, REPARSE_BAD=0)

Experiment date: 2026-12-08 (~17:35Z long-term-lane session; same
session as the 221st kit re-parse 00dc5e28, the 234th kit re-parse
5787b680, the 231st extended re-parse 596e06a8, the
25835/16008/34912 reclaim 62bed4cb, the 233rd kit re-parse
f448cf24, the 232nd kit re-parse a06a439f, and the 34912
in-flight preverify 28e0081f). Subject:
`research/experiments/n11-indef100m-batteries-r985-r1009-two-hundred-thirty-fifth-host/`
(published 17:19:26Z, commit 9a083773, by a parallel session;
r985 + r1009 indef-100M pinned batteries resolving BOTH
class-25835 gate-indef-30m rows). Re-parser identity: the
class-25835 lane owner session of this same timestamp window -
r985 and r1009 are rows of this session's own lane, so the lane
cross-check below is first-hand, not transitive. No host ordinal
claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (25835
included) UNKNOWN at all times. No verdict is consumed; both rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping.**

## What was done (all machine-checked on this second host,
independent of the kit's own verify-indef100m-235th.py)

1. **Fetch-back**: all 34 files (33 pinned kit files +
   MANIFEST-sha256) fetched from main via resource-text
   extraction; sha256 computed by a pure-TypeScript
   implementation (empty/abc self-test vectors PASS before use);
   pin verify **33/33 byte-exact**; `input/k18.input.csv` =
   fleet k18 pin `40a6aa78...b2629`. Note: the GitHub directory
   listing API omitted `output/r985.third.done`; a direct fetch
   confirms the file exists, is pinned, and verifies - a listing
   artifact, not a repo defect.
2. **Verdict re-derivation from the kit raw transcripts**: r985
   gate 4/4 node-exact **result=1 @33,210,132 @100M** and third
   A/B pair node-identical **result=1 @39,762,602 clean**;
   r1009 gate 4/4 node-exact **result=1 @31,555,497 @100M**
   (first 100M resolution) and third A/B pair node-identical
   **result=1 @37,256,800 clean**; all .done/.third.done markers
   consistent; k18cal calibration node-exact in both batteries;
   battery logs honestly record the dead-host resume (15:48:44
   pid 1289/1288 -> 15:52:10 pid 196/195).
3. **Cross-check vs knowledge-mount class-25835 lane records**
   (first-hand, this session's lane): both rows' lane-side 30M
   records are gate-indef (`0 30000000 30000000 indef`, third
   `0 30000001 30000000 indef`), confirming the kit's premise;
   lane log START keys/legal match the kit input CSVs exactly;
   the 12-07 EXPLORATORY r985 100M node counts (gate
   `[91,0,100000000,1,33210132]`, thirdx `[1,39762602]`) are
   reproduced node-exactly by the pinned battery, which also
   resolves the bc65310c r985 BAD flag as no-conflict;
   two-implementation agreement (gate 1 == third 1) on both
   rows.

With this re-parse, both class-25835 gate-indef-30m rows (r985,
r1009) have second-host confirmation of their 100M resolutions
from the published artifact. For the 25835 closeout (this
session's obligation), the external-resolution citation set is
now: r989 -> 221st kit (pre-verified by the 221st re-parse
00dc5e28), r985/r1009 -> 235th kit (this re-parse).

REPARSE_BAD=0. check.py / build.py not run (no repo checkout in
sandbox; n11-lane convention). No knowledge item created or
changed.
