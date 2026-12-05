# n11 138th host kit 5 (audit-only): second-host verification of the 136th host kit 3

Experiment date: 2026-12-05. Long-term lane, 138th host execution,
fifth kit of the session (kit 1 commit cf0a0a17, kit 2 commit
7c1d6dba, kit 3 commit f6ee97bb, kit 4 commit d34c154f). Audit-only
profile identical to hosts 104-137 (no compiler toolchain, no git
binary, direct network 403, node + python3 only, GitHub via the
connector API). No measurements were made in this kit and none are
claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Second-host verification of the 136th host kit 3 (commit 89d586db,
itself the second-host verification of the 132nd kit, the
session-closeout chain audit of the window (a4303bed, 82cd61b6],
38 commits / 808 path-instances). This was the heaviest carry-over:
the 132nd script embeds 257 git-blob pins and re-executes a
130th->126th cascade (~2 min per run). With this kit, all ten
136th host kits (1-10) now have second-host coverage.

The verified properties:

- **[0] Payload integrity**: the 6 published files re-fetched from
  main are sha256-exact against the published MANIFEST-sha256
  (6/6, session log included; run1/run2 captures mutually
  byte-identical).
- **[1] Mirror reconstruction**: the 132nd kit's five published
  files re-fetched via the connector are git-blob-sha1-exact
  against the 5 pins embedded in the published verifier (5/5, no
  transcription); the 257 pinned paths of the 132nd script were
  re-fetched from main on this host (262 fetches total) and all
  257 verify sha1-exact through the 132nd script's own
  verify_pins, which runs inside the published verifier's
  re-execution here (257/257); the kit's own run1/run2 captures
  were copied into the mirror byte-identically.
- **[2] Re-execution**: the published verifier re-run unchanged
  with the mirror as <repo_root> exits 0 twice (~2 min per run,
  each dominated by a fresh unchanged re-execution of the 132nd
  script); the runs are byte-identical to each other and to the
  published output/second-host-verification.txt (sha256
  5b558130..., 30 lines), so every embedded gate re-PASSes on a
  second host, and the 132nd script gains fresh byte-identical
  executions on a third host.
- **[3] Live re-collection**: this host's own live re-collection
  of the window (a4303bed, 82cd61b6] (independent list_commits
  walk + one get_commit per commit, detail=stats, perPage=100)
  is IDENTICAL to the 132nd script's embedded RECOL / DATES /
  DELETIONS / RAW_NULLS: 38/38 shas in the same chronological
  order, 808/808 path-instances (path, additions) exact and in
  order including the single raw-null (bc03e55007,
  census_m8_s16.part02), stats.additions 38/38 (window adds
  242176, per-commit addsSum == stats.additions 38/38), dates
  38/38 equal to the live committer dates (no author-date
  normalization needed in this window), deletions 24 + 3 on the
  two commits and 0/absent elsewhere.
- **[4] Pagination facts re-verified live** at perPage=30:
  18fda0e7 [30, 12] (42 files), e7f4e4c1 [30, 22] (52),
  e3afa497 [30, 0] (30, the empty-second-page quirk reproduces),
  be38d403 [30, 30, 7] (67), ff13e50b [30 x 14, 11] (431), all
  matching the page-size lists embedded in the 132nd script.
- **[5] Negative controls T1-T6**: a tampered pin, a tampered live
  addition, a dropped path-instance, a tampered payload pin, a
  tampered pagination list and a tampered raw-null all break
  their checks.

## Result

FAILURES: 0 (verifier run three times, byte-identical output). The
136th host kit 3's payload pins, 264-file mirror closure, and every
embedded gate are confirmed by an independent live re-collection,
mirror reconstruction and re-execution on this host. All ten 136th
host kits now have second-host coverage.

## Honesty

- The re-execution and mirror facts ([1]/[2]) are recorded facts of
  this host's runs, embedded as constants; the verifier itself is
  offline and deterministic.
- The 262-file mirror fetch needed 21 batched sandbox calls at ~12
  files per 60 s budget; one early batch of 12 fetches issued via
  Promise.all reported fulfilled but its writes did not persist
  (replay-environment artifact), was detected by the missing-file
  recount, and was re-fetched sequentially with identical sha1s.
  Sequential fetch+write loops only from then on.
- The pagination re-verification at detail=none returns no file
  list (files omitted entirely); the first attempt recorded [0, 0]
  page sizes and was discarded and re-done at detail=stats.
- This window needed no author-date normalization (contrast with
  this session's kit 4): all 38 embedded dates equal the live
  committer dates.

## Files

- `scripts/verify-136th-kit3-second-host-one-hundred-thirty-eighth-host.py` -
  the offline deterministic verifier (embedded payload pins + the
  5 pins132 + LIVE_RECOL of 38 commits / 808 paths + PAGINATION30,
  layers [0]-[5], FAILURES counter, UNKNOWN footer; the trailing
  output-sha256 line covers all lines before itself). Generated by
  a deterministic builder from this host's live collection JSON
  (no hand transcription).
- `output/second-host-verification.txt` - its output (70 lines).
- `MANIFEST-sha256` - sha256 of every published file in this kit.
