# n11 134th host kit 3 (audit-only): structural re-collection audit of the closeout window (82cd61b6, b154f8d2]

Experiment date: 2026-12-05. Long-term lane, 134th host execution, third
kit of the session (kit 1 commit 8c539521; kit 2 commit b154f8d2).
Audit-only profile identical to hosts 104-133 (no compiler toolchain,
no git binary, direct network 403, node + python3 only, GitHub via the
connector API). No measurements were made in this kit and none are
claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The structural layer of the closeout audit of the window
(82cd61b6, b154f8d2] (the carried-over audit-lane item 3): live
pagination-aware re-collection of the 17 commits via the connector
API, per-commit arithmetic, timestamp monotonicity, kit-namespace
isolation, and the pagination fact. Scope honesty: the DEEP layers of
a full closeout-chain audit (unchanged re-execution of the window's
kit scripts, delegation recount into the 132nd kit's embedded pins)
are NOT done here and remain for a later host. The window's right
bound is this session's own kit 2 commit (b154f8d2); this audit kit
itself is outside the window.

## Collection provenance

The RECOL embedded in the kit script was collected live on this
host: list_commits in chain order from HEAD down to the left bound,
plus one get_commit per commit (detail=stats). 986c35fa (the
K1705/K1706 hmirror census) carries 64 files and was collected in 3
pages at perPage=30 (30+30+4); every other commit fits on a single
page (max 39 files, 7a0c8689, at perPage=100). A naive single-page
default collection would have missed 34 of 986c35fa's 64 files; this
window is the largest per-commit file count observed by the audit
lane so far.

## Layers

- **[0] Window shape**: exactly 17 commits in (82cd61b6, b154f8d2],
  first commit b5cc5020 (14:26:44Z), last commit b154f8d2 (17:14:47Z).
- **[1] Arithmetic**: per-commit addsSum == stats.additions 17/17
  exact; 243 path-instances; window addsSum 20854; 0 raw-null file
  entries; 0 commits with an absent stats.additions.
- **[2] Timestamps**: 16/16 transitions strictly increasing in
  list_commits chain order; no exception this window.
- **[3] Kit isolation**: each of the 8 kit commits (0669f8dc 131st
  premeasure, ad043942 132nd closeout, 4ca3d292 133rd k1, 52412a92
  133rd k2, 9414eee0 133rd k3, 8c539521 134th k1, 2e1cf9da 133rd k4,
  b154f8d2 134th k2) touches exactly its own experiment namespace
  plus its own session log. The 9 non-kit commits touch 0 n11 paths
  except the 1 documented exception: b97c0c6b (the 100th-host
  battery-kit README status addendum by the 131st host, 1 path,
  additions 17), documented in its commit message.
- **[4] Pagination fact**: max files in one commit 64 (986c35fa) >
  the 30-per-page default; pagination-aware collection is mandatory
  for this window (extends the connector-get-commit pagination
  audit series, sixth kit 8c539521).
- **[5] Negative controls A-D**: tampered stats.additions, swapped
  timestamps, foreign kit path and dropped documented exception all
  break their checks; untampered baseline clean.

## Result

FAILURES: 0 (verifier run twice, byte-identical output). The window
(82cd61b6, b154f8d2] is structurally clean: arithmetic exact,
timestamps monotonic, kit namespaces isolated, the single cross-kit
touch is the documented battery-status addendum. The deep closeout
layers (kit-script re-executions, 132nd-kit delegation recount)
remain open for a later host.

## Files

- `scripts/closeout-window-structural-audit-134th.py` - the offline
  deterministic verifier (embedded RECOL, layers [0]-[5], FAILURES
  counter, UNKNOWN footer).
- `output/structural-audit.txt` - its output (33 lines).
- `MANIFEST-sha256` - sha256 of every published file in this kit.
