# n11 151st host kit 1: structural closeout chain audit of the window (63976e47, 337bffb8] - 2 commits, linear, create-then-repair pair

Experiment date: 2026-12-06. Long-term lane, 151st host execution, first
kit of the session. Audit-only profile. No game-theoretic measurement
was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The closeout window fixed as (63976e47, 337bffb8]: 2 commits, fully
LINEAR - no merges, no side arms, and no bound bypass: the 2-commit
first-parent chain of the head (337bffb8 -> 01d3d992) reaches the
bound 63976e47 directly. This is the first linear window since the
149th host kit 7 (audit-6) and the first window of the series whose
two members form a CREATE-THEN-REPAIR pair in the same namespace:

- 01d3d992 (10:25:47Z) published the 150th host kit 2 payload (the
  audit-10 window audit of (3db2b139, 63976e47]) with a TRUNCATED
  driver blob: 63,982 bytes, 1,593 of 2,101 lines. The sandbox
  file-read helper silently truncated the 83,710-byte file at 63,838
  chars, cutting inside a comment line within the anomaly_ok function
  body. The truncated blob is syntactically valid Python (the cut
  landed inside a comment) but functionally incomplete: it lacks the
  remaining checks, main() and the __main__ entry point (measured:
  py_compile accepts it; `def main` appears 0 times vs 1 in the
  complete file).
- 337bffb8 (10:27:09Z, the head) repaired it by appending exactly the
  missing 508 lines (19,728 bytes; byte-prefix preserved) plus an
  18-line post-push repair note appended to the session log
  (1,018 bytes; byte-prefix preserved).

The shipped MANIFEST-sha256 was already computed from the COMPLETE
local driver at 01d3d992, so the truncated push was internally
inconsistent (sha256 of the truncated blob 375eea73... != the manifest
pin 59f1e10d...); the repair restored exactly the manifest-pinned
content (sha256 of the head driver blob == the pin). The other four
payload blobs (README, dataset, capture, MANIFEST) are byte-identical
at both commits (API listing sha1s equal; local recomputation from
downloads byte-exact).

Parallel-lane commits inside the window: none. The main HEAD observed
at final collection was the head itself (337bffb8). At push time,
three later commits were observed on main AFTER the head (eecc03d3,
1a8e779e, 1abc4e0d, the 150th host kits 3-5, 10:32:00Z-10:37:14Z);
they lie outside the window and open the next window
(337bffb8, 1abc4e0d].

## What was audited (all facts collected live from main, 2026-12-06, sha-pinned at 337bffb8)

1. **Window shape**: 2 commits, all distinct; chain (2) + side arms
   (0) partition; bound 63976e47, head 337bffb8; the chain reaches the
   bound directly (no bypass).
2. **Continuity with audit-10 (150th host kit 2)**: the bound
   63976e47 was the HEAD of the audit-10 window; its commit record
   collected fresh for this kit matches the audit-10 shipped dataset's
   head record field-for-field (pinned in the driver as
   KIT2_HEAD_RECORD; the audit-10 dataset sha256 at the head is
   recorded in the dataset).
3. **Arithmetic**: per-commit per-file sums equal the recorded stats
   (3/3 records including the bound record, under the established
   zero-value omission convention); window aggregates re-derived from
   the 2 window records only: 8 path-instances, addsSum 3,710, delsSum
   0. No stats anomaly arises in this window.
4. **Dates**: chain committer dates strictly decreasing toward the
   bound (10:27:09Z -> 10:25:47Z -> 10:09:34Z); author == committer on
   all 3 records; all 3 committer dates distinct.
5. **Adjacency**: chain walk-next links (337bffb8 -> 01d3d992 ->
   63976e47); the chain reaches the bound directly.
6. **Merge-free determination**: the connector get_commit does not
   expose the parents array, so linearity is established by (a) the
   chain links, (b) the linear signature (for each window commit M,
   walk(M, perPage=3)[2] equals the next entry's own walk-next, the
   grandparent - a merge with a second parent would not satisfy
   this), (c) the empty merges list, and (d) each window commit's
   diff being its own payload: the repair commit touches exactly the
   driver and the log, both subsets of the created commit's paths.
7. **Ancestry (prefix shape)**: the head walk (perPage=25) shows the
   2 window commits first, the bound at offset 2, then the bound walk
   (perPage=15) as an exact continuation (hw[3:17] == bw[1:15], 14
   positions compared, deepest 11f63d62); both window members are
   dated after the bound (date-order prefix shape).
8. **Namespace hygiene**: every path under research/; both window
   commits confined to the audit-10 experiment namespace plus one log
   file each.
9. **Blob pins**: 6 git blob sha1s at the head (the audit-10 kit 2
   payload: README, MANIFEST, driver, capture, dataset, log), each
   with API sha == independent local recomputation
   (sha1("blob <len>\0" + content), computed with an independent
   Python hashlib stack on downloaded blobs; 8/8 pins in total
   including both driver versions and both log versions).
10. **Repair pair** (new gate family for this window):
    - prefix preservation: the created-commit driver blob is an exact
      byte-prefix of the head driver blob (63,982 of 83,710 bytes,
      +19,728 appended; +508 lines, 1,593 -> 2,101); the log
      likewise (4,476 of 5,494 bytes, +1,018; +18 lines, 86 -> 104);
    - the repair commit's per-file additions equal the measured line
      deltas exactly (508 and 18), and the created commit's per-file
      additions for the driver and log equal the created blobs'
      measured line counts exactly (1,593 and 86);
    - manifest consistency: the manifest pins the COMPLETE driver
      sha256 already at 01d3d992; the head driver blob's sha256 equals
      the pin (the repair restored exactly the intended content); the
      truncated blob's sha256 (375eea73...) differs from the pin (the
      historical mismatch, recorded honestly); the manifest blob
      itself is byte-identical at both commits; the other four payload
      blobs are unchanged (their blob sha1s equal the head blob pins).

## Negative controls (each must break its check)

N1 tampered per-file addition; N2 removed path-instance; N3 tampered
chain date (set later than the head's, breaking monotonicity per the
kit 7 lesson); N4 broken chain link; N5 tampered ancestry continuation
position (offset 3, inside the compared range); N6 wrong blob pin;
N7 tampered window aggregate; N8 fake merge injection; N9 broken
audit-10 continuity pin; N10 tampered repair line delta; N11 the
historical mismatch erased (the truncated blob's sha256 rewritten to
the manifest pin); N12 tampered manifest entry; N13 tampered prefix
flag; N14 tampered other-payload blob. All 14 detected.

## Result

Driver: scripts/closeout-window-structural-audit-11-one-hundred-fifty-first-host.py
(offline; all facts embedded). 22 gates ALL PASS, 14/14 negative
controls detected, 3 runs byte-identical. Dataset:
output/window-audit-data-151-kit1.json (sha256 pinned in the driver),
captured output: output/structural-audit.txt.

## Reproduction

```sh
python3 scripts/closeout-window-structural-audit-11-one-hundred-fifty-first-host.py
```

Offline, no dependencies. A future host re-derives the window facts by
fetching live from main (get_commit detail=stats for the 2 window shas
plus the bound, sha-scoped list_commits perPage=3 walks, perPage=25/15
ancestry walks, get_file_contents at both window shas for the repair
pair prefix checks plus an independent local git blob sha1
recomputation), then comparing against both the embedded CLAIMED data
and the shipped JSON.

## Epistemic statement

This kit is a structural audit of the repository closeout chain only.
It performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
