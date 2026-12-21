# n11 143rd host kit 5: second-host verification of the 138th host kit 2 (audit-only)

## Summary

The 143rd long-term-lane execution, fifth kit of the session. This
kit provides the second-host coverage of the 138th host kit 2
(`n11-136th-kit2-second-host-verification-one-hundred-thirty-eighth-host`,
commit b9811d5e-neighborhood window member), which itself was the
second-host verification of the 136th host kit 2 (the session
closeout chain audit of the window (b154f8d2, 055eb25e], commit
a783a5b8, 9 commits / 128 path-instances / a 71-file merge
b9811d5e). The 140th host kit 1 README carry-over listed the 138th
kits 2-5 and the 139th kit 1 as still without second-host coverage;
this kit closes the 138th kit 2.

Audit-only profile (node + python3 only, GitHub via the connector
API). No measurements; machine-verified arithmetic on published
bytes and re-collected connector facts only. Standard 11x11 empty
board: UNKNOWN at every point of this kit. All rows
adoption-pending; no verdict consumed; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.

## Verified facts (all 24 gates PASS, driver 2 runs byte-identical)

- **[0] Payload integrity**: the 138th kit 2's 4 published files
  (README.md, output/second-host-verification.txt, the kit script,
  the session log) re-fetched from main on this host are
  sha256-exact against its published MANIFEST-sha256 (4/4). The two
  git-blob pins embedded in the 138th verifier
  (PUBLISHED_SCRIPT_BLOB 38d3c51a..., PUBLISHED_LOG_BLOB
  a2c3576e...) refer to the 136th kit 2's script and session log;
  this host's re-fetched copies re-hash to exactly those blob shas,
  and a live API fetch on this host reported the same two blob
  shas.
- **[1] Re-execution**: the 138th verifier re-run unchanged on this
  host exits 0 and its output is byte-identical to the published
  output/second-host-verification.txt (sha256 a60627ba...).
- **[2] Window shape**: this host's own live sha-scoped
  re-collection (shipped raw as output/live-recol.json) confirms
  the window (b154f8d2, 055eb25e] contains exactly the 9 collected
  commits (chain from 055eb25e reaches b154f8d2 in 10 steps).
- **[3] Triple RECOL equality**: this host's live re-collection is
  IDENTICAL to both the published PUB_RECOL (the 136th kit's
  collection) and the published LIVE_RECOL (the 138th kit's own
  collection), imported from the published script via importlib
  with no transcription: 9/9 commits equal in sha, timestamp,
  stats.additions, stats.deletions, and 128/128 path-instances
  equal in (path, status, additions). Three independent hosts'
  collections agree on every field.
- **[4] Arithmetic re-derivation** from this host's live
  collection: addsSum == stats.additions 9/9, raw window addsSum
  9672, timestamps strictly increasing 8/8, raw window delsSum 43
  (stats level; per-file instances carry additions only), status
  alphabet {a, m, r}.
- **[5] Pagination**: the merge b9811d5e carries 71 files at
  perPage=100; this host's live perPage=30 pagination reproduces
  the published 30+30+11.
- **[6] Downstream payload pins**: the 136th kit 2's 4 payload
  files re-fetched from main on this host are sha256-exact against
  the PINS embedded in the 138th verifier (4/4; the 138th kit's
  gate [0] claim re-verified on a third host).
- **[7] Negative controls**: a bumped stats.additions (1254 ->
  1255, both RECOLs), a dropped path-instance (both RECOLs), and a
  tampered re-run output sha each make the 138th verifier exit 1.

## Contents

- `README.md` (this file)
- `MANIFEST-sha256` (repo-relative, sha256 of the 4 kit payload
  files (README, both outputs, the script) plus the session log;
  the MANIFEST itself is not listed)
- `output/second-host-verification.txt` (driver run, 2 runs
  byte-identical)
- `output/live-recol.json` (this host's raw live re-collection:
  chain, 9 commits with stats and full file lists, merge
  pagination, collection method notes)
- `scripts/verify-138th-kit2-second-host-one-hundred-forty-third-host.py`
  (offline deterministic driver; usage: `python3 <script>
  <repo_root>` where repo_root mirrors main's research/ layout of
  the 138th kit 2, the 136th kit 2 and their session logs)

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (12643,
13758, 14103, 16513 included) remain UNKNOWN at every point of
this kit. This kit audits session-chain integrity and published
arithmetic only; no measurement was made and no verdict was
consumed. All rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner.
