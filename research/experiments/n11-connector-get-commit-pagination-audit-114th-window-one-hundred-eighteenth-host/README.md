# n11 118th host (audit-only), kit 2: connector get_commit
# pagination audit of the 114th closeout window

Experiment date: 2026-12-04. Long-term lane, 118th host execution,
second kit of the session. Profile identical to hosts 104-117:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Background

Kit 1 of this session (commit 41af6af0) found that the connector's
get_commit returns at most 30 FILES PER PAGE (silently truncated
files array; stats.additions not truncated), corrected the
115th/116th/117th closeout window path counts, and recorded the
114th closeout window as residual risk. The 114th closeout kit
(f280a641) is the EARLIEST closeout kit; this kit re-audits its
window [start ea86bc9d, HEAD f5830b4b] pagination-aware and closes
that residual risk.

## Correction (machine-checked, layer [2])

| Published claim | Published | Full-list truth | Cause |
| --- | --- | --- | --- |
| 114th closeout: 5 non-n11 commits | 49 paths | 54 paths | ea86bc9d is 35 files, page-1 shows 30 |
| 114th closeout: 11 distinct commits | 11 | 11 (EXACT) | window enumeration unaffected |
| 114th closeout: 6 kit commits | 30 distinct paths | 30 (EXACT) | all kit commits have 5 files, page 1 complete |

The page-1 reconstruction check machine-confirms the diagnosis:
30+11+1+1+6 = 49 equals the published number. The 5 files invisible
to the page-1 audit (ea86bc9d's page-2 tail) are step2_enumerate_
2ovoids.py, step3_m3.py, traj_step2_run1.jsonl, w37_geom.py, and
K1656-four-row-q8-mu-values.md - all non-n11.

## What survives (layer [3])

On the complete lists: 0 of the 54 non-n11 paths contains 'n11';
each of the 6 kit commits touched exactly its own namespace
(4 files) plus its own log, 30 distinct paths; timestamps strictly
increase across the 11 commits. The blob-sha1 and additions==
line-sum layers of the closeout used 5-file kit commits and
per-file blobs, both unaffected by file-list pagination. No blob
verification, re-execution result, or verdict is affected; the
correction is to a path COUNT in a window observation only.

## Completeness proof for the embedded data (layer [0])

For every audited commit (11 commits, 84 paths), the additions sum
of the paged file list equals the untruncated stats.additions
(ea86bc9d 5183, 50378a8c 8996, 19d01bae 8487, d53e185b 1240, ...),
proving each embedded list is complete.

## Negative controls (layer [4])

A tampered full count, an injected n11 path, a kit path injected
into the non-n11 union, tampered stats, a tampered published quote,
and a false 'all commits <= 30 files' claim are all detected;
no-op replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~0.1 s per run; all data embedded, no network at run time). With
this kit, ALL FOUR closeout kits (114th/115th/116th/117th) have
been re-audited pagination-aware; the page-1 hazard is closed for
the entire closeout chain.

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-114th-window-one-hundred-eighteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `769c6ad083dfd54f119286456fb187c1`, 52 lines), deterministic
across runs. Session verification record: `output/audit-logs.txt`.

To re-collect the embedded observations: for each commit, call
get_commit with detail=stats and page=1,2,3,... until a page
returns fewer than 30 files; concatenate the pages; check the
additions sum against stats.additions.
