# n11 class-5535 battery (213th host kit) independent re-parse verification from published raw transcripts

Experiment date: 2026-12-08 (~01:26-01:4xZ UTC, long-term-lane session).
Point-in-time verification record; **no host ordinal** (same convention
as the class-14295 and class-16686 published-raws re-parses, commits
`c136eb20` / `ef448af2`).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## What was verified

The 213th host kit (`research/experiments/n11-class5535-segment-1671-1725-battery-two-hundred-thirteenth-host/`,
published 2026-12-07 20:18Z, repaired 22:27-22:28Z by
`ab3f49fb`/`57fc8212`/`b04cacd4` after the raw-gate-passes.txt
64KB-truncation incident) claims: 55/55 rows measured (queue rows
1671-1725), 9 WIN / 45 LOSS / 1 INDET, two-implementation agreement
54/54, BAD=0, INDET row r1690 (covered separately by the 211th
indef-100m battery kit).

This kit has a defect history, so this verification goes beyond the
class-16686 re-parse: besides the from-scratch re-parse of the
published raw transcripts, it byte-compares all published output raws
against the lane-local originals on the knowledge mount, and
re-checks **all 69 MANIFEST sha256 pins** (8 root/output files
fetched and hashed directly; 61 input/scripts files verified by
git-blob-sha1 identity between the published blobs and the
lane-local originals plus sha256 pin comparison).

## Result

- **Substantive re-parse: ALL PASS.** MANIFEST pins 8/8 fetched
  sha256-exact (post-repair); published-vs-lane-local output raws
  6/6 byte-identical; queue 55 rows contiguous 1671..1725; gate
  re-parse 55/55 rows with 4/4 node-exact passes per cap (wall_s
  excluded), INDET ladder rule held; k18cal OK (gate 2 passes +
  third prefix); third re-parse 55/55 consistent (A/B node-identical
  for resolved rows, single-A INDET ladders for r1690); results CSV
  cross-check 55/55; tally win=9 [1672, 1692, 1693, 1694, 1696,
  1703, 1704, 1709, 1722] / loss=45 / indef=[1690]; two_impl 54/54;
  all verify-report claims PASS.
- **Defect found and repaired: stale README.md pin.** The published
  MANIFEST pinned README.md as `9f663f3f7618466a...`, but the actual
  README.md (edited in the same `b04cacd4` repair commit that removed
  the truncated-worklist line from the MANIFEST) hashes to
  `d8b0725c96387b3e...`. The repair commit updated README.md and
  MANIFEST-sha256 together but did not re-pin the README line. All
  other 68 pins verified OK (61 input/scripts via git-blob identity
  + sha256 against the lane-local originals, 6 output raws + queue
  byte-verified). Repaired by this session in commit `ad42cc24`
  (single line changed; new MANIFEST sha256
  `3f4be2fd39a54892...`). The pre-repair finding is disclosed in the
  verifier report (`reparse-output.txt`, section [1b]).

## Method notes

- The verifier (`reparse_213kit.py`) is written from scratch and does
  not import or re-run the kit's own assemble/consolidate/verify
  scripts.
- Git-blob identity: for each of the 61 input/scripts files, the
  published blob sha-1 (from the GitHub directory listing at
  `ef448af2`) was compared against a locally recomputed
  `sha1("blob <size>\0" + content)` of the lane-local original;
  equality establishes byte-identity without transferring each file.
- This is a re-parse of published bytes plus mount-local
  cross-checks, not a re-run of the searches.
- check.py / build.py were not run in this session (the repo was not
  fully fetched; convention disclosure as in prior kits). No
  knowledge item was created or changed; the session log records
  the operational facts.

Full machine output: `reparse-output.txt`. Verifier:
`reparse_213kit.py` (expects `src/` with the fetched kit files,
`published-blobs.txt`, and the lane dir on the knowledge mount).
