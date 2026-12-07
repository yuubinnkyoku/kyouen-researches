# n11 196th host: second-host verification of the 194th host kit (r1254 exploratory 100M battery)

Experiment date: 2026-12-07. Long-term lane. Host ordinal re-checked
against main immediately before push (the 195th host published the
audit-15 SHV kit in the same window; the 194th published the r1254
battery this kit re-verifies).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (12857
included) are UNKNOWN at all times. No verdict is consumed; r1254
remains adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.**

## What is verified

The 194th host kit
(`research/experiments/n11-indef100m-battery-class12857-r1254-one-hundred-ninety-fourth-host/`)
published the recovered raw transcripts of the exploratory 100M
battery for r1254 (key 1188950301626863648:0, legal 95), the
class-12857 segment's only fully-INDET row: gate 4/4 node-exact
result=1 @ 40,839,599 nodes, third A/B node-identical result=1 @
48,950,725 nodes, two-implementation agreement.

This kit re-verifies it on an independent host WITHOUT re-running any
search:

- mirror fetch from live main: 18/18 files git blob sha1 exact,
  MANIFEST-sha256 17/17, MANIFEST self-hash pinned (gates 0.1-1.1);
- calibration re-derivation: k18cal pp1==pp2 byte-identical, gate
  replay fields 4-8 = `88,0,15000000,2,2794769` (both passes), third
  prefix `third,k18cal,5,88,88,2,3206199,1825665` exact, keys == the
  calibration input (gates 2.1-2.4);
- gate re-derivation: 4 well-formed transcripts, node-exact
  `95,0,100000000,1,40839599` on all four passes, wallS
  197/181/188/186 distinct and excluded, keys == row input, resolution
  below budget (not runlimit) (gates 3.1-3.5);
- third re-derivation: A/B node-identical on fields 1-8,10- (wallS
  317.18/323.87 excluded), result=1 @ 48,950,725 nodes, status clean
  + quads/ttOverwrites/memoPower pins (gates 4.1-4.4);
- two-impl agreement on the result, node counts differ across
  implementations as expected (gates 5.1-5.2);
- upstream consistency vs the 193rd host kit (live main): the quoted
  lane-log INDET lines (12:09:23/12:11:31/12:15:55/12:18:12Z) match
  the published 12857 lane log; the 193rd results CSV row
  `1254,...,30000000,0,30000000,None,...` (gate-indef-30m) and the
  30M raw replays (`replay,0,5,95,0,30000000,0,30000000` gate,
  `third,1254,5,95,95,0,30000001` third, runlimit:cap) confirm the
  battery's premise and that the pinned 30M records are unchanged
  (gate 6.1; session-level live re-fetch recorded in the log);
- battery-log consistency: 3 START lines (the env-reset incident
  record), k18cal OK line, gate/third lines matching the raw
  transcripts, BATTERY100M_DONE terminal (gates 7.1-7.5);
- results.md and README claims == re-derived values (gates 8.1-8.3,
  9.2); battery100m.sh static pins (row constants, k18cal
  expectations, resume guards) (gate 9.1);
- own-kit MANIFEST intake (gate 10.1).

## Tamper controls (live-measured, then pinned)

- T1 (mirror README 1-byte append): rc=1, gates {0.2, 1.1}
- T2 (gate pp1 nodes 40839599->40839600): rc=1, gates {0.2, 1.1, 3.2, 3.5}
- T3 (third A nodes 48950725->48950726): rc=1, gates {0.2, 1.1, 4.1, 4.2}
- T4 (input key_lo 1188950301626863648->...649): rc=1, gates {0.2, 1.1, 3.4}
- T5 (driver copy with mutated GATE_FIELDS pin, fail-closed): rc=1, gate {3.2}

## Reproduction

```
python3 scripts/verify-194kit-shv-one-hundred-ninety-sixth-host.py <mirror-194>
```

The mirror is the 194th kit fetched from main (18 files, layout as
published). Capture convention: stdout + a trailing `rc=0` line
(`output/second-host-verification.txt`); 3 runs byte-identical.

## Honest limits

- This host ran no search; all numbers are re-derived from the
  published raw transcripts, whose integrity is anchored by the git
  blob pins of the 194th kit's own commit (40730291).
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).
