# n11 ranks 3-5 closeout verifier: independent confirmation + addendum (2015z)

Independent second-host re-execution of the ranks 3-5 closeout verifier
kit (`n11-ranks35-closeout-verifier-1650z-20261209`), run in parallel with
-- and independently of -- the 1950z kit
(`n11-ranks35-fixture-second-host-reexec-1950z-20261209`, commit e40c76df),
plus the items that are NEW relative to it:

1. an independent confirmation of the 6/6 byte-identical fixture
   re-execution (different session, different staging method: manual
   transcription with a sha256 pin gate, which caught a real 1-byte
   transcription defect BEFORE execution -- a live demonstration of why
   the pin gate is mandatory, complementing the 1950z kit's
   zero-transcription jq method);
2. **FINDING A1** (comment-only, functionally inert): the
   `run_all_r35.sh` header comment misstates the P9/P10 fixture worklist
   sizes as "94/90 rows/keys in the E35/G35 fixtures; 93/89 in H35"; the
   actual values are **96/90** and **95/90** (correctly recorded in the
   kit's `output/fixture-pins.txt`; the sed computes them at run time from
   the fixture worklists, and the byte-identical reproduction proves
   inertness);
3. an **alternate-staging-path control**: a full rebuild+run at a
   different path differs from the canonical outputs ONLY in the two
   lines that embed the staging path (`== lane:` and the S6 `found in
   ... .log` line) -- every PASS/FAIL/STATE/SUMMARY line is
   path-independent, so future re-executions at arbitrary paths are
   verifiable by path-normalized comparison WITHOUT reproducing the
   authoring path (`output/alt-path-diff.txt`);
4. `verify/shv_r35.sh`: a re-runnable any-host second-host verifier that
   implements exactly that (staged-pin check, deterministic rebuild,
   re-run x2, byte/pin comparison with an explicit `MATCH(path-lines-only)`
   verdict). Logic-tested in-session at an alternate workdir against a
   synthetic repo root: `SHV_R35_BAD=0`, 6/6 MATCH(path-lines-only).

## Confirmation results (same values as the 1950z kit; not republished here)

Staged at the authoring path `/home/user/work/r35/kit`:

- fixtureE35: `SUMMARY CLOSEOUT9001V1_OK=584 BAD=0`, run1==run2,
  both byte-identical to the published blob (e69ae574...);
- fixtureG35: `SUMMARY CLOSEOUT11426V1_OK=590 BAD=0` (39a31bf6...);
- fixtureH35: `SUMMARY CLOSEOUT11779V1_OK=562 BAD=11` (c3dc056f...),
  all five planted corruptions detected (the 11 FAIL lines and their
  corruption mapping: `output/h35-fail-lines.txt`);
- three full run cycles in this session, all identical; fixture rebuild
  pins match the published fixture-pins.txt exactly
  (d802f958 / 48e8ff03 / fc1d8824 / 1d59d650 / 41dd82b1 / 2c5f147d).

## Parallel-run disclosure

This session started from main 6fd2caca and discovered at publication time
that the parallel hourly session had already published the 1950z
second-host re-execution kit (e40c76df, 19:49:58Z) with the same core
results. Per the standing parallel-run protocol, this kit is scoped to the
NEW items only (A1, the path control, the re-runnable verifier, and the
independent-confirmation record); the re-execution console outputs are
NOT duplicated here. The two sessions' identical conclusions from
different staging methods constitute a free cross-method reproduction.

## Session artifacts

- `output/session-log.md` -- chronological record: recon, staging with
  the transcription-defect catch (line-260 trailing space, 19935 vs 19934
  bytes, localized by per-line length comparison, fixed, re-pinned),
  rebuild, re-execution, path control, re-runnable verifier test, and the
  parallel-kit discovery.
- `output/alt-path-diff.txt`, `output/h35-fail-lines.txt` -- evidence.
- `verify/shv_r35.sh` -- the re-runnable verifier (bash; needs only a
  repo checkout of the 1650z kit).

## Epistemic state

No verdict is consumed anywhere; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn bookkeeping, not distance. Nothing about the
9001/11426/11779 lane rows is asserted here beyond the original kit's own
pinned expectations. **11x11 empty board: UNKNOWN.** check.py/build.py
not run (no repo checkout; standing convention disclosure). The user's
computer (mount) was unreachable this session (scheduled task); per the
1950z kit, the 9001 lane is running under the mount session.
