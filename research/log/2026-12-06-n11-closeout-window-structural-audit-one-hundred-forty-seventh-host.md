# 2026-12-06 n11 closeout window structural audit (147th host)

Standard 11x11, long-term lane. The carried-over heavy closeout item
(the 143rd gate lane log: "closeout chain audit window (2f90acb9,
new HEAD] remains heavy and open") is closed for the fixed window
(2f90acb9, a630ca6c]: 139 commits, 746 path-instances, raw window
addsSum 313,245 / delsSum 1,760. FAILURES: 0.

## Resume point

Session start ~05:49Z. Latest main HEAD at start a630ca6c (q5
mu(4,19)=15 second host, 05:17:51Z); the 143rd gate lane had
published the gate battery rows 545-703 completion at 04:40Z. The
window (2f90acb9, a630ca6c] contains the 139th host kits 1-2, the
138th host kits 2-5, the 140th-143rd host kits, the gate lane
completion, the q5 mu lane, the q8 census lane and the K1718-K1727
math lanes.

## What was audited (audit-only, no measurements)

1. Live re-collection: chain order (list_commits from HEAD, bound
   position verified), per-commit get_commit detail=stats perPage=100
   (139 calls; max files per commit 95, no second page needed
   anywhere), sha-scoped parent adjacency per commit (139 calls),
   full pagination walks of the current-HEAD and tail (ancestry of
   cf0a0a17) listings, and README blob shas for all 21 kit dirs at
   the publishing commit and at HEAD.
2. Offline verifier (embedded RECOL/PARENTS/ANCESTRY/BLOBS), layers
   [0]-[7], negative controls T1-T8, run three times byte-identical
   (md5 304b93df599b8cac409e61a5b9db96a3, 48 lines, FAILURES: 0).

## Findings

- Arithmetic exact: 139/139 addsSum == stats.additions, 22/22
  delsSum == stats.deletions, 0 raw-null anomalies beyond the
  documented 714 null per-file deletions + 2 null (removed)
  additions.
- Timestamps strictly non-increasing; author == committer dates
  139/139 (no author-date normalization needed, unlike the 138th
  kit 4 window).
- The window is a linear first-parent chain: 139/139 sha-scoped
  parent adjacency, 0 merge-prefixed messages, and the head-vs-tail
  ancestry comparison (961 positions) excludes any extra ancestor
  dated >= 2026-11-30T03:00:38Z. This is the first closeout audit
  with an ancestry-set comparison layer.
- Kit isolation holds: 83 commits touch n11 kit paths within
  exactly 1 dir each (21 unique dirs); the single cross-dir commit
  is the disclosed in-place repair 44740513 (139th kit 2
  MANIFEST reconstruction, previously published as the 143rd host
  kit 3).
- 21/21 kit READMEs blob-identical from their in-window publication
  to collection-time HEAD: no kit README was silently modified.
- 1 empty commit characterized: 3f8de0b9 (q8 lane re-push that
  turned out byte-exact, a genuine no-op).
- 2 removed files (K1726 stale families-t12000 outputs) and 44
  modified files (fixups, checkpoint markers, log addenda) are all
  within their own lanes' namespaces.

## Failures (honest record)

- Host numbering collision with a parallel hourly session: the
  parallel session claimed the 146th host number at 06:32Z (its
  kit 1 = 138th kit 5 second-host verification, 80e3be10). This
  session renumbered to 147th before publication; both namespaces
  were verified empty before the push.
- The repo HEAD moved during collection (998ed63f 06:26:16Z,
  80e3be10 06:32:37Z, 14c627ca 06:32:42Z). Window bounds were fixed
  at collection start; the chain freshness at the moved HEAD was
  re-verified and the ancestry comparison re-aligned (offset 139).
  No data discarded.
- The tail ancestry pagination walk was run to page 105 (10,500
  ancestors) before the comparison bound was fixed; the overshoot
  is not part of the audit record (disclosed in the README).
- Two pre-publication verifier bugs caught by dry runs: a
  placeholder repair-commit sha (replaced by the live
  44740513902300b732bc3d0989c490a471ea7527) and an ancestry
  mid-pin index off-by-239. Both fixed before publication.
- run_typescript effect budget (128) and the 60s time budget
  required the collection to be split into ~40 resumable batches
  with state on the knowledge mount; one batch hit the effect
  budget mid-loop and was restructured (dir listing instead of
  per-file existence checks). No data lost.

## Publication

Experiment dir
`research/experiments/n11-closeout-window-structural-audit-one-hundred-forty-seventh-host/`
(README + MANIFEST-sha256 + scripts/closeout-window-structural-audit-one-hundred-forty-seventh-host.py +
output/structural-audit.txt) plus this session log, one commit.
Push payload read via chunked reads and git-blob-sha1 verified
in-pipeline before push; fetch-back verified after push.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2, all closure classes (12643/13758/14103/16513):
UNKNOWN at all times. All rows remain adoption-pending scratch;
WIN/LOSS rulings remain with the chain owner; nodes/wall_s are
df-pn bookkeeping. No verdict is consumed by this audit.

## Next candidates

- The next closeout window is (a630ca6c, next HEAD] (currently
  998ed63f, 80e3be10, 14c627ca + this kit + whatever parallel
  lanes push next).
- Remaining second-host gaps named by earlier lanes: 139th kit 1
  (w3q spectrum MIP, needs a HiGHS-capable host class); the 138th
  kit 5 gap was closed by the parallel 146th host session at
  06:32Z.
- 147th kit 1 itself is single-host: its live re-collection
  (chain, stats, parents, ancestry listings, blob pins) is the
  natural second-host work item.
