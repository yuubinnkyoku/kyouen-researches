# n11 149th host kit 4 (audit-only): second-host verification of the 148th host kit 1 (147th kit 1 second-host, closeout chain audit of (2f90acb9, a630ca6c])

Experiment date: 2026-12-06. Long-term lane, 149th host execution, fourth
kit of the session (kits 1-3 closed the remaining 147th-kit2 /
148th-kit2 / 148th-kit3 second-host gaps; this kit closes the last gap
opened by the parallel 148th host session). Audit-only profile
identical to hosts 104-148. No game-theoretic measurement was made in
this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

The 148th host kit 1 (`n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host`,
commit 2ccc042c), itself the second-host verification of the 147th host
kit 1, the structural closeout chain audit of the fixed window
(2f90acb9, a630ca6c]: 139 commits, 746 path-instances, 961-entry
ancestry agreement, 21 kit README blob pins. With this kit, every kit
published by the 147th and 148th host sessions has second-host
coverage.

## Method

- The 148th kit 1 payload was mirrored from main (4 kit files + its
  session log; all 5 MANIFEST entries sha256-exact; the MANIFEST
  self-hash pinned from this host's own fetch).
- Its unchanged offline driver was re-run twice from the 147th kit 1
  mirror (with the 147th session log provided, as the published
  capture was): rc=0 both runs, byte-identical, byte-identical to the
  published capture (sha256 301c17bd...).
- The window facts were re-collected live from main (collection HEAD
  0f4e1c30, this host's kit 3 commit): head walk 1326 positions
  sha-scoped from 0f4e1c30 (14 pages x 100; the walk is 26 positions
  longer than the 148th's 1300 so its suffix [26,1326) covers the full
  148th walk anchored at 451ff71a), tail walk 1100 positions
  sha-scoped from cf0a0a17, 139 x get_commit detail=stats perPage=100
  (max 95 files, no second page), 139 x sha-scoped list_commits
  perPage=2, 21 kit READMEs fetched at their README-publishing commit
  and at the collection HEAD with the git-blob-sha1 recomputed
  locally. Shipped raw as `output/live-recol-149-kit4.json` (sha256
  8ae03acf...).

## Result

- The unchanged 148th kit 1 driver: rc=0 both runs, byte-identical,
  byte-identical to the publishing host's published capture: all its
  gates reproduce exactly on a third host.
- **Triple agreement on every window dimension**: the 147th kit 1's
  embedded DATA (extracted by importlib from the 147th verifier, zero
  transcription), the 148th kit 1's shipped live re-collection, and
  this host's fresh live re-collection agree field-by-field:
  - chain: 139/139 window shas in the exact embedded order at fresh
    head-walk positions [35,174); bound 2f90acb9 at 174; 998ed63f at
    34; 451ff71a at 26; collection HEAD 0f4e1c30 at 0; the fresh
    suffix [26,1326) equals the 148th's full 1300-position walk;
  - commit records: 139/139 x 3 (sha, committer date, author date,
    stats.additions, stats.deletions including raw nulls, first
    message line) and 746/746 path-instances in order (status,
    additions, deletions including raw nulls, filename); the fresh
    raw records equal the shipped ones with zero normalization - the
    falsy-field omission pattern happened to be identical in both
    collection sessions (recorded as an experimental fact; the
    comparators remain raw, no normalization is applied);
  - parents: 139/139 x 2 scoped[0]==chain and scoped[1]==PARENTS
    (linear no-merge chain confirmed at three collection times);
  - ancestry: the embedded 961-entry ANCESTRY equals the fresh
    head-side [273,1234), the re-verified 148th head-side [247,1208),
    and the tail-side [100,1061); mid-pin 9acfb1d0 at tail[599]; the
    fresh tail walk equals the shipped tail walk 1100/1100;
  - blobs: 21/21 x 2 (dir, README-publishing commit) equal; the
    locally recomputed git-blob-sha1 equals bc at the publishing
    commit and bh at both collection HEADs (no kit README changed
    after the 147th collection).
- Payload integrity of the 148th kit 1: 4/4 kit files + MANIFEST
  (5 entries) + session log sha256-exact vs its published pins.
- FAILURES: 0 across all gates.

## Negative controls

T1 per-file addition tamper, T2 chain sha swap, T3 parent sha tamper,
T4 ancestry sha tamper, T5 blob sha tamper (all on the fresh record),
T6 in-memory tamper of the shipped 148th recol (flagged by the
embedded comparator), T7 on-disk tamper of this kit's shipped recol
(flagged by the sha256 pin): each is detected by the same comparison
functions that produce the [4]-[8] PASSes.

## Reproduction

```
python3 scripts/verify-148th-kit1-second-host-one-hundred-forty-ninth-host.py \
    <mirror-of-the-148th-kit-1-payload> \
    <mirror-of-the-147th-kit-1-payload> \
    <147th-session-log> [<148th-session-log>]
```

The 147th session log (research/log/2026-12-06-n11-closeout-window-structural-audit-one-hundred-forty-seventh-host.md)
is required because the published capture of the 148th driver was
generated with it provided. The published capture of this kit is
`output/second-host-verification.txt` (the verifier's own stdout;
deterministic, two runs byte-identical, sha256 7d2ef5d0...).
