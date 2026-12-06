# n11 143rd host kit 6: second-host verification of the 138th host kit 3 (audit-only)

## Summary

The 143rd long-term-lane execution, sixth kit of the session. This
kit provides the second-host coverage of the 138th host kit 3
(`n11-136th-kit4-second-host-verification-one-hundred-thirty-eighth-host`,
commit f6ee97bb), which itself was the second-host verification of
the 136th host kit 4 (the session closeout window structural audit
of the window (055eb25e, 89d586db], commit c5a256d9, 3 commits /
20 path-instances). The 140th host kit 1 README carry-over listed
the 138th kits 2-5 and the 139th kit 1 as still without second-host
coverage; this session's kit 5 closed the 138th kit 2 and this kit
closes the 138th kit 3.

Audit-only profile (node + python3 only, GitHub via the connector
API). No measurements; machine-verified arithmetic on published
bytes and re-collected connector facts only. Standard 11x11 empty
board: UNKNOWN at every point of this kit. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

## Verified facts (all 27 gates PASS, driver 2 runs byte-identical)

- **[0] Payload integrity**: the 138th kit 3's 4 published files
  (README.md, output/second-host-verification.txt, the kit
  script, the session log) re-fetched from main on this host are
  sha256-exact against its published MANIFEST-sha256 (4/4).
- **[1] Re-execution of the 138th verifier**: re-run unchanged
  twice on this host, rc=0 both, runs byte-identical and
  byte-identical to the published output/second-host-verification.txt
  (sha256 c0cc096c...).
- **[2] Downstream payload**: the 136th kit 4's 4 published files
  are sha256-exact against its own MANIFEST and against the
  PAYLOAD_SHA256 pins embedded in the 138th verifier (importlib,
  no transcription; 4/4 both ways).
- **[3] Mirror reconstruction**: the 20 window files (the three
  kit namespaces of a783a5b8, 5f2e8c3b, 89d586db plus their
  session logs) re-fetched from main on this host are
  git-blob-sha1-exact against the 20 MIRROR_PINS embedded in the
  138th verifier (20/20, live re-hash).
- **[4] Live re-execution of the 136th window audit (stronger than
  the 138th kit's recorded fact)**: the 136th kit 4 script re-run
  unchanged with the freshly fetched 20-file mirror as
  <repo_root> exits 0 twice; the runs are byte-identical to each
  other and to the published output/structural-audit.txt (sha256
  6c04e6d1...), so every embedded gate of the published window
  audit (input integrity, window structure, kit isolation,
  negative controls) re-PASSes on a third host.
- **[5] Live RECOL equality**: this host's own live re-collection
  of the window (one get_commit per commit, detail=stats,
  perPage=100; shipped raw as output/live-recol.json) is IDENTICAL
  to the LIVE_RECOL embedded in the 138th verifier (importlib, no
  transcription): 3/3 commits equal in sha, timestamp,
  stats.additions, and 20/20 path-instances equal in (path,
  status, additions).
- **[6] Arithmetic re-derivation** from this host's live
  collection: addsSum == stats.additions 3/3, raw window addsSum
  2135, timestamps strictly increasing 18:16:35Z < 18:21:54Z <
  18:39:44Z, all statuses added, deletions 0/absent 3/3.
- **[7] Negative controls**: tampered copies of the 138th verifier
  (bumped stats.additions 741->742, a dropped path-instance, a
  tampered payload pin, a tampered mirror pin) all exit rc=1.

## Honesty

- The 136th kit 4 script resolves its <repo_root> argument relative
  to its own working directory; the kit driver's first draft passed
  a relative path with a different cwd and gates 4.1/4.3 caught it
  (rc=2, missing tree). Fixed by passing the resolved absolute
  path; the published driver passes all gates.
- The 20-file mirror was fetched fresh from main on this host (15
  fetches; 4 of the 20 files were re-verified from this session's
  kit 5 copies, all blob-exact against the same pins, then
  re-hashed from the mirror tree by the driver).
- The re-execution facts are live facts of this host's runs; the
  driver itself is offline and deterministic.

## Contents

- `README.md` (this file)
- `MANIFEST-sha256` (repo-relative, sha256 of the 4 kit payload
  files (README, both outputs, the script) plus the session log;
  the MANIFEST itself is not listed)
- `output/second-host-verification.txt` (driver run, 2 runs
  byte-identical)
- `output/live-recol.json` (this host's raw live re-collection of
  the window: 3 commits with stats and full file lists)
- `scripts/verify-138th-kit3-second-host-one-hundred-forty-third-host.py`
  (offline deterministic driver; usage: `python3 <script>
  <repo_root>` where repo_root mirrors main's layout of the 138th
  kit 3, the 136th kit 4 and the 20 window files)

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (12643,
13758, 14103, 16513 included) remain UNKNOWN at every point of
this kit. This kit audits session-chain integrity and published
arithmetic only; no measurement was made and no verdict was
consumed. All rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner.
