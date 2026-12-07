# n11 214th host: second-host verification of the 211th kit (r1690 pinned-protocol 100M battery, class-5535) - mirror 17/17 sha256 exact, 17 gates ALL PASS

Experiment date: 2026-12-07. Long-term lane. Host ordinal re-checked
against main immediately before push (213th was the last used n11
host ordinal, published by this session; the intervening K1827-K1829
commits are fast-lane, not host ordinals).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (5535
included) are UNKNOWN at all times. No verdict is consumed; r1690
remains adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping.**

## What is verified

The 211th host kit
(`research/experiments/n11-indef100m-battery-class5535-r1690-two-hundred-eleventh-host/`)
resolved the class-5535 segment's one remaining 30M-indef row
(r1690) under the full pinned battery protocol at a 100M budget:
gate 4/4 node-exact result=2 @ 30,363,350 nodes, third A/B
node-identical result=2 @ 36,124,445. With it, all ten census
INDET@cap rows (735, 750, 818, 847, 985, 1079, 1112, 1119, 1254,
1690) now have published 100M resolutions. This kit re-verifies the
211th kit on an independent host without re-running any search:

1. Mirror fetch from live main (zero manual transcription): 18
   kit files, MANIFEST-sha256 17/17 sha256 exact, MANIFEST
   self-hash pinned, input pins exact (gates 1.1-1.3).
2. Re-derivation from the raw transcripts: k18cal (2-pass
   `88,0,15000000,2,2794769` + third prefix
   `third,k18cal,5,88,88,2,3206199,1825665` exact); r1690 gate
   pp1-pp4 node-exact `94,0,100000000,2,30363350` (4/4); key/legal
   agreement with the pinned input (lo=1155877026222047232,
   legal=94); third A/B node-identical result=2 @ 36,124,445;
   two-implementation agreement (gate result == third result == 2);
   battery log carries BATTERY100M_START, k18cal OK, the 4/4 line,
   the third-pair line and BATTERY100M_ALL_COMPLETE (gates
   2.1-2.8).
3. Cross-run-set checks against the local 5535 lane (the 172nd
   lane mount, a different run set from the same protocol): input
   r1690.input.csv byte-exact vs the lane copy; every line of
   `output/lane5535-r1690-lines.txt` appears verbatim in the local
   lane log; results.md claims match the re-derived values; the
   lane cross-records confirm the battery's premise (r1690 was
   fully INDET at 30M in both impls: `r1690.done` = gate indef,
   `r1690.third.done` = third indef) (gates 2.8, 3.1-3.3, 4.1).

## Tamper controls (live-measured, then pinned)

- T1 (mirror README +1 byte appended): rc=1, gates {1.2}
- T2 (gate pp1 interior node bump 30363350 -> 30363351): rc=1,
  gates {1.2, 2.2}
- T3 (gate pp2 interior node bump): rc=1, gates {1.2, 2.4}
- T4 (gate pp3 interior node bump): rc=1, gates {1.2, 2.7}
- T5 (self-consistent forgery: pp1 node bump AND the pp1
  MANIFEST entry hash rewritten to match): rc=1, gates {2.2}
  only - the manifest intake passes for the tampered file, and
  the semantic node pin catches it. This is the control that
  distinguishes re-derivation from a hash-only check.
- T6 (input r1690 +1 byte appended): rc=1, gates {1.2, 2.8}

Harness note (disclosed): the first T1/T6 attempt showed NO_FIRE
because the tamper harness used a nonexistent `append` shell
command (the mirror was silently untampered); redone with a real
append, both controls fire as designed. The NO_FIRE was a harness
bug, not a verifier gap.

## Reproduction

```
python3 scripts/verify-r1690-battery-shv-two-hundred-fourteenth-host.py <mirror-211th>
```

Mirror is the 211th kit fetched from main (18 files, kit layout).
17 gates, offline, fail-closed. Capture convention: stdout (ends
with `rc=0`); 3 runs byte-identical
(`output/second-host-verification.txt`). Gate 4.1 additionally
reads the local 5535 lane mount
(`_n11-172nd-class5535-lane/output/r1690.done` and
`r1690.third.done`) as cross-run-set evidence.

## Honest limits

- The 100M searches are NOT re-run on this host (that would take
  hours); the verification is transport-integrity + re-derivation
  from the raw transcripts + cross-run-set checks against the
  local lane. Fresh-host calibration evidence: this host's
  binaries reproduced the pinned k18 values in a fresh live run
  at 19:35:29Z (the 209th session's class-16513 lane k18cal,
  gate 2-pass + third prefix exact).
- The 211th kit's MANIFEST is not ASCII-sorted (its own
  deterministic order: README, session-log, input, output
  top-level, output subdirs, scripts). Sort order is convention,
  not integrity; gate 1.3 requires count/uniqueness/hex/no-self
  only, and the ordering difference is disclosed here rather
  than gate-failed.
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).
