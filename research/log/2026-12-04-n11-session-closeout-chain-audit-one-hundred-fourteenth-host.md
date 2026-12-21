# 2026-12-04 n11 114th host kit 7: session-closeout chain audit (audit-only)

114th long-term-lane execution, seventh and closing kit. Audit-only
(no compiler toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). No measurements.

## What was done

Kits 1-6 of this session each verified one 113th publication. Kit 7
audits the session's own publication layer as one machine-checked
record (dir:
`research/experiments/n11-session-closeout-chain-audit-one-hundred-fourteenth-host/`):

- Session-window commit graph (embedded from the connector API at the
  closeout HEAD `f5830b4b`): 11 distinct commits in [start `ea86bc9d`,
  HEAD], timestamps strictly increasing. The 6 kit commits each touched
  exactly their own namespace (4 files) plus their own log (30 distinct
  paths). The 5 interleaved non-n11 commits (49 paths: w37-3ovoid x3,
  row-full-maximal-counts, K1655/K1658/K1660) touch 0 paths containing
  "n11"; the two path sets are disjoint. Namespace isolation keeps every
  input-blob verification of kits 1-6 valid at HEAD.
- The 18 published artifacts (6 kits x script/output/audit-log) are
  git-blob-sha1 exact at HEAD; the 12 audit-log md5 self-claims and the
  6 published line counts (39/34/36/41/43/57) all match the
  recomputation.
- Unchanged re-execution of all six published kit scripts, once each:
  6/6 exit 0, byte-identical to the published outputs. The closeout
  thereby re-fires the whole 113th verification chain once more (kit 6
  pulls the 112th kit 1 along for a fourth host pass).
- Cross-kit consistency: the six outputs share the exact 4-line UNKNOWN
  footer, the shared instrument line `1.1229 -0.01657`, and
  `FAILURES: 0`; each kit's [1]-line 113th-target md5 (6182609a /
  101a53a1 / 7a587b06 / a86b4e1b / 7c848867 / a2c023c7) equals the
  recomputed md5 of the 113th published bytes at HEAD.
- Negative controls A-D (tampered blob-table SHA flagged 1/18, tampered
  audit-log md5 claim, fake n11 path injected into a non-n11 commit's
  list, tampered `FAILURES: 0`) all fire; no-op replace guards
  throughout.

One draft bug was caught by the kit's own checks before publication
(session-window commit double-counting made the strict-timestamp check
fail; fixed by deduplicating into 11 distinct commits).

## Result

FAILURES: 0; deterministic (two consecutive runs byte-identical).
Script md5 `038568d1eb8af5579871a6a173910807`, output (30 lines) md5
`b72111201e26021d00025584ae6df91e`.

## Status

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103,
16513 included) are UNKNOWN at all times. No verdict is consumed; all
rows are adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping. This kit audits
publication integrity and cross-kit consistency only; it is not evidence
about any verdict, and no measurement has been made on this host.
