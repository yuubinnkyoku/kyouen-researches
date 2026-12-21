# n11 149th host kit 2 (audit-only): second-host verification of the 148th host kit 2 (147th kit 3 second-host, closeout window (a630ca6c, 451ff71a])

Experiment date: 2026-12-06. Long-term lane, 149th host execution, second
kit of the session (kit 1 closed the last 147th-kit second-host gap:
the 147th kit 2, commit 42e62ba0). Audit-only profile identical to
hosts 104-148. No game-theoretic measurement was made in this kit and
none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

The new second-host gap opened by the parallel 148th host session
(kits 1-3 published 07:15-07:30Z): this kit verifies the 148th host
kit 2 (`n11-147th-kit3-second-host-verification-one-hundred-forty-eighth-host`,
commit 23801146), itself the second-host verification of the 147th host
kit 3, the structural closeout chain audit of the window
(a630ca6c, 451ff71a].

## Method

- The 148th kit 2 payload was mirrored from main (5 files; 3 manifest
  entries all sha256-matching; all 5 git blob sha1 equal to the main
  listing).
- Its unchanged offline driver (25 gates) was run twice from the mirror.
- The window facts were re-collected live from main hours after the
  148th host's collection: 9 x get_commit detail=stats perPage=100,
  9 x sha-scoped list_commits perPage=2 parent walks, perPage=45/35
  head-vs-bound ancestry walks, 5 x get_file_contents blob pins at
  sha=451ff71a. The fresh collection ships as
  `output/live-recol-149-kit2.json` (sha256 de8357ce...).

## Result

- The unchanged 148th kit 2 driver: rc=0 both runs, byte-identical,
  **ALL GATES PASS**, and the live output is byte-identical with the
  publishing host's published capture
  (sha256 78b216ee355df8c1175e74cd198a8cf1dc2f3df2ee2fb0722a8990dcdf4333e7):
  all 25 gate results reproduce exactly on a third host.
- **Triple agreement on the window facts**: the 147th kit 3's embedded
  CLAIMED data, the 148th kit 2's shipped live-recol, and this host's
  fresh live-recol agree field-by-field after the published zero-value
  normalization: 9 commit records (sha, author/committer dates, msg_head,
  stats, all 97 path-instances with filename/status/additions/changes/
  deletions), parents 9/9, parent walks 9/9, ancestry (head walk 45,
  bound walk 35, prefix at offset 9, deepest 837be1b9), 5 blob pins,
  window aggregates 97 / 29830 / 17, per-commit stats == per-file sums
  9/9, strictly increasing dates with author == committer 9/9.
- The raw API responses differ between collection sessions in which
  falsy fields are omitted (recorded as an experimental fact): the
  148th capture has 94/2/1 file-key patterns, this host's 89/5/2/1.
  The zero-value normalization (absent additions/changes -> 0, deletions
  derived as changes - additions) makes the two collections comparable,
  and the comparison is exact on every normalized field.

## Negative controls

N1 tampered additions, N2 tampered parent, N3 dropped commit, N4 tampered
blob pin, N5 tampered ancestry offset: each is detected by the same
comparison functions that produce the [3] PASSes.

## Reproduction

```
python3 scripts/verify-148th-kit2-second-host-one-hundred-forty-ninth-host.py \
    <fresh-mirror-of-the-148th-kit-2-payload>
```

The published capture of this kit is `output/second-host-verification.txt`
(the verifier's own stdout; deterministic, subprocess outputs compared by
pinned sha256). Two runs byte-identical.
