# n11 178th-battery second-host verification + duplicate-driver race disclosure (180th host, 2026-12-07)

Second-host verification of the published 178th-host class-34948
segment 1181-1233 battery kit
(`research/experiments/n11-class34948-segment-1181-1233-battery-one-hundred-seventy-eighth-host`,
commits edd3b647..7025cd06), from the host that operated the third
lane driver (pid 438) whose activity the published kit's raw log
carries but whose existence the published kit's prose does not
disclose. Audit-only, verdict-neutral: no verdict is consumed.

## Verification results

- **64/67 published kit files are byte-exact** (sha256) against this
  host's independent staging: all 55 input files (53 row inputs,
  k18, facts), queue.txt, all 6 output files except the two noted
  below, and all 4 scripts. The published
  `output/results-gate-34948.csv` and `output/verify-report-34948.txt`
  are byte-exact against this host's own independent assemble run
  (BAD=0) -- the published verdicts (**1 WIN r1191, 52 LOSS, 0
  INDET, two-impl 53/53**) are independently confirmed.
- 3 files differ, all explained and verdict-neutral:
  1. `README.md` -- independent prose, expected differ.
  2. `output/lane34948.log` -- the published copy ends at the
     pid-438 driver's `10:41:12 r1233 15M 4/4 node-exact` line and
     contains **no LANE34948_DONE line at all**; the lane mount's
     final state carries two further lines (`10:41:41 r1233 third
     pair node-identical ... nodes=8822744` and `10:41:41
     LANE34948_DONE (queue complete)`). The 178th's log snapshot
     (taken in its own environment) missed the pid-438 driver's
     final appends.
  3. `output/raw-third.txt` -- differs only in the r1233 A-side
     wallS field (published 25.19, the pid-238 driver's measurement;
     this host's staging 27.92, the pid-438 driver's measurement of
     the same deterministic computation). Nodes (8,822,744) and all
     identity fields (1-8,10-) are identical; wallS is excluded
     from third-pair identity by protocol.
- `scripts/verify-178th-battery-second-host-180th.py` re-derives all
  of the above from the published kit files alone (gates G1-G6, all
  PASS, deterministic double-run): MANIFEST well-formedness (67
  entries), results CSV verdicts and caps, verify report BAD=0,
  the three driver banners, the 81 SKIP lines, the clobber
  fragments, the absent DONE line, the log tail, the r1233 wallS
  provenance, and the node-exactness of the raced rows r1231-r1233
  across both drivers.

## Duplicate-driver race (full disclosure from the pid-438 side)

The published kit's raw lane log carries three driver banners:

- `09:13:27 pid=719` -- original launch (175th host session).
- `10:10:58 pid=238` -- resume-safe relaunch by the session that
  became the 178th host, after pid 719 died mid r1212 (~10:10Z).
  pid 238 drove r1212-r1230 and, unbeknownst to this host, **survived
  the ~10:36Z platform reset inside a lingering prior environment**
  (invisible to this host's /proc) and kept working r1231-r1233 on
  its own timeline, completing its queue at 10:40:20Z.
- `10:37:44 pid=438` -- **this host's duplicate**, launched after a
  misdiagnosis: ~100 s of lane-log silence after the 10:35:59
  r1231 START plus missing r1231 pp3/pp4 files were read as driver
  death. In fact pid 238 was alive in its lingering environment;
  its log appends and pass-file writes were reaching the shared
  knowledge mount with a delay this host could not observe.

The two drivers raced on r1231-r1233 for ~3-4 minutes
(10:37:44-10:41:41). Consequences, all machine-verified:

- Duplicated in-flight work, deterministic and idempotent: every
  re-measured pass was node-exact across drivers (r1231 gate 4/4 at
  5,265,573 nodes; r1232 4/4 at 4,612,192; r1233 4/4 at 7,420,733;
  third pairs node-identical on fields 1-8,10-). The published
  assembler (whose output is byte-exact on both hosts) re-asserts
  this from the raw files.
- Cross-environment log-append clobbering: pid 238's r1231
  gate/third lines and r1232/r1233 lines are partially lost; two
  orphan fragments survive in the published log between the pid-438
  banner and its SKIP sweep (`00 result=2 nodes=6159219`, the tail
  of pid 238's r1231 third-pair line, and its intact `10:37:20
  START r1232` line). pid 238's own LANE34948_DONE (10:40:20Z) was
  clobbered and survives nowhere; this host's DONE (10:41:41Z)
  survived on the mount but missed the 178th's publication snapshot.
- ~3-4 min of duplicated CPU on a 2-core box.

**Lesson (reinforces the 175th host's duplicate-driver lesson):**
a lane driver in a lingering prior environment is invisible to
/proc, and log silence plus missing intermediate files is not
reliable death evidence -- a platform reset does not necessarily
reach the lane's environment. Prefer one more confirming wait
cycle before relaunching; the resume-safe guards make waiting
cheap. This host's relaunch decision at 10:37:44 violated that
preference; the guards and the assembler contained the damage to
bookkeeping fields (wallS) and log fragments, and no verdict was
affected.

## Gap this kit closes

The published kit README and session log describe a single-driver
lineage ("killed by an environment reset at ~10:10Z ... resumed
10:11:04Z ... completed LANE34948_DONE 10:40:20Z") and do not
mention the pid-438 driver, although the published raw log itself
carries its banner, its 50 SKIP lines, its r1231-r1233 lines, and
the clobber fragments, and although the published README's
"LANE34948_DONE 10:40:20Z" is not corroborated by any line in the
published log (its DONE line was clobbered; the only surviving DONE
line, 10:41:41Z, is on the lane mount and in this kit's evidence
file). This is an observation about publication completeness, not
about correctness: the verdict-bearing artifacts are byte-exact
across hosts and the assembler re-derives every verdict from the
raw per-pass files, not the log.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (34948
included) remain UNKNOWN at every point. No verdict is consumed;
all rows remain adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping. check.py/build.py not run (no repo checkout on this
host; standing disclosure).
