# Second-host verification of the 181st host kit (audit-16 second-host verification) (187th host, nominal at build time)

Independent second-host verification of
`research/experiments/n11-audit16-second-host-verification-one-hundred-eighty-first-host/`
(the 181st host kit, which itself second-host-verified the 179th
closeout window structural audit 16: window (19129fa5, fb394c58], 7
commits, 64 changed paths, full blob census). This is the first
second-host verification of a second-host verification kit in the
n11 chain (SHV-of-SHV): it re-verifies the 181st kit's mirror pins,
its unmodified driver reruns, its tamper controls, and — the new
layer — re-derives the 181st kit's own live re-derivation from live
main with an independent host, session, fetch, and SHA-1
implementation. Verification-only: no measurement, no verdict
consumption; the standard 11x11 empty board remains UNKNOWN.

## What this host did (2026-12-07 ~12:2x-12:5xZ)

1. **Mirror fetch with zero manual transcription**: all 5 files of
   the 181st kit and all 6 files of the 179th kit (the runtime input
   of the 181st driver) were fetched from live main at HEAD
   `8947dbea` via the connector (`get_file_contents` pinned by
   `sha` -> resource.text -> sandbox write). All 11 git blob sha1s
   recomputed locally (Python hashlib) match the GitHub
   directory-listing shas, and all 11 sha256s match the kits' own
   MANIFEST-sha256 pins where applicable — end-to-end transport
   integrity. The mirror-179 sha256 pins independently recomputed by
   this host equal the MIRROR_SHA256 pins hard-coded in the 181st
   driver (6/6), confirming the 181st session's pins byte-exactly.
2. **Unmodified 181st-driver runs**: the mirrored 181st driver ran 3
   times against the mirrored 179th kit, rc=0, byte-identical across
   runs and byte-identical with the 181st published capture
   (sha256 `f4298040bb7cbaf4241df1959ef5fa7d5b5d4d1d661361e9a7c431a3411c2391`,
   md5 `d8510560c6efe99241c03b4b4b0f5f68`, 40 lines, 34 PASS-bearing
   lines).
3. **181st-driver tamper controls re-measured live**: T1 fires exactly
   {1.1, 1.7}, T2 {1.5, 1.7, 2.3}, T3 {1.6, 1.7, 2.3, 2.4}, T4
   {5.3, 5.4}, T5 fail-closes at {0.3}; all rc=1 — exactly the sets
   published in the 181st README.
4. **Independent live re-derivation of the 181st re-derivation layer**
   (the new layer; not a replay of the 181st session's collection):
   - `list_commits` from fb394c58 back: exactly 7 commits before the
     boundary 19129fa5, same shas/order as the 181st dataset window.
   - `get_commit detail=stats` for all 7 commits: dates, message first
     lines, stats.additions/deletions, and all 64 per-file
     (filename, status, additions, deletions) records re-derived —
     7/7 commits and 64/64 per-file records exact vs the 181st
     dataset (zero-vs-null normalized on both sides).
   - **Full blob census re-fetch**: all 64 changed paths fetched at
     their pinned commit SHAs; git blob sha1 recomputed locally with
     Python hashlib: **64/64 exact** (local == connector banner ==
     181st dataset myBlob == 181st dataset bannerBlob), bytes 64/64
     (total **239,945** == 181st claim), lineCount 64/64, and
     added-file lineCount == per-file additions **60/60**.
   - Canonical-JSON digests recomputed from this host's own records:
     commits `a3ec0663fb76c94d318a98a0ad94f91d1e7456664b47a0c35ba7d2b6a77da82d`,
     census_refs `24fcf3860916e9a0c9a78715f0dfb3776b415c2333051923c015693ee01d59f6`
     — both equal the 181st kit's pinned digests, and this host's
     record lists are canonically byte-equal to the 181st's.
   - The re-derived facts ship as
     `output/audit16-shv-reverification-data.json` (same record shapes
     as the 181st dataset) so a fourth host can re-derive from live
     main and compare.

## Verification kit

- `scripts/verify-audit16-shv-second-host-one-hundred-eighty-seventh-host.py
  <mirror-181-dir> <mirror-179-dir>`: 20 gates, offline, fail-closed.
  Both mirror dirs must be fetched fresh from live main by the
  running host (the 179th mirror is the runtime input of the 181st
  driver, so the kit pins it independently before trusting the rerun
  layer). 3 runs byte-identical, rc=0.
- Own negative controls (measured before this README was pinned; T2/T4
  stage tampered mirror copies on disk so the subprocess layer sees
  them, T1/T3 are in-memory): T1 (mirror-181 README +1 byte) fires
  {1.1, 1.2}; T2 (mirror-179 capture +1 byte) fires {2.1, 2.2, 3.1,
  3.3}; T3 (own reverification census byte bump) fires {5.3, 5.4};
  T4 (mirror-181 dataset +1 newline) fires {1.1, 1.2, 3.1, 3.3}; T5
  (mirror-179 session-log dropped) fail-closes at {0.4}. All rc=1.

## Honest limits

- The mirror pins were re-derived from live main at this session's
  fetch time (HEAD 8947dbea); the git blob sha comparison verifies
  content integrity of the fetched text end-to-end but does not
  re-derive shas from a git checkout on this host (no repo clone;
  standing disclosure).
- The re-derivation data's commit-level records were collected with
  `get_commit detail=stats` (no patch content); per-file
  additions/deletions come from the GitHub stats API, the same
  source the 181st session used — the independence here is host,
  session, fetch, and SHA-1 implementation, not a second stats
  provider.
- `get_commit` does not return parents; chain order is the
  `list_commits` date order (standing convention).
- The 181st kit's own honest limits carry over unchanged (its
  re-derivation covered the window (19129fa5, fb394c58] only; commits
  after fb394c58 belong to later windows).
- check.py/build.py not run on this host (no repo clone; standing
  disclosure).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes remain UNKNOWN at all times.
No verdicts consumed; all lane rows remain adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner only. This kit
performs no measurement; nodes/wall_s figures in the verified kits'
audited commits are df-pn bookkeeping owned by their respective lanes.
