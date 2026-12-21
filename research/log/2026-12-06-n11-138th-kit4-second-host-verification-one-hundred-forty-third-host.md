# n11 143rd host session log (2026-12-06): 138th kit 4 second-host verification

## Context

143rd long-term-lane execution, seventh kit of the session (kits
1-6 published earlier this session: 141st kit 2 verification,
140th kit 1 verification, 139th kit 2 payload defect in-place
repair, 138th kits 1/2/3 second-host verifications). Continuing the
second-host-coverage backlog from the 140th host kit 1 README
carry-over. This kit covers the 138th kit 4 (the second-host
verification of the 136th kit 1, itself the second-host
verification of the 134th kit 3, window (82cd61b6, b154f8d2]).

## Live work on this host

- Re-fetched the 138th kit 4's 4 published files from main:
  sha256-exact against its MANIFEST (4/4).
- Re-ran the 138th verifier unchanged twice: rc=0 both,
  byte-identical, and byte-identical to the published output
  (sha256 5e08b270...).
- Re-fetched the 136th kit 1's 7 published files (README, run1/
  run2 captures, published output, recol2-live-136th.json, script,
  session log): sha256-exact against its own MANIFEST and against
  the 138th verifier's PAYLOAD_SHA256 pins (7/7 both).
- Re-fetched the 134th kit 3's 5 files: git-blob-sha1-exact
  against the 5 MIRROR_PINS (5/5).
- Live re-execution of the 136th kit 1 script with the fresh
  mirror as <repo_root>: rc=0 twice, runs byte-identical and
  byte-identical to the published output (sha256 42a5581d...).
  This upgrades the 138th kit's recorded re-execution fact to a
  live third-host re-execution.
- Independent live re-collection of the window: one get_commit
  per commit (detail=stats, perPage=100) for all 17 commits, in
  three batched calls; the pagination fact for 986c35fa
  re-verified live at perPage=30 (30+30+4). Raw collection
  shipped as output/live-recol.json (both author and committer
  dates recorded).
- Wrote the kit 7 driver (offline, deterministic, argument =
  repo_root) and ran it twice: 37/37 gates PASS, byte-identical
  (md5 fe11f2caacc79b53f0ceda38d0437e23).

## Verified facts (kit 7 driver, all gates PASS)

- 138th kit 4 payload integrity 4/4.
- 138th verifier re-execution rc=0, output byte-identical to
  published.
- 136th kit 1 payload 7/7 against both its MANIFEST and the 138th
  verifier's pins; run1 == run2 captures.
- 134th kit 3 mirror 5/5 blob-exact; 3 run-time inputs 3/3
  sha256-exact; 8 unique mirror paths, none in the window.
- 136th kit 1 verifier live re-execution: rc=0 twice,
  byte-identical to published.
- Live RECOL == embedded LIVE_RECOL: 17/17 commits in sha, date
  (author-date normalization for the 4 web-UI commits,
  non-vacuous), stats.additions, deletions after absent->0;
  243/243 path-instances in (path, status, additions) and in
  order.
- Arithmetic: addsSum == stats.additions 17/17, window addsSum
  20854, delsSum 24, 5 commits with real deletions, timestamps
  strictly increasing.
- Pagination: 986c35fa 64 files / 2026 adds; live perPage=30
  gives 30+30+4.
- Negative controls T1-T6: bumped addition, dropped
  path-instance, tampered payload pin, tampered mirror pin,
  swapped author dates, tampered pagination constant all make
  the 138th verifier exit 1.

## Honesty

- The first mirror assembly placed the run captures under
  shortened local filenames; the 136th script failed with
  FileNotFoundError before any gate ran. Fixed by using the
  published filenames; the published driver passes all gates.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone
root {60,27}, third move {100,108}, S2 and all closure classes
remain UNKNOWN at every point of this session. Audit-only; no
measurement; no verdict consumed; all rows adoption-pending;
WIN/LOSS adjudication belongs to the chain owner.

## Remaining second-host-coverage gaps (carry-over)

138th kit 5 (= 136th kit 3 verification; the heaviest: 264-file
mirror and a ~2 min 132nd-script cascade per run) and 139th kit 1
(w3q-both-sides-spectrum verification, 21533e19). m=19-side
enumeration regeneration still pending (141st kit holds the m=19
direct guarantee). check.py / build.py not run (no repo clone on
this host).
