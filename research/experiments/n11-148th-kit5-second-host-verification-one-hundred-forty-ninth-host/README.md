# n11 149th host kit 5 (audit-only): second-host verification of the 148th host kit 5 (merge-bearing closeout chain audit of (23801146, fe859c39])

Experiment date: 2026-12-06. Long-term lane, 149th host execution, fifth
kit of the session. Audit-only profile identical to hosts 104-148. No
game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

The 148th host kit 5 (`n11-closeout-window-structural-audit-4-one-hundred-forty-eighth-host`,
commit fc481cbd): the structural closeout chain audit of the second
merge-bearing window (23801146, fe859c39] - 15 commits = a 10-commit
first-parent spine + 5 side-arm commits, 4 merges (two of them resolving
concurrent-push forks between this 149th session's own kit pushes and the
parallel lanes), 106 path-instances, addsSum 14,744 / delsSum 15, 11 blob
pins at the window head. The window contains this session's own kit 1-3
pushes (42e62ba0, 4055f2a9, 0f4e1c30) as side-arm commits, so this kit
also independently re-verifies the structural integrity of this session's
own earlier pushes.

## Method

- The 148th kit 5 payload was mirrored from main (README, driver, shipped
  dataset JSON: all 3 MANIFEST entries sha256-exact; the published
  capture is not a MANIFEST entry and is pinned separately, disclosed;
  the MANIFEST self-hash pinned from this host's own fetch).
- Its unchanged offline driver was re-run twice from the mirror: rc=0
  both runs, byte-identical, byte-identical to the published capture
  (sha256 358a6c87...).
- The window facts were re-collected live from main: 15 x get_commit
  detail=stats perPage=100, 15 x sha-scoped list_commits perPage=3, head
  walk perPage=25 sha-scoped from fe859c39, bound walk perPage=15
  sha-scoped from 23801146, a current-HEAD walk perPage=30 from ba680fa3
  (this host's kit 4 push), 11 blob pins fetched at fe859c39 with the
  git-blob-sha1 recomputed locally, and 4 x 3-point merge content probes
  re-collected live (absent at the first parent, present at the second
  parent and at the merge). Shipped raw as
  `output/live-recol-149-kit5.json` (sha256 63dd0e4f...).

## Result

- The unchanged 148th kit 5 driver: rc=0 both runs, byte-identical,
  byte-identical to the publishing host's published capture: all its
  gates reproduce exactly on a second host.
- **Triple agreement on every window dimension** (embedded DATA extracted
  by importlib / shipped JSON / this host's fresh collection):
  - window shape: 15 distinct shas, spine(10)+side(5) partition, head
    fe859c39, bound 23801146; spine committer dates strictly decreasing
    toward the bound; author == committer 15/15; all dates distinct;
  - commit records: 15/15 x 3 equal (dates, msg_head, stats, all 106
    path-instances in order under the published zero-value
    normalization); per-file sums == recorded stats 15/15; window
    aggregates re-derived 106 / 14,744 / 15;
  - walks: 15/15 perPage=3 walks equal; spine walk-next links 9/9,
    side-arm links 5/5 (0f4e1c30->c2ffea74, 4055f2a9->17ede095,
    42e62ba0->07d6cacf, 674a23c2->80e5564e, 80e5564e->23801146), bound
    link 0cd1084c->23801146; head walk 25 == shipped; bound walk 15 ==
    shipped; the head walk contains the bound walk prefix at offset 15
    (10 positions compared, deepest bf3e4eeb);
  - merges: 4/4 both parents visible in walk(M, perPage=3); each merge's
    per-file diff re-derived from the fresh records equals the
    second-parent side's net per-file changes (07d6cacf == 80e5564e +
    674a23c2: +3,357/-2 over 24 files; 50493fa5 == 42e62ba0; c2ffea74 ==
    4055f2a9; 43e45348 == 0f4e1c30);
  - probes: 4/4 re-collected live, absent/present/present, byte lengths
    equal, bytes equal;
  - blob pins: 11/11 (path, API sha) equal, API sha == local
    git-blob-sha1 recompute (the pin list includes this session's own
    three kit READMEs).
- **Window closure against further growth**: the current-HEAD walk
  (perPage=30, anchored at this host's kit 4 push ba680fa3) has the
  window head fe859c39 at offset 5, its suffix [5,30) equals the shipped
  head walk exactly, and all 15 window shas appear within it - the
  window is frozen in the current chain.
- FAILURES: 0 across all gates.

## Negative controls

N1 per-file addition tamper, N2 spine date tamper, N3 side-arm link
tamper, N4 merge signature tamper, N5 ancestry position tamper, N6 blob
sha tamper, N7 window aggregate tamper (all in-memory on the fresh
record), N8 on-disk tamper of this kit's shipped recol JSON (flagged by
the sha256 pin): each is detected by the same comparison functions that
produce the [4]-[9] PASSes.

## Reproduction

```
python3 scripts/verify-148th-kit5-second-host-one-hundred-forty-ninth-host.py \
    <mirror-of-the-148th-kit-5-payload>
```

The published capture of this kit is `output/second-host-verification.txt`
(the verifier's own stdout; deterministic, two runs byte-identical,
sha256 3393cce8...).
