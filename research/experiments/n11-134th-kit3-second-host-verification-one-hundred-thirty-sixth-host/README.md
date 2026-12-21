# n11 136th host kit 1: second-host verification of the 134th kit 3 (structural re-collection audit of the closeout window (82cd61b6, b154f8d2])

Experiment date: 2026-12-05. Long-term lane, 136th host execution, first
kit of the session. Audit-only profile identical to hosts 104-135 (no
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

## Target

The 134th host's kit 3 (namespace
`n11-session-closeout-window-structural-audit-one-hundred-thirty-fourth-host`,
commits 66ce4f04 + fixup 3ba5e5cd), the structural re-collection
audit of the 17-commit window (82cd61b6, b154f8d2]. The 135th host
kit 2 carry-over list named its audit content single-host until
re-executed; this kit closes that item.

## Work

- Mirror rebuilt from the connector byte-exactly: the 134th kit 3's
  five published files (script, output, README, MANIFEST, session
  log), each git-blob-sha1-verified locally before any check ran
  (5/5 pins exact).
- The published 134th script re-executed UNCHANGED twice on this
  host (both rc=0, ~0.03 s per run): both captures byte-identical
  to its published output (md5 `30795b8f9b4e530c121dd2be01935150`,
  33 lines) and to each other. The script thereby has four
  byte-identical executions across two hosts.
- Independent live re-collection of the window (82cd61b6,
  b154f8d2] on this host via the connector: list_commits chain
  order from the right bound down to the left bound, plus one
  get_commit per commit (detail=stats, perPage=100, single page
  per commit; the largest commit carries 64 files < 100). The live
  RECOL2 equals the 134th script's embedded RECOL entry by entry:
  17/17 shas, dates, stats.additions; deletions equal after the
  documented absent->0 normalization; 243/243 path-instances
  (filename, status first-letter, additions) exact and in order;
  live per-commit addsSum == stats.additions 17/17; 0 raw-null
  file entries; window addsSum 20854 both.
- The pagination fact re-verified live: 986c35fa at perPage=30
  paginates 30+30+4 = 64 files, matching the embedded MAX_FILES=64.
- Kit verifier (offline, deterministic, layers [0]-[4] with
  negative controls) run three times: all rc=0, FAILURES: 0,
  stdout byte-identical (md5 `20ed599c96ef601e7b9cb9e752ea3fd1`,
  48 lines).

## Layers

- **[0] Input integrity**: 5/5 git blob sha1 pins exact; the 134th
  kit 3's MANIFEST-sha256 entries recount (4/4 sha256); published
  output md5/lines and script md5/lines recount; the 134th script
  loaded as a module satisfies its own structural constants (17
  commits, 243 path-instances, addsSum 20854, addsSum ==
  stats.additions 17/17, 8 kit namespaces, MAX_FILES 64) and its
  own checker baseline is clean.
- **[1] Unchanged re-execution recount**: both captures
  byte-identical to the published output and to each other.
- **[2] Live re-collection recount**: RECOL2 (published as
  `output/recol2-live-136th.json`, sha256
  `72dccec5f162bdd8b1d85380a8bf4d24420dbcaf56188ae9cedc9199f01768b0`)
  equals the embedded RECOL entry by entry under the documented
  normalizations (connector status words vs first letters;
  absent stats.deletions vs 0).
- **[3] Prose-vs-data**: the 134th kit 3's published prose claims
  (README + session log) recount from its published bytes; every
  number in the audited phrases equals the machine-derived value.
- **[4] Negative controls**: tampered blob pin, tampered capture
  byte, tampered RECOL2 entry, tampered pagination constant all
  detected; untampered baseline clean.

## Result

FAILURES: 0. The 134th kit 3's structural audit of the window
(82cd61b6, b154f8d2] is now second-host verified end to end: its
published files are pinned exact, its script re-executes
byte-identically, and its live re-collection reproduces exactly from
an independent host. The window (82cd61b6, b154f8d2] is structurally
clean on two independent live collections.

## Files

- `scripts/verify-134k3-second-host-one-hundred-thirty-sixth-host.py` -
  the offline deterministic verifier (layers [0]-[4], FAILURES
  counter, UNKNOWN footer).
- `output/second-host-verification.txt` - its output (48 lines).
- `output/run1-134k3-unchanged-rerun.out`,
  `output/run2-134k3-unchanged-rerun.out` - the unchanged
  re-execution captures.
- `output/recol2-live-136th.json` - the live re-collection data
  (17 commits, 243 path-instances, pagination fact).
- `MANIFEST-sha256` - sha256 of every published file in this kit.
