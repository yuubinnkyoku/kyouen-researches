# Full-census second-host verification of the 176th host closeout window structural audit 15 (186th host, nominal at build time)

Independent full-census second-host verification of
`research/experiments/n11-closeout-window-structural-audit-15-one-hundred-seventy-sixth-host/`
(closeout window **(fe5ae07c, 19129fa5]**, 16 commits, 153 changed paths
(150 added + 3 modified, the first closeout window with modified paths),
full blob census). Verification-only: no measurement, no verdict
consumption; the standard 11x11 empty board remains UNKNOWN.

**Relation to the 185th host** (f2296596, a parallel session, pushed
12:15:54Z while this session's census re-fetch was already complete):
the 185th kit re-verified a census sample (11/11 blob sha1 exact at
the pinned head, all 3 modified + 8 largest added paths). This kit
re-fetches **all 153 changed paths** at their pinned commit SHAs and
re-hashes them locally with Python hashlib, extending the 185th
sample to 100% census coverage with an independent SHA-1
implementation. The two kits agree on every overlapping fact (mirror
pins, capture md5 4c0213ce, tamper sets, 16/16 commit re-collection);
this kit adds the exhaustive census layer and the digest-pinned
re-derivation data.

## What this host did (2026-12-07 ~12:0x-12:3xZ)

1. **Mirror fetch with zero manual transcription**: all 6 kit files
   (README.md, MANIFEST-sha256, session-log.md, the driver, the
   published capture, the dataset) were fetched from live main via the
   connector (`get_file_contents` -> resource.text -> sandbox write).
   All 6 sha256s match the kit's own MANIFEST-sha256 pins where
   applicable, and all 6 git blob sha1s recomputed locally (Python
   hashlib) match the GitHub directory-listing shas at the published
   kit — end-to-end transport integrity.
2. **Unmodified driver runs**: the mirrored 176th driver ran 3 times in
   a scratch kit layout, rc=0, byte-identical across runs and
   byte-identical with the published capture (sha256
   `e7862e107647c0362c2612a6fbbebf971e5292ae08add8b4149a946793922d4f`,
   md5 `4c0213ceb6fcedfaf7d4aa5e4cc5fa8d`, 29 gate lines: 28 PASS +
   the 12.1 informational digest line, 36 lines total).
3. **Mirror-driver tamper controls re-measured live**: T1 fires exactly
   {3.1, 8.1, 11.4, 11.6}, T2 {2.1, 2.3, 11.3}, T3 {4.1}, T4
   {7.1, 8.1, 9.2, 10.1, 11.6}, T5 {10.1}; all rc=1 — exactly the
   sets published in the 176th README. T4 fires 9.2 (the
   modified-files disclosure gate), not 9.1: the dropped census entry
   is one of the 3 modified paths, so the modified count drops to 2
   while the added-file line gate stays 150/150.
4. **Independent re-derivation from live main** (the new layer this
   kit adds; not a replay of the 176th session's pure-JS pipeline):
   - `list_commits` from 19129fa5 back: exactly 16 commits before the
     boundary fe5ae07c, same shas/dates/order as the dataset.
   - `get_commit detail=stats` for all 16 commits (paginated; commit
     08d3866e carries 56 files and needed 2 pages, the pagination
     pitfall first recorded in the 176th window): stats.additions/
     deletions, dates, message first lines, and all 153 per-file
     (filename, status, additions, deletions) records re-derived —
     16/16 commits and 153/153 per-file records exact vs the dataset
     (zero-vs-null normalized on both sides).
   - **Full blob census re-fetch**: all 153 changed paths (150 added +
     3 modified) fetched at their pinned commit SHAs; git blob sha1
     recomputed locally with Python hashlib (an implementation
     independent of the 176th session's pure-JS SHA-1): **153/153
     exact** (local == connector banner == dataset localBlob ==
     dataset bannerBlob), bytes 153/153 (total **269,204** == dataset
     claim), lineCount 153/153, added-file lineCount == per-file
     additions **150/150**, status 153/153.
   - The re-derived facts ship as
     `output/audit15-sh-rederivation-data.json` (canonical-JSON
     digests: commits
     `59cae0076258d12f065cacd84bbeef715fb7743346888921f343b36ada9ec9ea`,
     census_refs
     `c4ce5a60da003106318e5155b6e0d807417a7f2f06862c8068cf56c1ac4b5a26`)
     so a third host can re-derive from live main and compare.
5. **Independent re-implementation of the audit gate logic** (gate
   group 4 of this kit's driver): window shape, addsSum/delsSum per
   commit, window totals, timestamp monotonicity, status counts, census
   self-consistency, byte total, added-file line counts, raw-null
   count, merge-message count, multi-experiment-namespace count, and
   the audit-15-specific modified-path handling (3 modified census
   entries all blob-verified, excluded from the line gate) — all
   recomputed with this kit's own code path against the mirrored
   dataset, not by trusting the 176th driver.

## Verification kit

- `scripts/verify-audit15-full-census-second-host-one-hundred-eighty-sixth-host.py
  <mirror_kit_dir>`: 37 gates, offline, fail-closed. The mirror kit
  dir must contain the 6 published files in kit layout. 3 runs
  byte-identical, rc=0.
- Own negative controls (in-memory, measured before this README was
  pinned): T1 (mirror README +1 byte) fires {1.1, 1.7}; T2 (mirror
  capture +1 byte) fires {1.5, 1.7, 2.3}; T3 (mirror dataset +1
  newline) fires {1.6, 1.7, 2.3, 2.4} — the live-run layer catches
  dataset tamper through the 12.1 digest line, not just the pin;
  T4 (re-derivation census byte bump) fires {5.3, 5.4}; T5 (mirror
  session-log.md dropped) fail-closes at {0.3}. All rc=1.

## Honest limits

- The mirror pins were re-derived from live main at this session's
  fetch time; the git blob sha comparison verifies content integrity
  of the fetched text end-to-end but does not re-derive shas from a
  git checkout on this host (no repo clone; standing disclosure).
- The re-derivation data file's commit-level records were collected
  with `get_commit detail=stats` (no patch content); per-file
  additions/deletions come from the GitHub stats API, the same source
  the 176th session used — the independence here is host, session,
  fetch, and SHA-1 implementation, not a second stats provider.
- `get_commit` does not return parents; chain order is the
  `list_commits` date order (standing convention).
- The window end 19129fa5 was pinned by the 176th session; commits
  landing after it belong to later windows (19129fa5, fb394c58]
  (audited by the 179th host as audit-16), (fb394c58, 2a6e821a]
  (audited by the 182nd host as audit-17) and the still-open
  (2a6e821a, new HEAD], which remain outside this kit's scope.
- The 185th host kit (f2296596) was published by a parallel session
  mid-flight; this kit does not overwrite or modify it. Its
  live-recol JSON was not re-verified by this host (disclosed); the
  agreement stated above is on the facts both kits publish.
- check.py/build.py not run on this host (no repo clone; standing
  disclosure).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes remain UNKNOWN at all times.
No verdicts consumed; all lane rows remain adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner only. This kit performs
no measurement; nodes/wall_s figures in the verified kit's audited
commits are df-pn bookkeeping owned by their respective lanes.
