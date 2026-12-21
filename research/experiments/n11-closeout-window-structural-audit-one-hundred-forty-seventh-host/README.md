# n11 147th host (audit-only): closeout chain audit of the window (2f90acb9, a630ca6c]

Experiment date: 2026-12-06. Long-term lane, 147th host execution, first
and only kit of the session. Audit-only profile identical to hosts
104-146 (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API). No measurements
were made in this kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The carried-over heavy closeout item: the 143rd gate lane log named
"closeout chain audit window (2f90acb9, new HEAD] remains heavy and
open". This kit audits the fixed window (2f90acb9, a630ca6c]:

- exactly 139 commits, head `a630ca6c` (q5 mu(4,19)=15 second host,
  2026-12-06T05:17:51Z), tail `cf0a0a17` (138th host kit 1,
  2026-12-05T21:09:04Z), exclusive left bound `2f90acb9` (the merge
  audited by the 138th host kit 1);
- 746 path-instances, raw window addsSum 313,245, delsSum 1,760;
- contents: 139th host kits 1-2, 138th host kits 2-5, 140th-143rd
  host kits, the 143rd gate lane completion, the q5 mu(4,19)=15 lane,
  the q8 census lane, K1718-K1727 math lanes and their session logs.

Commits after `a630ca6c` (at least `998ed63f` and `80e3be10`, pushed
during this session's collection by parallel lanes) belong to the
next window and are not audited here. This kit itself is outside the
window.

## Collection provenance (all live, 2026-12-06, via the connector)

- Chain order: list_commits from HEAD (fields sha/commit), window cut
  at the exclusive bound 2f90acb9 (139 entries, position of the bound
  verified).
- Per commit: get_commit detail=stats perPage=100; the largest commit
  carries 95 files < 100, so no commit needed a second page (the
  collection is pagination-aware and checked the 100-file boundary
  condition on every commit).
- Parent adjacency: one sha-scoped list_commits(perPage=2,
  fields=sha) per window commit (139 calls); the second entry is the
  date-next ancestor.
- Ancestry comparison: full pagination walks (perPage=100) of the
  current-HEAD listing and of the tail listing (sha-scoped ancestry
  of cf0a0a17; the walk reached page 105 = 10,500 ancestors and is
  continuing history, not part of the compared range); alignment
  head[i] == tail[i-139] verified byte-exactly over head positions
  [239, 1200): 961 entries identical on both sides.
- Blobs: get_file_contents README.md per kit dir at the
  README-publishing commit ref and at main HEAD.

Documented normalizations (identical to hosts 132nd-146th): absent
per-file deletions recorded as 0 (714 instances, addition-only
convention), absent per-file additions on the two removed files
recorded as 0 (2 instances), absent stats.deletions checked only when
present, connector status words recorded verbatim.

## Layers

- **[0] Window shape**: 139 commits, head a630ca6c, tail cf0a0a17,
  all shas distinct and well-formed, bound excluded.
- **[1] Arithmetic**: 746 path-instances; 139/139 addsSum ==
  stats.additions (present keys); 22/22 delsSum == stats.deletions
  (present keys); 0 commits with file deletions but absent
  stats.deletions; window addsSum 313,245 / delsSum 1,760; statuses
  700 added / 44 modified / 2 removed; exactly 1 empty commit
  (`3f8de0b9`, 0 files, null stats, the disclosed q8 "re-push
  byte-exact" no-op).
- **[2] Timestamps**: committer dates strictly non-increasing down
  the chain (0 violations); author date == committer date 139/139
  (no web-UI author-date normalization needed in this window, unlike
  the 138th kit 4 window).
- **[3] Parents**: 139/139 sha-scoped adjacency: chain[i]'s date-next
  ancestor == chain[i+1], and the tail's next ancestor == 2f90acb9;
  0 merge-prefixed messages. The window is a linear first-parent
  chain with no merge commits.
- **[4] Ancestry**: the head-vs-tail listing comparison over head
  positions [239, 1200) is identical on both sides (961 entries); any
  extra ancestor introduced by the window and dated >=
  2026-11-30T03:00:38Z (ac5a8fe5, tail position 1060) would shift or
  mismatch the compared range and is therefore excluded (insertions
  at head positions [140, 239) are caught by the shift at position
  239). Mid-pin: tail position 599 = 9acfb1d0 at
  2026-12-03T06:15:31Z. The embedded sequence is disjoint from the
  window and the bound.
- **[5] Kit isolation**: 83 commits touch n11 experiment paths, each
  within exactly 1 kit dir (21 unique dirs); 0 commits mix n11 kit
  paths with knowledge items or foreign experiments; all log paths
  well-formed. Single disclosed exception: `44740513` is the in-place
  foreign MANIFEST repair of the 139th kit 2 (exactly 1 file, the
  reconstructed MANIFEST-sha256, message discloses the repair) -
  the same repair the 143rd host kit 3 published and the 141st kit 2
  driver pinned as missing.
- **[6] Blobs**: 21/21 kit README git-blob-sha1 identical at the
  README-publishing commit and at collection-time HEAD (998ed63f):
  no kit README was modified after its in-window publication.
- **[7] Negative controls T1-T8**: tampered per-file addition,
  tampered stats.additions, swapped committer dates, injected
  foreign n11 path, tampered parent sha, tampered blob pin, dropped
  commit, ancestry/window intersection - all detected.

## Result

FAILURES: 0 (verifier run three times, byte-identical output, md5
`304b93df599b8cac409e61a5b9db96a3`, 48 lines). The window
(2f90acb9, a630ca6c] is structurally clean: arithmetic exact,
timestamps monotonic, a linear no-merge chain confirmed at the
parent level and by an ancestry-set comparison an order of magnitude
deeper than any previous closeout audit, kit namespaces isolated
with one disclosed in-place repair, and every kit README
blob-pinned. The next closeout window starts at (a630ca6c, next
HEAD].

## Honesty / incidents

- Host numbering: a parallel hourly session claimed the 146th host
  number at 06:32Z (its kit 1 is the 138th kit 5 second-host
  verification, `80e3be10`). This session renumbered its own kit
  from 146th to 147th before publication; no namespace collision
  occurred (both namespaces verified empty before this push).
- The repo HEAD moved during collection (998ed63f at 06:26:16Z,
  80e3be10 at 06:32:37Z, 14c627ca at 06:32:42Z). The window bounds
  were fixed at collection start; the freshness of the window chain
  at the moved HEAD was re-verified (head listing positions 100-139
  == chain entries 99-138), and the ancestry comparison used the
  HEAD at 998ed63f with the alignment offset 139. The blob head-side
  pins were taken at 998ed63f.
- The tail ancestry walk (sha-scoped from cf0a0a17) was run to page
  105 (10,500 ancestors) before the comparison bound was fixed at
  head positions [239, 1200); pages beyond the compared range are
  not part of the audit record.
- Pre-publication dry runs caught two verifier bugs (a fabricated
  placeholder repair-commit sha replaced by the live one; an
  ancestry index off-by-239 for the mid-pin) - both fixed before
  publication, documented here.
- The empty commit 3f8de0b9 (q8 lane) is a transport-defect re-push
  that turned out byte-exact, i.e. a genuine no-op commit; it is
  characterized, not hidden.

## Files

- `scripts/closeout-window-structural-audit-one-hundred-forty-seventh-host.py` -
  the offline deterministic verifier (embedded COMMITS RECOL with
  746 path-instances, PARENTS, the 961-entry ANCESTRY common
  sequence, BLOBS; layers [0]-[7]; FAILURES counter; UNKNOWN footer;
  the trailing output-sha256 line covers all lines before itself).
- `output/structural-audit.txt` - its output (48 lines).
- `MANIFEST-sha256` - sha256 of the README, the script, the output
  and the session log.
- `research/log/2026-12-06-n11-closeout-window-structural-audit-one-hundred-forty-seventh-host.md`
  (listed in the MANIFEST, published in the same commit).

## Reproduce

```
python3 research/experiments/n11-closeout-window-structural-audit-one-hundred-forty-seventh-host/scripts/closeout-window-structural-audit-one-hundred-forty-seventh-host.py
```

Expected: rc=0, `FAILURES: 0`, stdout byte-identical to
`output/structural-audit.txt` (md5
`304b93df599b8cac409e61a5b9db96a3`, 48 lines). A second host can
additionally re-collect the live facts (chain, per-commit stats,
sha-scoped parents, both ancestry listings, README blob shas) and
compare against the embedded RECOL/PARENTS/ANCESTRY/BLOBS.
