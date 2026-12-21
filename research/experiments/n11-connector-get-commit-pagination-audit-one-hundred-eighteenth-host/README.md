# n11 118th host (audit-only), kit 1: connector get_commit pagination audit

Experiment date: 2026-12-04. Long-term lane, 118th host execution,
first kit of the session. Profile identical to hosts 104-117:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Finding

The connector's get_commit returns at most 30 FILES PER PAGE. A
commit with more than 30 changed files has its files array
silently truncated at the page boundary unless the caller pages
(the page parameter) until a short page. The stats block
(additions) is not truncated. Every prior session-window audit
(115th/116th/117th closeout kits) enumerated commit file lists
page-1 only, so their per-window path counts are page-1 sums.

## Corrections (machine-checked, layer [2])

| Published claim | Published | Full-list truth | Cause |
| --- | --- | --- | --- |
| 115th closeout: 9 non-n11 commits | 97 paths | 100 paths | d297d74d is 33 files, page-1 shows 30 |
| 116th closeout: 12 non-n11 commits | 93 paths | 99 paths | 0bb735da is 36 files, page-1 shows 30 |
| 116th closeout: recovery kit | 30 paths | 182 paths (181 in its own namespace + its own log) | 70f5d345 spans 7 pages [30x6, 2] |
| 117th closeout: 5 non-n11 commits | 57 paths | 57 paths (EXACT) | max commit 29 files, page 1 already complete |

The page-1 reconstruction check machine-confirms the diagnosis:
each published number equals the page-1 sum of the full lists.

## What survives (layer [3])

On the complete lists: 0 of the 100+99+57 non-n11 paths contains
'n11'; the recovery commit's 182 paths are 181 inside its own
recovery namespace plus exactly its own session log, disjoint from
the 116th session's 30 kit paths and from all six 115th kit
namespaces; the typo-fix commit touches only the recovery log.
The additions==line-sum layers used 5-file kit commits (page-1
complete) and the blob-sha1 layers are per-file, so no blob
verification, re-execution result, or verdict is affected. All
corrections are to path COUNTS in window observations only.

## Completeness proof for the embedded data (layer [0])

For every audited commit (24 commits, 537 paths), the additions
sum of the paged file list equals the untruncated stats.additions
(recovery 1803, w37 107131, d297d74d 3138, ...), proving each
embedded list is complete.

## Negative controls (layer [4])

A tampered full count, an injected n11 path, a kit path injected
into the recovery list, a false containment claim, tampered
stats, and a tampered published quote are all detected; no-op
replace guards.

## Residual risk

The 114th and earlier closeout windows were NOT re-audited here;
their path-count claims carry the same page-1 hazard until
re-audited pagination-aware. Recorded for the record: a completed
second-host re-execution of the 116th kit 7 earlier this session
(two runs rc=0, byte-identical to the published output md5
770b321930ec37568a47b5f537a04d55) lost its raw logs to a
mid-session host reset; its publication is deferred to a future
session that can regenerate the evidence files.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~0.1 s per run; all data embedded, no network at run time).

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-one-hundred-eighteenth-host/scripts/connector-get-commit-pagination-audit-one-hundred-eighteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `fdfe014dd332a53af8c82ad66fc0e41d`, 40 lines), deterministic
across runs. Session verification record: `output/audit-logs.txt`.

To re-collect the embedded observations: for each commit, call
get_commit with detail=stats and page=1,2,3,... until a page
returns fewer than 30 files; concatenate the pages; check the
additions sum against stats.additions.
