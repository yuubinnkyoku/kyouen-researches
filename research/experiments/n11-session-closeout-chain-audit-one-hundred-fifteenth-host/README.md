# n11 115th host (audit-only), kit 7: session-closeout chain audit of the 115th host's six second-host-verification kits

Experiment date: 2026-12-04. Long-term lane, 115th host execution,
seventh and closing kit of the session. Profile identical to hosts
104-114: audit-only (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API). No
measurements were made and none are claimed. **Standard 11x11 empty
board: UNKNOWN. 19 roots, two-stone root {60,27}, third move
{100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows
are adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The closeout layer of the session chain (the same layer the 114th
host's kit 7 added):

1. **[0]** machine-checks the session-window commit graph (embedded
   from the connector API at closeout): 15 commits between the
   session start 7f14d296 (inclusive; itself a non-n11 commit of
   another lane) and the closeout HEAD 0216eb4d (inclusive; kit 6's
   own commit), timestamps strictly increasing; the 6 kit commits
   each touched exactly their own namespace plus their own log (30
   distinct paths); the 9 interleaved non-n11 commits (97 paths)
   touch no path containing "n11", and the two path sets are
   disjoint - so every input-blob verification published by kits
   1-6 remains valid at the closeout HEAD;
2. **[1]** re-verifies the 18 published artifacts (6 kits x
   script/output/audit-log) as git blob sha1s, the 12 audit-log md5
   self-claims and the 6 published line counts;
3. **[2]** re-executes all six published kit scripts UNCHANGED,
   once each: 6/6 byte-identical to the published outputs (the
   whole 114th verification chain thereby re-fires once more);
4. **[3]** cross-kit consistency: shared UNKNOWN footer, shared
   instrument line "1.1229 -0.01657", "FAILURES: 0", and each
   kit's [1]-line 114th-target md5 re-verified against the 114th
   published bytes;
5. **[4]** negative controls A-E, including the new control E.

## New layers (not in the 114th closeout kit)

- **Commit-additions == line-sum identity**: each kit commit's
  connector-reported additions equals the line sum of its five
  published files (859/839/828/701/682/1559), 6/6 - the commit-graph
  observation and the published bytes are two independent records of
  the same content.
- **Control E**: a tampered additions observation is flagged by the
  line-sum check.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 115th session's verification chain to the 114th
publications is closed by one machine-checked record.

## Verdict-neutral statement

This kit audits publication integrity and cross-kit consistency
only; it is not evidence about any verdict. No measurement was made.
The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/scripts/session-closeout-chain-audit-one-hundred-fifteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `9d5bf7915e72c21617ceb601949dda20`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
