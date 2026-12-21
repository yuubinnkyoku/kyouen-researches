# n11 closeout window structural audit 18 (209th host)

Full-commit window structural audit of `(2a6e821a4151d27848baa3327fcfc044ada0765b, 71dae0bd5f28cd3e95e048dd08f1089675f24dcf]`
= 59 commits, 2026-12-07 11:51:05Z to 17:01:50Z: 672 changed paths
(622 added + 44 modified + 6 removed), additions 59,899, deletions 732,
full blob census 672/672 git blob sha1 exact, added-file line counts
622/622 exact, census byte total 3,421,904.

This window is the first in the audit series (audit-14..17 precede it)
to contain both:

- **removed paths** (6): the renumber cleanup (4faf9a34, 55965b78,
  f088c649, 9962c47b, e85316c1, 71dae0bd) deleted the superseded
  206th-named copy of the 163rd kit. A removing commit holds no blob,
  so each removed path was fetched at its in-window ADDING commit
  312de169 and is disclosed per-path (`note` field,
  `removed-at-<sha8>-fetched-at-adding-commit`). Gates 7.4/7.5/9.3
  cover this.
- **a multi-experiment-namespace commit** (1): 53cd9342 spans
  `planar-k2d-a7-gap-20261207` and
  `planar-k2d-am-plus-conjecture-20261207` (plus knowledge items and
  a log). Prior audits had 0; gate 6.1 now expects exactly this one
  commit and names it.

## Census method (version-pinning correct by construction)

Every census record was fetched with the immutable commit sha pinned
(`get_file_contents` `sha` parameter — the parameter whose absence
caused the audit-16 collection defect; never a `branch` argument).
The connector banner SHA is the git blob sha1 (confirmed against the
directory listing blob shas). The local SHA is an independent pure-JS
SHA-1 + UTF-8 byte counter + python-`splitlines`-compatible line
counter, validated 8/8 against python `hashlib` test vectors
(Japanese text, CRLF, emoji, empty file) before the census ran;
`shaMatch` means banner == local recomputation. 672/672 exact.

## Gates

The driver (`scripts/closeout-window-structural-audit-18-two-hundred-ninth-host.py`)
recomputes all 33 gates offline from the shipped dataset
(`output/window-audit-data-209.json`: 59 commit captures with stats
and file lists, 672 census records, a totals block that is
cross-checked and never trusted). Clean run: 33/33 PASS, rc=0
(`output/structural-audit.txt`).

Tamper controls (`--tamper=T1..T5`), all rc=1 with the expected gate
sets (`output/tamper-controls.txt`):

- T1 flip one census blob -> 8.1, 11.6
- T2 bump one commit's stats.additions -> 2.1, 2.2, 2.3, 11.3
- T3 swap two commit dates -> 4.1
- T4 drop one census record -> 7.1, 7.4, 9.3, 10.1, 11.2, 11.6
- T5 bump totals.census_bytes -> 10.1

## Collection facts

- 59 commits, timestamps strictly monotonic (0 reversals, 0 ties),
  0 merge messages (linear window), 0 raw-null additions
  (normalized to 0 at capture time, disclosed), 22 log-less commits
  (disclosed, gate 11.5).
- Per-commit `sum(files.additions) == stats.additions` and the
  deletions twin: 59/59.
- Window start 2a6e821a is exclusive and not inside the window; the
  window end 71dae0bd is the last commit (17:01:50Z). The window is
  historical: main has moved past it (audit pinned at collection
  time 17:16-18:07Z).

## Epistemic state

The standard 11x11 empty board, the 19 central-reply roots, the
two-stone root {60,27}, the third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point of this kit. Audit-only: no
verdict is consumed, no measurement is made; nodes/wall_s figures in
the audited commits are df-pn bookkeeping owned by their respective
lanes.

## Reproduce

```
python3 scripts/closeout-window-structural-audit-18-two-hundred-ninth-host.py
python3 scripts/closeout-window-structural-audit-18-two-hundred-ninth-host.py --tamper=T1  # .. T5
```

Dataset sha256 (informational, gate 12.1):
9c2f1142a784bb8cb20a200953274962a9714a84e0bd25dd3a7f2c861042af37
