# 2026-12-05 n11 136th kit 4 second-host verification 138th host (kit 3)

Long-term lane, 138th host execution, third kit. Audit-only; no
measurement; standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

Second-host verification of the 136th host kit 4 (commit c5a256d9,
the session closeout window structural audit of the window
(055eb25e, 89d586db], commits a783a5b8 / 5f2e8c3b / 89d586db).
This session's kit 2 closed the 136th kit 2; this kit closes the
136th kit 4. The 136th host kits 1 and 3 remain unverified.

Live work on this host: the 4 published kit files re-fetched and
sha256-verified (4/4); the 20 pinned window files re-fetched via
the connector into a mirror tree and git-blob-sha1-verified
against the published script's 20 pins (20/20); the published
script re-run unchanged twice with the mirror as repo root; an
independent live re-collection of the 3 window commits.

## Verified facts (all gates PASS, verifier 3 runs byte-identical)

- Payload integrity 4/4 sha256-exact.
- Mirror reconstruction 20/20 git-blob-sha1-exact (the 60 s
  sandbox budget cut the first fetch pass at 15/20 files; second
  pass completed it; disclosed).
- Re-execution: exit 0 twice, byte-identical runs, byte-identical
  with the published output (sha256 6c04e6d1...), so every
  embedded gate re-PASSes here.
- Live RECOL == published RECOL: 3/3 commits identical in sha,
  timestamp, stats.additions; 20/20 path-instances identical in
  (path, status, additions); deletions absent (normalized 0).
- Arithmetic: addsSum == stats.additions 3/3, window addsSum
  2135, timestamps strictly increasing, all statuses added.
- Negative controls T1-T4 fail-closed.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2, and all closure
classes (12643, 13758, 14103, 16513 included) are UNKNOWN at every
point of this kit. This kit audits session-chain integrity and
published arithmetic only; no measurement was made and no verdict
was consumed.

## Artifacts

- research/experiments/n11-136th-kit4-second-host-verification-one-hundred-thirty-eighth-host/
  (README.md, MANIFEST-sha256, output/second-host-verification.txt,
  scripts/verify-136th-kit4-second-host-one-hundred-thirty-eighth-host.py)
