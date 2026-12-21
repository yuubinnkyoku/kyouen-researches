---
date: 2026-12-10
round: 74
---

# Disk cleanup: the ignored proof files, again

`ENOSPC` came back mid-round (115 MB free on `C:`). Measured before deleting
anything:

| item | size |
|:--|--:|
| `.git` | 3.7 GB (3.24 GB in 102 packs, 338 MB loose) |
| tracked working tree | 6.73 GB in 90,253 files |
| untracked + ignored files | 1.09 GB in 724 files |

The tracked working tree and the pack are other lanes' committed data; deleting
either would break their manifests and their reproducibility gates, so neither
was touched. The ignored set was 98% one class:

- 504 git-ignored `.lrat` / `.drat` / `.drat.gz` files, 1,073.7 MB, all under
  `research/experiments/parabola-*` and the n11 proof directories, dated
  20261006-20261110.

Per the policy recorded in `K1199` (raw proof pins are local-only; the manifests
declare that), these were deleted. Also deleted: 18 `__pycache__` directories,
and empty directories left behind by the deletions.

Result: **115 MB -> 1.4 GB free.**

What was *not* deleted, and why:

- `research/archive/source-snapshot-2026-10-12/*.zip.part-*` (196 MB, tracked):
  historical archive material, and tracked, so deleting it dirties the tree.
- the large tracked `.gz` bundles under `research/experiments/n11-*` (40-80 MB
  each): published artifacts with manifest pins.
- `git gc` was considered and rejected: consolidating 102 packs into one needs
  more free space than the repo had, so it would fail (or worse) under ENOSPC.
  `git prune-packed` and `git prune --expire=now` were run instead, which freed
  loose-object copies without writing a new pack.

The large consumers are now `.git` (3.7 GB) and the tracked tree (6.73 GB). Any
further multi-gigabyte reduction means removing tracked data or rewriting
history, which is a decision for the owning lanes rather than a cleanup.
