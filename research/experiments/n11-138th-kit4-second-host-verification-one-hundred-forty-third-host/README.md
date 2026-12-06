# n11 143rd host kit 7: second-host verification of the 138th host kit 4 (audit-only)

## Summary

The 143rd long-term-lane execution, seventh kit of the session. This
kit provides the second-host coverage of the 138th host kit 4
(`n11-136th-kit1-second-host-verification-one-hundred-thirty-eighth-host`,
commit d34c154f), which itself was the second-host verification of
the 136th host kit 1 (the second-host verification of the 134th
kit 3, the structural re-collection audit of the closeout window
(82cd61b6, b154f8d2], 17 commits / 243 path-instances). The 140th
host kit 1 README carry-over listed the 138th kits 2-5 and the
139th kit 1 as still without second-host coverage; this session's
kits 5-6 closed the 138th kits 2-3 and this kit closes the 138th
kit 4.

Audit-only profile (node + python3 only, GitHub via the connector
API). No measurements; machine-verified arithmetic on published
bytes and re-collected connector facts only. Standard 11x11 empty
board: UNKNOWN at every point of this kit. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

## Verified facts (all 37 gates PASS, driver 2 runs byte-identical)

- **[0] Payload integrity**: the 138th kit 4's 4 published files
  (README.md, output/second-host-verification.txt, the kit
  script, the session log) re-fetched from main on this host are
  sha256-exact against its published MANIFEST-sha256 (4/4).
- **[1] Re-execution of the 138th verifier**: re-run unchanged
  twice on this host, rc=0 both, runs byte-identical and
  byte-identical to the published output/second-host-verification.txt
  (sha256 5e08b270...).
- **[2] Downstream payload**: the 136th kit 1's 7 published files
  (README, the run1/run2 captures, the published output, the
  RECOL2 json, the kit script, the session log) are sha256-exact
  against its own MANIFEST and against the PAYLOAD_SHA256 pins
  embedded in the 138th verifier (importlib, no transcription;
  7/7 both ways); the two run captures carry the same sha256.
- **[3] Mirror reconstruction**: the 134th kit 3's 5 files
  re-fetched from main on this host are git-blob-sha1-exact
  against the 5 MIRROR_PINS (5/5); the 3 run-time inputs are
  sha256-exact against the MIRROR_OUTPUT_SHA256 pins (3/3); 8
  unique mirror paths, none inside the window.
- **[4] Live re-execution of the 136th kit 1 verifier (stronger
  than the 138th kit's recorded fact)**: the 136th kit 1 script
  re-run unchanged with the freshly fetched mirror as
  <repo_root> exits 0 twice; the runs are byte-identical to each
  other and to the published output/second-host-verification.txt
  (sha256 42a5581d...), so every embedded gate of the published
  kit (input integrity, re-execution recount, live re-collection,
  prose-vs-data, negative controls) re-PASSes on a third host.
- **[5] Live RECOL equality with author-date normalization**: this
  host's own live re-collection of the window (one get_commit per
  commit, detail=stats, perPage=100; shipped raw as
  output/live-recol.json) is IDENTICAL to the LIVE_RECOL embedded
  in the 138th verifier (importlib, no transcription): 17/17
  commits equal in sha, date (author dates for the 4 web-UI
  commits 702973f1/fb21a8a3/04bfc9e6/428e0941, committer dates
  otherwise), stats.additions, deletions after absent->0, and
  243/243 path-instances equal in (path, status, additions) and
  in order. The normalization is non-vacuous: exactly 4 commits
  with author != committer dates.
- **[6] Arithmetic re-derivation** from this host's live
  collection: addsSum == stats.additions 17/17, window addsSum
  20854, delsSum 24, 5 commits with real deletions, timestamps
  strictly increasing, first commit b5cc5020, last commit the
  right bound b154f8d2.
- **[7] Pagination fact re-verified live**: commit 986c35fa
  carries 64 files and 2026 additions, and this host's perPage=30
  pagination reproduces the published 30+30+4.
- **[8] Negative controls**: tampered copies of the 138th verifier
  (bumped stats.additions 30->31, a dropped path-instance, a
  tampered payload pin, a tampered mirror pin, swapped author
  dates, a tampered pagination constant) all exit rc=1.

## Honesty

- The 136th kit 1 script reads its run captures by their full
  published filenames; the first mirror assembly used shortened
  local names and the script failed with FileNotFoundError before
  any gate ran. Fixed by placing the captures under their
  published names; the published driver passes all gates.
- The 17-commit live re-collection was collected in three batched
  sandbox calls (6+6+5 commits) and merged; the pagination fact
  for 986c35fa was collected in the same pass.
- The re-execution facts are live facts of this host's runs; the
  driver itself is offline and deterministic.

## Contents

- `README.md` (this file)
- `MANIFEST-sha256` (repo-relative, sha256 of the 4 kit payload
  files (README, both outputs, the script) plus the session log;
  the MANIFEST itself is not listed)
- `output/second-host-verification.txt` (driver run, 2 runs
  byte-identical)
- `output/live-recol.json` (this host's raw live re-collection:
  17 commits with author and committer dates, stats and full file
  lists, plus the 986c35fa pagination fact)
- `scripts/verify-138th-kit4-second-host-one-hundred-forty-third-host.py`
  (offline deterministic driver; usage: `python3 <script>
  <repo_root>` where repo_root mirrors main's layout of the 138th
  kit 4, the 136th kit 1 and the 134th kit 3 with their session
  logs)

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (12643,
13758, 14103, 16513 included) remain UNKNOWN at every point of
this kit. This kit audits session-chain integrity and published
arithmetic only; no measurement was made and no verdict was
consumed. All rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner.
