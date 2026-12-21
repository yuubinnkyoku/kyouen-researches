# n11 143rd host session log (2026-12-06): 138th kit 3 second-host verification

## Context

143rd long-term-lane execution, sixth kit of the session (kits 1-5
published earlier this session: 141st kit 2 verification, 140th
kit 1 verification, 139th kit 2 payload defect in-place repair,
138th kit 1 second-host verification, 138th kit 2 second-host
verification). Continuing the second-host-coverage backlog from
the 140th host kit 1 README carry-over. This kit covers the 138th
kit 3 (the second-host verification of the 136th kit 4, the
closeout window structural audit of (055eb25e, 89d586db]).

## Live work on this host

- Re-fetched the 138th kit 3's 4 published files from main:
  sha256-exact against its MANIFEST (4/4).
- Re-ran the 138th verifier unchanged twice: rc=0 both,
  byte-identical, and byte-identical to the published output
  (sha256 c0cc096c...).
- Re-fetched the 136th kit 4's 4 published files: sha256-exact
  against its own MANIFEST and against the 138th verifier's
  PAYLOAD_SHA256 pins (4/4 both).
- Fetched the 20 window files fresh from main (the three kit
  namespaces of a783a5b8, 5f2e8c3b, 89d586db plus their session
  logs; 15 new fetches, 4 re-verified from this session's kit 5
  copies): all 20 git-blob sha1s exact against the 138th
  verifier's MIRROR_PINS.
- Live re-execution of the 136th kit 4 script with the fresh
  mirror as <repo_root>: rc=0 twice, runs byte-identical and
  byte-identical to the published output/structural-audit.txt
  (sha256 6c04e6d1...). This upgrades the 138th kit's recorded
  re-execution fact to a live third-host re-execution.
- Independent live re-collection of the window: one get_commit
  per commit (detail=stats, perPage=100) for a783a5b8, 5f2e8c3b,
  89d586db. Raw collection shipped as output/live-recol.json.
- Wrote the kit 6 driver (offline, deterministic, argument =
  repo_root) and ran it twice: 27/27 gates PASS, byte-identical
  (md5 7f99206a417ae6e7cb4278d5ef4a83ed).

## Verified facts (kit 6 driver, all gates PASS)

- 138th kit 3 payload integrity 4/4.
- 138th verifier re-execution rc=0, output byte-identical to
  published.
- 136th kit 4 payload 4/4 against both its MANIFEST and the 138th
  verifier's pins.
- 20/20 mirror pins blob-exact on a fresh fetch.
- 136th window audit live re-execution: rc=0 twice, byte-identical
  to published structural-audit.txt.
- Live RECOL == embedded LIVE_RECOL: 3/3 commits in sha,
  timestamp, stats.additions; 20/20 path-instances in (path,
  status, additions).
- Arithmetic: addsSum == stats.additions 3/3, window addsSum 2135,
  timestamps strictly increasing, all statuses added, deletions
  0/absent.
- Negative controls: bumped stats.additions (741->742), dropped
  path-instance, tampered payload pin, tampered mirror pin all
  make the 138th verifier exit 1.

## Honesty

- The driver's first draft passed a relative repo_root with a
  different cwd to the 136th script; gates 4.1/4.3 caught the
  resulting rc=2 and the draft was fixed to pass the resolved
  absolute path before publication. The published driver passes
  all 27 gates.
- One mirror file (the 135th kit 3 session log) was missed in the
  first fetch batch and caught by the pin recount; fetched in a
  follow-up call, blob-exact.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone
root {60,27}, third move {100,108}, S2 and all closure classes
remain UNKNOWN at every point of this session. Audit-only; no
measurement; no verdict consumed; all rows adoption-pending;
WIN/LOSS adjudication belongs to the chain owner.

## Remaining second-host-coverage gaps (carry-over)

138th kit 4 (= 136th kit 1 verification, d34c154f), 138th kit 5
(= 136th kit 3 verification; the heaviest: 264-file mirror and a
~2 min 132nd-script cascade per run), 139th kit 1
(w3q-both-sides-spectrum verification, 21533e19). m=19-side
enumeration regeneration still pending (141st kit holds the m=19
direct guarantee). check.py / build.py not run (no repo clone on
this host).
