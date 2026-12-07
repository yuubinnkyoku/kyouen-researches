# Second-host verification of the 179th host closeout window structural audit 16 (181st host, nominal at build time)

Independent second-host verification of
`research/experiments/n11-closeout-window-structural-audit-16-one-hundred-seventy-ninth-host/`
(closeout window **(19129fa5, fb394c58]**, 7 commits, 64 changed paths,
full blob census). Verification-only: no measurement, no verdict
consumption; the standard 11x11 empty board remains UNKNOWN.

## What this host did (2026-12-07 ~11:3x-12:2xZ)

1. **Mirror fetch with zero manual transcription**: all 6 kit files
   (README.md, MANIFEST-sha256, session-log.md, the driver, the
   published capture, the dataset) were fetched from live main via the
   connector (`get_file_contents` -> resource.text -> sandbox write).
   All 6 sha256s match the kit's own MANIFEST-sha256 pins where
   applicable, and all 6 git blob sha1s recomputed locally (Python
   hashlib) match the GitHub directory-listing shas at the published
   kit — end-to-end transport integrity.
2. **Unmodified driver runs**: the mirrored 179th driver ran 3 times in
   a scratch kit layout, rc=0, byte-identical across runs and
   byte-identical with the published capture (sha256
   `8cd4873a4e91d443378226bd8c54c7daed4eec54563d227cb661c276ad707a0e`,
   md5 `660c5d9f846dad57f5b868a23ec08b3f`, 29 gate lines: 28 PASS +
   the 12.1 informational digest line, 36 lines total).
3. **Mirror-driver tamper controls re-measured live**: T1 fires exactly
   {3.1, 8.1, 11.4, 11.6}, T2 {2.1, 2.3, 11.3}, T3 {4.1}, T4
   {7.1, 8.1, 9.1, 10.1, 11.6}, T5 {10.1}; all rc=1 — exactly the
   sets published in the 179th README.
4. **Independent re-derivation from live main** (the new layer this
   kit adds; not a replay of the 179th session's pure-JS pipeline):
   - `list_commits` from fb394c58 back: exactly 7 commits before the
     boundary 19129fa5, same shas/dates/order as the dataset.
   - `get_commit detail=stats` for all 7 commits (paginated; all
     single-page): stats.additions/deletions, dates, message first
     lines, and all 64 per-file (filename, status, additions,
     deletions) records re-derived — 7/7 commits and 64/64 per-file
     records exact vs the dataset (zero-vs-null normalized on both
     sides).
   - **Full blob census re-fetch**: all 64 changed paths fetched at
     their pinned commit SHAs; git blob sha1 recomputed locally with
     Python hashlib (an implementation independent of the 179th
     session's pure-JS SHA-1): **64/64 exact** (local == connector
     banner == dataset localBlob == dataset bannerBlob), bytes 64/64
     (total **239,945** == dataset claim), lineCount 64/64, and
     added-file lineCount == per-file additions **60/60**.
   - The re-derived facts ship as
     `output/audit16-sh-rederivation-data.json` (canonical-JSON
     digests: commits
     `a3ec0663fb76c94d318a98a0ad94f91d1e7456664b47a0c35ba7d2b6a77da82d`,
     census_refs
     `24fcf3860916e9a0c9a78715f0dfb3776b415c2333051923c015693ee01d59f6`)
     so a third host can re-derive from live main and compare.
5. **Independent re-implementation of the audit gate logic** (gate
   group 4 of this kit's driver): window shape, addsSum/delsSum per
   commit, window totals, timestamp monotonicity, status counts, census
   self-consistency, byte total, added-file line counts — all
   recomputed with this kit's own code path against the mirrored
   dataset, not by trusting the 179th driver.

## Verification kit

- `scripts/verify-audit16-second-host-one-hundred-eighty-first-host.py
  <mirror_kit_dir>`: 33 gates, offline, fail-closed. The mirror kit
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
  the 179th session used — the independence here is host, session,
  fetch, and SHA-1 implementation, not a second stats provider.
- `get_commit` does not return parents; chain order is the
  `list_commits` date order (standing convention).
- The window end fb394c58 was pinned by the 179th session; commits
  landing after it belong to the next window (fb394c58, new HEAD],
  which remains unaudited by this kit.
- check.py/build.py not run on this host (no repo clone; standing
  disclosure).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes remain UNKNOWN at all times.
No verdicts consumed; all lane rows remain adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner only. This kit performs
no measurement; nodes/wall_s figures in the verified kit's audited
commits are df-pn bookkeeping owned by their respective lanes.
