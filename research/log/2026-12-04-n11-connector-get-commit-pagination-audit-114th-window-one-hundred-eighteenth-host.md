# 2026-12-04 n11 118th host kit 2: connector get_commit pagination
# audit of the 114th closeout window (audit-only)

118th long-term-lane execution, second kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Residual-risk closure for the page-1 truncation hazard found in
kit 1 (commit 41af6af0): the 114th closeout window [start
ea86bc9d, HEAD f5830b4b] - the earliest closeout kit (f280a641) -
was re-audited with pagination-aware collection.

- Window: 11 distinct commits (6 kit + 5 non-n11), 84 paths;
  addsSum == stats.additions for all 11 commits proves every
  embedded list is complete.
- Correction: 114th closeout "the 5 interleaved non-n11 commits
  (49 paths" -> 54 paths. ea86bc9d is 35 files (pages [30, 5]),
  page-1 shows 30; the page-1 reconstruction 30+11+1+1+6 = 49
  equals the published number, machine-confirming the diagnosis.
  The 5 files invisible to the page-1 audit (step2_enumerate_
  2ovoids.py, step3_m3.py, traj_step2_run1.jsonl, w37_geom.py,
  K1656-four-row-q8-mu-values.md) are all non-n11.
- Exact as published: "11 distinct commits" and "30 distinct kit
  paths" (all six kit commits have 5 files, page 1 complete).
- Survivals on the complete lists: 0 of the 54 non-n11 paths
  contains 'n11'; each kit commit touched exactly its own
  namespace (4 files) plus its own log; timestamps strictly
  increase. Blob-sha1 and additions==line-sum layers used
  5-file kit commits and per-file blobs - unaffected.
- Negative controls A-F all fire; no-op replace guards.
- With this kit, ALL FOUR closeout kits (114th/115th/116th/117th)
  have been re-audited pagination-aware; the page-1 hazard is
  closed for the entire closeout chain. Future window audits must
  collect commit file lists pagination-aware (page until a short
  page) and cross-check the additions sum against stats.additions.

FAILURES: 0; two consecutive runs byte-identical (deterministic,
~0.1 s per run; data embedded, no network at run time). Script
md5 b06e131d1408212ca4d99d6226e4e1d4 (307 lines), output md5
769c6ad083dfd54f119286456fb187c1 (52 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits observation-instrument integrity and
published path counts only; no measurement was made.
