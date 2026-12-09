# 2026-12-09 n11 ranks 3-5 verifier: independent confirmation + SHV addendum (2015z)

Session: long-lane scheduled run, ~19:45-20:15Z. Mount unreachable
(scheduled task); repo-side work only via the GitHub connector. Kit:
`research/experiments/n11-ranks35-verifier-shv-addendum-2015z-20261209/`
(this commit).

## Parallel-run disclosure (read first)

At recon time main was `6fd2caca`; at publication time two parallel commits
had landed: `e40c76df` (19:49:58Z, the 1950z ranks 3-5 fixture second-host
re-execution kit by the parallel hourly session -- same core results as
this session's re-execution, via a different zero-transcription staging
method) and `bb302536` (19:55:32Z, the 1016 stage-1 census independent
re-derivation kit). Per the standing protocol this publication is scoped to
the NEW items only; the re-execution results themselves are already
published there and are NOT duplicated. Cross-method agreement (manual
transcription + pin gate vs jq extraction; same 6/6 byte-identical
outputs) is a free reproduction.

## What this session did

1. **Independent second-host re-execution (confirmation)**: staged the
   1650z kit's 6 files from main `6fd2caca`, sha256 pin gate on every file
   -- the gate caught a real 1-byte transcription defect BEFORE execution
   (trailing space on line 260 of the verifier; 19935 vs 19934 bytes;
   localized per-line; fixed; re-pinned). Rebuilt the fixtures
   deterministically (all 6 fixture pins match the published
   fixture-pins.txt) and re-ran all three fixture logic tests x2 at the
   authoring path: E35 `OK=584 BAD=0`, G35 `OK=590 BAD=0`, H35 `OK=562
   BAD=11` (all five planted corruptions detected), three full run cycles,
   all six outputs byte-identical to the published blobs (e69ae574 /
   39a31bf6 / c3dc056f). Same values as the 1950z kit.
2. **FINDING A1 (comment-only, functionally inert)**:
   `run_all_r35.sh`'s header comment states the P9/P10 sed expectations as
   "94/90 rows/keys in the E35/G35 fixtures; 93/89 in H35"; the actual
   values are **96/90** and **95/90** (correctly recorded in
   fixture-pins.txt; the sed computes them at run time, and the
   byte-identical reproduction proves inertness). Recorded for the chain
   owner; no verdict impact.
3. **Alternate-staging-path control**: a full rebuild+run at a different
   path differs from the canonical outputs only in the two lines that
   embed the path (`== lane:`, S6 `found in ... .log`); all
   PASS/FAIL/STATE/SUMMARY lines are path-independent
   (`output/alt-path-diff.txt` in the kit). This removes the
   reproduce-the-authoring-path constraint from future re-executions:
   a path-normalized comparison suffices.
4. **Re-runnable verifier** `verify/shv_r35.sh`: staged-pin check +
   deterministic rebuild + re-run x2 + byte/pin comparison with an explicit
   `MATCH(path-lines-only)` verdict for arbitrary workdirs. Logic-tested
   in-session at an alternate workdir: `SHV_R35_BAD=0`, 6/6
   MATCH(path-lines-only). Usable by the mount session or any third host
   before the 9001/11426/11779 closeouts.

## Epistemic state

No verdict consumed; WIN/LOSS adjudication chain-owner only; nodes are
df-pn bookkeeping. 9001 lane reportedly running under the mount session
(per the 1950z kit; deadline 23:00Z) -- not observed from here. **11x11
empty board: UNKNOWN.** check.py/build.py not run (no repo checkout;
standing convention disclosure).

## Next resume points

- mount session: 9001 closeout at LANE9001_DONE (assembler + pinned
  `verify_closeout_ranks35.sh 9001` x2 BAD=0; the 1650z kit's P11
  predictions-pin step), then 11426 -> 11779 in queue order; census
  collection and `drain_check.py` on the next planner; 13 forward-dup
  obligations open; r2182 third-INDET external battery; 1850z kit F1/F2/F3
  manifest regeneration deferred to the chain owner.
