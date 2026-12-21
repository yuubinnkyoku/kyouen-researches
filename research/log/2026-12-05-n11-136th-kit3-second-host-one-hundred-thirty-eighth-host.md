# 2026-12-05 n11 136th kit 3 second-host verification 138th host (kit 5)

Long-term lane, 138th host execution, fifth kit. Audit-only; no
measurement; standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

Second-host verification of the 136th host kit 3 (commit 89d586db,
itself the second-host verification of the 132nd kit, the
session-closeout chain audit of the window (a4303bed, 82cd61b6],
38 commits / 808 path-instances). The heaviest carry-over: the
132nd script embeds 257 git-blob pins and re-executes a
130th->126th cascade (~2 min per run). With this kit all ten 136th
host kits have second-host coverage.

Live work on this host: the 6 published kit files re-fetched and
sha256-verified (6/6); the mirror rebuilt via the connector (the
132nd kit's five published files blob-verified 5/5, the 257 pinned
paths re-fetched in 21 batched calls and verified 257/257 through
the 132nd script's own verify_pins, the kit's run1/run2 captures
copied in byte-identically); the published verifier re-run
unchanged twice with the mirror as repo root (~2 min each); an
independent live re-collection of all 38 window commits
(list_commits walk + one get_commit per commit, detail=stats,
perPage=100, ff13e50b in 5 pages); the five multi-page pagination
facts re-verified live at perPage=30 (24 page calls).

## Verified facts (all gates PASS, verifier 3 runs byte-identical)

- Payload integrity 6/6 sha256-exact (run1/run2 mutually
  byte-identical).
- Mirror reconstruction: 5/5 pins132 blob-exact, 257/257 script
  pins sha1-exact, 2 captures byte-identical.
- Re-execution: exit 0 twice, byte-identical runs, byte-identical
  with the published output (sha256 5b558130..., 30 lines); each
  run re-executes the 132nd script unchanged, so it gains fresh
  byte-identical executions on a third host.
- Live RECOL == 132nd embedded RECOL/DATES/DELETIONS/RAW_NULLS:
  38/38 shas in order, 808/808 (path, additions) pairs identical
  incl. the raw-null (bc03e55007 census_m8_s16.part02), window
  adds 242176, addsSum == stats.additions 38/38, dates == live
  committer dates 38/38 (no author-date normalization needed),
  deletions 7b30ae4a:24 + 712228f1:3.
- Pagination live at perPage=30: 18fda0e7 [30,12], e7f4e4c1
  [30,22], e3afa497 [30,0] (empty-second-page quirk reproduces),
  be38d403 [30,30,7], ff13e50b [30 x 14, 11] = 431 files.
- Negative controls T1-T6 fail-closed.

## Environment lessons (recorded for future hosts)

- Parallel tool calls via Promise.all in the sandbox report
  fulfilled but their file writes do not persist; use sequential
  fetch+write loops (detected by missing-file recount, re-fetched
  with identical sha1s, no data lost).
- get_commit at detail=none omits the file list entirely; use
  detail=stats for pagination recounts.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2, and all closure
classes (12643, 13758, 14103, 16513 included) are UNKNOWN at every
point of this kit. This kit audits session-chain integrity and
published arithmetic only; no measurement was made and no verdict
was consumed.

## Artifacts

- research/experiments/n11-136th-kit3-second-host-verification-one-hundred-thirty-eighth-host/
  (README.md, MANIFEST-sha256, output/second-host-verification.txt,
  scripts/verify-136th-kit3-second-host-one-hundred-thirty-eighth-host.py)
