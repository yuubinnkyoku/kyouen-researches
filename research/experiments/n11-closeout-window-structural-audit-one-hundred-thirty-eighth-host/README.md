# n11 138th host kit 1 (audit-only): closeout chain audit of the window (feaf86fb, 2f90acb9]

Experiment date: 2026-12-05. Long-term lane, 138th host execution, first
kit of the session. Audit-only profile identical to hosts 104-137 (no
compiler toolchain, no git binary, direct network 403, node + python3
only, GitHub via the connector API). No measurements were made in this
kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The structural layer plus two deep layers of the closeout audit of
the window (feaf86fb, 2f90acb9] (the carried-over audit-lane item
named by the 137th host kit 3 log: the next closeout window is
(feaf86fb, next HEAD]). The window contains exactly 2 commits:

- `2f90acb9` - merge "Merge remote-tracking branch 'origin/main'"
  (first parent d9dc0d19, second parent feaf86fb), carrying exactly
  the 137th host kit 3 namespace (this lane's own previous commit);
- `d9dc0d19` - the w3q lane's renumber commit: it moved its own
  K1715 item to K1717 because the q7 transfer-matrix lane had
  already published K1715 on main.

Commits after 2f90acb9, if any, belong to the next window and are
not audited here. The left bound feaf86fb is excluded from the
window; this audit kit itself is outside the window.

## Collection provenance

The RECOL embedded in the kit script was collected live on this
host: list_commits in chain order from HEAD down (fields sha/commit),
plus one get_commit per window commit (detail=stats, perPage=100,
single page per commit; the largest commit, the merge, carries 5
files). Sha-scoped list_commits runs established the parent
structure live (from d9dc0d19: d9dc0d19 -> 0adc2e4e -> c8578a77 ->
caaa8302; from feaf86fb: feaf86fb -> caaa8302 -> 979102fc ->
61b3103e), so the branch point is caaa8302 and the merge's first
parent is d9dc0d19 (also implied by the merge diff being exactly
the 137th-kit namespace). Documented normalizations: connector
status words (added/modified/renamed) recorded as first letters
(a/m/r); absent stats.deletions and absent per-file deletions
recorded as 0. Eight get_file_contents blob-SHA fetches (two refs
each) back the blob-level identity facts; the merge's file list was
additionally live-paginated at perPage=2 (2+2+1 = 5).

## Layers

- **[0] Window shape**: exactly 2 commits in (feaf86fb, 2f90acb9].
- **[1] Arithmetic**: per-commit addsSum == stats.additions 2/2 and
  delsSum == stats.deletions 2/2 exact (absent merge deletions
  normalized to 0); 8 path-instances; raw window addsSum 446; 0
  raw-null file entries.
- **[2] Timestamps**: the single transition strictly increasing
  (20:31:36Z -> 20:32:16Z).
- **[3] Kit isolation**: d9dc0d19 touches 0 n11 paths (its 3 paths
  are the w3q experiment README and 2 knowledge items); the merge's
  5 n11 paths are the documented exception: they are exactly the
  left-bound commit feaf86fb's own kit namespace plus its own
  session log.
- **[4] Merge characterization (blob level)**: the merge's 5 files /
  438 additions are exactly feaf86fb's own commit's 5 files / 438
  additions (5/5 filenames equal in both directions, 5/5 per-file
  additions equal), and all 5 files are git-blob-identical at
  2f90acb9 and feaf86fb (live get_file_contents SHA pairs). The
  merge introduces zero new content: the window's new-content
  addsSum is 446 - 438 = 8 and new-content path-instances 8 - 5 =
  3. The first-parent side is preserved: d9dc0d19's 3 files are
  blob-identical at d9dc0d19 and at the merge. Future closeout
  audits that sum addsSum across windows must not add the merge's
  438 twice (it is the left-bound commit's own content).
- **[5] Pagination fact**: max files per commit 5 (the merge) < the
  30-per-page default, so no default-page truncation hazard exists
  in this window; the perPage=2 live run (2+2+1) demonstrates the
  collection is pagination-aware anyway.
- **[6] Renumber consistency (deep layer for d9dc0d19)**: on main
  at 2f90acb9 the K1717 item exists (id K1717) and references K1716;
  K1716 references K1717 (bidirectional); the w3q experiment README
  references K1717 and K1716; the 3 w3q-lane files carry zero stale
  K1715 mentions; the rename source
  K1715-w37-two-cover-and-q47-two-ovoid.md is absent on main (404,
  live); the surviving K1715 item on main is the q7 transfer-matrix
  item (id K1715, title about N(m,24) m=20..30), which d9dc0d19 did
  not touch. The renumber is therefore complete and collision-free
  at the item, relation and README levels.
- **[7] Negative controls T1-T8**: tampered stats.additions,
  tampered stats.deletions, swapped timestamps, foreign n11 kit
  path, dropped merge exception, tampered blob sha, injected stale
  K1715 mention and tampered K1715-title constant all break their
  checks.

## Result

FAILURES: 0 (verifier run three times, byte-identical output). The
window (feaf86fb, 2f90acb9] is structurally clean: arithmetic
exact, timestamps monotonic, kit namespaces isolated, the merge fully
characterized as a zero-new-content re-listing of the left-bound
commit's own kit, and the cross-lane K-number renumber verified
consistent at the blob level. The remaining deep closeout layers
for this window (there are no executable kit scripts inside the
window itself: the merge side is the already second-host-audited
137th kit 3 namespace, and d9dc0d19 is a metadata renumber) are
vacuous; the next closeout window starts at (2f90acb9, next HEAD].

## Files

- `scripts/closeout-window-structural-audit-one-hundred-thirty-eighth-host.py` -
  the offline deterministic verifier (embedded RECOL + FEAF_STATS +
  BLOB_PAIRS + PAGINATION + RENUM, layers [0]-[7], FAILURES counter,
  UNKNOWN footer; the trailing output-sha256 line covers all lines
  before itself).
- `output/structural-audit.txt` - its output (84 lines).
- `MANIFEST-sha256` - sha256 of every published file in this kit.
