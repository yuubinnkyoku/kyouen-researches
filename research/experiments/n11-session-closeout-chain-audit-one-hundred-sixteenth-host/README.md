# n11 116th host (audit-only), kit 7: session-closeout chain audit of the 116th host's six published second-host-verification kits

Experiment date: 2026-12-04. Long-term lane, 116th host execution,
seventh and closing kit of the session. Profile identical to hosts
104-115: audit-only (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API). No
measurements were made and none are claimed. **Standard 11x11 empty
board: UNKNOWN. 19 roots, two-stone root {60,27}, third move
{100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows
are adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The closeout layer of the 116th session chain, mirroring the 115th
host's kit 7:

1. machine-checks the session-window commit graph (embedded from
   the connector API at closeout): 21 commits between the session
   start 52968f32 (the 115th host's own kit-7 closeout commit) and
   the closeout HEAD d414e8af (this session's kit-6 commit),
   timestamps strictly increasing; the 6 kit commits each touched
   exactly their own namespace (4 files) plus their own log; the 12
   interleaved non-n11 commits (93 paths) touch 0 paths containing
   "n11"; NEW: the 2 other-lane n11 commits in the window (the
   115th-host 529-544 recovery kit and its log typo fix) are
   observed exactly and proven disjoint from this session's 30 kit
   paths and from the 115th kit namespaces verified as inputs;
2. re-verifies the 18 published artifacts (6 kits x script /
   output / audit-log) as git blob sha1s at the closeout HEAD,
   plus the 12 md5 self-claims and 6 line counts;
3. re-executes each of the six published kit scripts UNCHANGED,
   once: all six byte-identical to their published outputs (the
   whole 115th verification chain, kit 6's recursive cascade
   included, re-fires once more);
4. cross-kit consistency: the six outputs share the exact 4-line
   UNKNOWN footer, the shared instrument line "1.1229 -0.01657",
   "FAILURES: 0", and each kit's [1]-line 115th-target md5 is
   re-verified against the 115th published bytes at HEAD;
5. negative controls A-F, including the new control F (a
   kit-namespace path injected into the other-lane n11 commit's
   list must be caught by the disjointness check).

## New layers (not in the 115th closeout kit)

- **Additions == line-sum layer**: each kit commit's
  connector-reported additions equals the line sum of its five
  published files (864/855/872/687/712/1708), 6/6.
- **Three-way window classification**: this session's window, unlike
  the 115th's, contains two other-lane n11 commits - the 115th-host
  529-544 recovery kit (rows 529-544 rebuilt, verified, republished;
  11 LOSS + 5 WIN adoption-pending two-impl rows; no verdict
  consumed) and its log typo fix. Both are classified, observed
  path-exactly (30 + 1), containment-checked (30/30 recovery paths
  inside the recovery namespace), and double-disjointness-checked
  against this session's kit paths and the 115th input namespaces,
  so every input-blob verification published by kits 1-6 remains
  valid at the closeout HEAD.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic; ~2 m 46 s per run on this host, dominated by the
six kit re-executions).

## Verdict-neutral statement

This kit audits publication integrity and cross-kit consistency
only; it is not evidence about any verdict. The recovery-kit
observation records another lane's publication factually (11 LOSS +
5 WIN adoption-pending two-impl rows for 529-544, frontier 545
class 13758); no verdict is consumed here and the WIN/LOSS
adjudication belongs to the chain owner. No measurement was made.
The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-sixteenth-host/scripts/session-closeout-chain-audit-one-hundred-sixteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `770b321930ec37568a47b5f537a04d55`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
