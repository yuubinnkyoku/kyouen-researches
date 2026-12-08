# n11 233rd host kit independent second-host re-parse: ALL PASS (11/11 sha pins byte-exact, third-60M A/B pair node-identical re-derived, lane-side gate record cross-checked from mount raws, REPARSE_BAD=0)

Experiment date: 2026-12-08 (~17:00-17:10Z long-term-lane session,
the same session that published the 231st extended re-parse
596e06a8 and the 25835/16008/34912 reclaim 62bed4cb).
Subject: `research/experiments/n11-third60m-battery-r3006-two-hundred-thirty-third-host/`
(published 16:54:30Z, commit ae72149e; r3006 third-60M battery
closing the gate-only WIN corroboration gap found by the preverify
kit 32d87ccf). No host ordinal is claimed (re-parse kits do not
take ordinals).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (34197
included) UNKNOWN at all times. No verdict is consumed; the row
remains adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping.**

## What was done (all machine-checked, independent of the kit's
own verify-third60m-233rd.py)

1. **Fetch-back**: all 12 files (11 kit files + MANIFEST-sha256)
   fetched from main via get_file_contents resource-text
   extraction; sha256 pin verify **11/11 byte-exact**;
   `scripts/third_impl.js` re-hashed = fleet pin
   `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`.
2. **Verdict re-derivation from the kit raw transcripts**:
   - third A `third,3006,5,89,89,1,30500189,15850951,412.02,...`
     and third B identical on every field except wall_s
     (412.02 / 407.80) — **A/B pair node-identical PASS**.
   - Verdict: **result=1 (WIN) @30,500,189 nodes @60M cap, status
     clean** — resolves within budget, matching the README table.
   - third-60m-summary.txt consistent with both raw sides;
     .err sidecars benign (UNDICI experimental warning only).
3. **Cross-check vs knowledge-mount primary sources** (not the kit
   README):
   - probe worklist r3006: key 1153484455634010113:67108864, legal
     89, serving_class 34197 — matches the battery facts.
   - class-34197 lane `r3006.done` = `1 25812344 30000000` (gate
     result=1 @25,812,344 @30M) — matches the README reference.
   - lane gate 30M pp1-pp4 re-parsed: 4/4 node-exact result=1
     @25,812,344 (wall_s excluded); 15M pp1-pp4: 4/4 INDET —
     the escalation trigger is genuine.
   - lane `r3006.third.done` = `0 30000001 30000000 indef` and
     `r3006.third.A.30000000` ends `runlimit:cap` @30,000,001 —
     the corroborated gap is genuine (budget insufficiency, not
     a verdict conflict).
   - Two-implementation agreement: gate result=1 (lane @30M) +
     third result=1 (battery @60M) — complete agreement; the
     preverify kit's open corroboration-gap set for the measured
     34197 segment is empty again.

REPARSE_BAD=0. The 233rd kit is independently verified end-to-end
by a second host: transport integrity, sha pins (including the
engine fleet pin), verdict re-derivation, and consistency with
the lane-side primary records.

check.py / build.py not run (no repo checkout in sandbox; n11-lane
convention). No knowledge item created or changed.
