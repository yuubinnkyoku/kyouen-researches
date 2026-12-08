# n11 221st host kit independent second-host re-parse: ALL PASS (19/19 sha pins byte-exact, 3/3 third-60M pairs node-identical re-derived, lane gate records cross-checked from mount raws, REPARSE_BAD=0)

Experiment date: 2026-12-08 (~17:30-17:40Z long-term-lane session;
same session as the 231st extended re-parse 596e06a8, the
25835/16008/34912 reclaim 62bed4cb, the 233rd kit re-parse
f448cf24, the 232nd kit re-parse a06a439f, and the 34912
in-flight preverify 28e0081f). Subject:
`research/experiments/n11-third60m-battery-r989-r1814-r2026-two-hundred-twenty-first-host/`
(published ~12:00Z, commit 9a700df3; third-60M battery closing the
corroboration gaps of r989 (class 25835), r1814 (class 11641) and
r2026 (class 22637)). No host ordinal claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (25835,
11641, 22637 included) UNKNOWN at all times. No verdict is
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping.**

## What was done (all machine-checked, independent of the kit's
own verify-third60m-221st.py)

1. **Fetch-back**: all 20 files (19 kit files + MANIFEST-sha256)
   fetched from main via resource-text extraction; sha256 pin
   verify **19/19 byte-exact**; `scripts/third_impl.js` re-hashed
   = fleet pin `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`.
2. **Verdict re-derivation from the kit raw transcripts**: all
   three A/B pairs node-identical on every field except wall_s,
   all **result=1 (WIN), status clean, within the 60M budget**:
   r989 @31,602,512; r1814 @33,084,666; r2026 @34,311,625.
   third-60m-summary.txt consistent with all six raw sides; .err
   sidecars benign.
3. **Cross-check vs knowledge-mount lane gate records** (not the
   kit README): r989 gate `1 26328003 30000000` (25835 lane),
   r1814 gate `1 27612566 30000000` (11641 lane; the gate node
   count 27,612,566 independently matches the 229th-kit erratum's
   corrected max-decisive attribution), r2026 gate
   `1 29074428 30000000` (22637 lane) — full two-implementation
   agreement (gate result == third result) on all three rows.
   Worklist keys/legal match the battery transcripts exactly.

This re-parse also directly pre-verifies the r989 external-resolution
obligation that the 25835 closeout (this session's lane) must
disclose and pin-verify: the battery's r989 values (WIN @31,602,512
@60M, pair-identical) are now independently confirmed from the
published kit artifact.

REPARSE_BAD=0. check.py / build.py not run (no repo checkout in
sandbox; n11-lane convention). No knowledge item created or
changed.
