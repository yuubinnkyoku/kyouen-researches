# n11 136th host kit 2 (audit-only): session closeout chain audit of the window (b154f8d2, 055eb25e]

Experiment date: 2026-12-05. Long-term lane, 136th host execution, second
kit of the session (kit 1 commit 055eb25e, the second-host verification of
the 134th kit 3). Audit-only profile identical to hosts 104-135 (no
compiler toolchain, no git binary, direct network 403, node + python3
only, GitHub via the connector API; cgroup 1-core CPU quota and ~1 GB
memory limit). No measurements were made in this kit and none are
claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The structural layer of the closeout audit of the window
(b154f8d2, 055eb25e] (the carried-over audit-lane item named by the
135th host kit 2: "Next closeout window: (b154f8d2, next HEAD]"):
live pagination-aware re-collection of the 9 commits via the
connector API, per-commit arithmetic, timestamp monotonicity,
kit-namespace isolation, the merge-commit double-count fact, and
the pagination fact. Scope honesty: the DEEP layers of a full
closeout-chain audit (unchanged re-execution of the window's kit
scripts, delegation recount into the 132nd kit's embedded pins) are
NOT done here and remain for a later host. The window's right bound
is this session's own kit 1 commit (055eb25e); this audit kit itself
is outside the window.

## Collection provenance

The RECOL embedded in the kit script was collected live on this
host: list_commits in chain order from 055eb25e down to the left
bound, plus one get_commit per commit (detail=stats, perPage=100,
single page per commit; the largest commit, the merge b9811d5e,
carries 71 files < 100). Documented normalizations: connector status
words (added/modified) recorded as first letters (a/m); absent
stats.deletions recorded as 0. The merge at perPage=30 paginates
30+30+11 (live-verified); a naive single-page default collection
would miss 41 of its 71 files.

## Layers

- **[0] Window shape**: exactly 9 commits in (b154f8d2, 055eb25e],
  first commit db91a11b (17:16:59Z), last commit 055eb25e
  (18:13:17Z).
- **[1] Arithmetic**: per-commit addsSum == stats.additions 9/9
  exact; 128 path-instances; raw window addsSum 9672; 0 raw-null
  file entries; 0 commits with an absent stats.additions.
- **[2] Timestamps**: 8/8 transitions strictly increasing in
  list_commits chain order; no exception this window.
- **[3] Kit isolation**: each of the 5 kit commits (66ce4f04 +
  3ba5e5cd, the 134th kit 3 + its fixup, bfe5c166 135th k1,
  da9f22ea 135th k2, 055eb25e 136th k1) touches only its own
  experiment namespace or its own session log; the 66ce4f04 +
  3ba5e5cd pair jointly covers the namespace plus the log (the
  fixup pattern: the original push missed the script and log, the
  fixup added them). The non-kit commits db91a11b (K1709 triangle
  ledger), 95f0d692 (K1709->K1710 renumber), 55534277 (K1709 q6
  addendum) touch 0 n11 paths. The merge b9811d5e is the documented
  exception: 32 n11 paths (28 experiment files within previous-window
  kit namespaces plus the 4 session logs of the same kits).
- **[4] Merge double-count fact**: the merge b9811d5e ("Merge
  remote-tracking branch 'origin/main'") carries 71 files / 3977
  additions that are EXACTLY the union of the 5 second-parent-side
  commits of the previous window (82cd61b6, b154f8d2] (9414eee0,
  8c539521, 2e1cf9da, 7a0c8689, b154f8d2): 71/71 filenames equal in
  both directions, 71/71 per-file additions equal (union derived
  from the 134th kit 3's published embedded RECOL, loaded as a
  module). The merge introduces zero new content. The branch point
  is 428e0941 (db91a11b's parent, live-verified via list_commits),
  so the second-parent side is exactly those 5 commits. The window's
  raw addsSum 9672 therefore double-counts 3977 additions already
  audited in the previous window: the new-content addsSum is
  9672 - 3977 = 5695 and new-content path-instances 128 - 71 = 57.
  Future closeout audits that sum addsSum across windows must not
  add the merge's 3977 twice.
- **[5] Pagination fact**: max files in one commit 71 (the merge) >
  the 30-per-page default; pagination-aware collection is mandatory
  for this window (30+30+11 at perPage=30, live-verified).
- **[6] Negative controls A-E**: tampered stats.additions, swapped
  timestamps, foreign kit path, dropped merge exception and
  tampered merge-union constant all break their checks; untampered
  baseline clean.

## Result

FAILURES: 0 (verifier run twice, byte-identical output). The window
(b154f8d2, 055eb25e] is structurally clean: arithmetic exact,
timestamps monotonic, kit namespaces isolated, and the single
structural novelty, the merge commit, is fully characterized as a
zero-new-content double listing of the previous window's
second-parent side. The deep closeout layers (kit-script
re-executions, 132nd-kit delegation recount) remain open for a later
host.

## Files

- `scripts/session-closeout-chain-audit-one-hundred-thirty-sixth-host.py` -
  the offline deterministic verifier (embedded RECOL + MERGE_UNION,
  layers [0]-[6], FAILURES counter, UNKNOWN footer).
- `output/structural-audit.txt` - its output (42 lines).
- `MANIFEST-sha256` - sha256 of every published file in this kit.
