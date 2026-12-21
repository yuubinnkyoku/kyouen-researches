# n11 149th host kit 3 (audit-only): second-host verification of the 148th host kit 3 (merge-aware closeout window audit (451ff71a, 23801146])

Experiment date: 2026-12-06. Long-term lane, 149th host execution, third
kit of the session (kit 1: second-host of the 147th kit 2, commit
42e62ba0; kit 2: second-host of the 148th kit 2, commit 4055f2a9).
Audit-only profile identical to hosts 104-148. No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

The remaining new second-host gap from the parallel 148th host session:
this kit verifies the 148th host kit 3
(`n11-closeout-window-structural-audit-3-one-hundred-forty-eighth-host`,
commit 674a23c2), the structural closeout chain audit of the window
(451ff71a, 23801146] - the FIRST window in the audit series containing
merge commits (3 of 14), audited with the new merge-aware methodology
(walk-order trap on 437caaa6, diff signatures, content probes).

## Method

- The 148th kit 3 payload was mirrored from main (5 files; 3 manifest
  entries all sha256-matching; all 5 git blob sha1 equal to the main
  listing).
- Its unchanged offline verifier was run twice from the mirror.
- The window facts were re-collected live from main hours after the
  148th host's collection: 14 x get_commit detail=stats perPage=100,
  14 x sha-scoped list_commits perPage=2 walks, 3 x perPage=3 merge
  walks, perPage=50/35 head-vs-bound ancestry walks, 8 content probes
  at pinned shas, 11 blob pins at sha=23801146. The fresh collection
  ships as `output/window-audit-data-149-kit3.json`
  (sha256 d1bf7562...).

## Result

- The unchanged 148th kit 3 verifier: rc=0 both runs, byte-identical,
  **ALL GATES PASS**, byte-identical with the publishing host's
  published output/structural-audit.txt
  (sha256 868beb2d79edf71270fee2c59cbe3e1ab366253f55ca0515843de80ad8795539).
- **Fresh live re-collection agrees field-by-field with the shipped
  window data**: 14 commit records (every field, all 68 path-instances,
  after the published zero-value normalization), walk_next 14/14,
  merge walks 3/3, ancestry head walk 50 / bound walk 35 with the bound
  as an exact prefix at offset 14, 8 content probes (status + apiSha),
  11 blob pins, window aggregates 14 / 68 / 27235 / 34, spine (10 links)
  and side-arm (4 links) structure, bound link a6926edc -> 451ff71a.
- **The merge first-parent characterization is independently
  re-derived from the fresh per-file data**: 32062f52's diff equals
  b8443670's net diff; 2e0c6e0c's diff equals the union of 2ccc042c
  and 49e8327e; 437caaa6's diff equals 95886868's net diff; all three
  first parents appear in the fresh perPage=3 merge walks. The
  walk-order trap (merge walk-next is the newer parent, not the first
  parent) is confirmed on 437caaa6: walk = [437caaa6, 95886868,
  2e0c6e0c] while the first parent is 2e0c6e0c.
- Per-commit arithmetic re-derived 14/14; author == committer on all
  14; spine committer dates strictly increasing.

## Negative controls

N1 tampered addition, N2 removed path-instance, N3 tampered spine
link, N4 tampered blob pin, N5 tampered window aggregate: each detected
by the same comparison functions that produce the [3] PASSes.

## Reproduction

```
python3 scripts/verify-148th-kit3-second-host-one-hundred-forty-ninth-host.py \
    <fresh-mirror-of-the-148th-kit-3-payload>
```

The published capture of this kit is `output/second-host-verification.txt`
(the verifier's own stdout; deterministic). Two runs byte-identical.
