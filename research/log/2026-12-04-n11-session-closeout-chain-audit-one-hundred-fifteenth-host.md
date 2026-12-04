# 2026-12-04 n11 115th host kit 7: session-closeout chain audit (audit-only)

115th long-term-lane execution, seventh and closing kit. Audit-only
(no compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements.

## What was done

Session closeout of the 115th host's six second-host-verification
kits (dir:
`research/experiments/n11-session-closeout-chain-audit-one-hundred-fifteenth-host/`):

- [0] Session-window commit graph machine-checked: 15 distinct
  commits in [start 7f14d296, HEAD 0216eb4d] (both inclusive),
  timestamps strictly increasing 15:54:05Z -> 17:44:59Z; the 6 kit
  commits (f2712c30/44923aa8/dbb17f45/20110466/da02a5fe/0216eb4d)
  each touched exactly their own namespace plus their own log, 30
  distinct paths; the 9 interleaved non-n11 commits (97 paths)
  touch 0 paths containing 'n11' and are disjoint from the kit
  paths - every input-blob verification published by kits 1-6
  remains valid at the closeout HEAD.
- [1] The 18 published artifacts (6 kits x script/output/audit-log)
  are git-blob-sha1 exact at HEAD; the 12 audit-log md5
  self-claims and the 6 published line counts (39/38/37/39/41/62)
  all match this host's recomputation.
- [2] Unchanged re-execution of all six published kit scripts, once
  each: 6/6 exit 0, byte-identical to the published outputs (the
  whole 114th verification chain thereby re-fires once more).
- [3] Cross-kit consistency: shared 4-line UNKNOWN footer, shared
  instrument line '1.1229 -0.01657', 'FAILURES: 0'; each kit's
  [1]-line 114th-target md5 (fcc1fbff/2366f014/ec673d89/8adbc3df/
  1932675b/509e9590) re-verified against the 114th published
  bytes at HEAD.
- NEW layer: each kit commit's connector-reported additions equals
  the line sum of its five published files
  (859/839/828/701/682/1559), 6/6 - the commit-graph observation
  and the published bytes are two independent records of the same
  content.
- [4] Negative controls A-E fired (E new: tampered additions
  observation -> line-sum check fires); no-op replace guards
  throughout.

FAILURES: 0; two consecutive runs byte-identical (determinism); kit
runtime ~59.9 s. Script md5 926a07008bd93d9962956538f1191ceb,
output md5 9d5bf7915e72c21617ceb601949dda20 (30 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. This kit audits publication integrity and cross-kit
consistency only; it is not evidence about any verdict; no
measurement was made.
