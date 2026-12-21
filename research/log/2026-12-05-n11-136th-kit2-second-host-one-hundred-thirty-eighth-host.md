# 2026-12-05 n11 136th kit 2 second-host verification 138th host (kit 2)

Long-term lane, 138th host execution, second kit. Audit-only; no
measurement; standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

Second-host verification of the 136th host kit 2 (commit a783a5b8,
the session closeout chain audit of the window (b154f8d2,
055eb25e]). The 137th host covered the 136th host kits 5-10; kits
1-4 had no second-host coverage. This kit closes kit 2.

Live work on this host: the 4 published kit files re-fetched from
main and sha256-verified against the published MANIFEST (4/4,
including the session log); the published script's embedded RECOL
machine-extracted via importlib (no transcription); an independent
live pagination-aware re-collection of the window (9 get_commit
calls, detail=stats, perPage=100; the merge b9811d5e additionally
live-paginated 30+30+11 at perPage=30); the published script
re-run unchanged twice.

## Verified facts (all gates PASS, verifier 3 runs byte-identical)

- Payload integrity 4/4 sha256-exact; published script git blob
  38d3c51a..., log git blob a2c3576e... pinned.
- Live RECOL == published RECOL: 9/9 commits identical in sha,
  timestamp, stats.additions, stats.deletions; 128/128
  path-instances identical in (path, status, additions).
- Re-execution: exit 0 twice, run1 == run2 == published
  output/structural-audit.txt byte-identical (sha256 e07226e9...),
  so every embedded gate of the published kit re-PASSes here.
- Arithmetic re-derivation from the live RECOL: addsSum ==
  stats.additions 9/9, raw window addsSum 9672, timestamps
  strictly increasing 8/8.
- Pagination fact: merge 71 files, single page at perPage=100,
  30+30+11 at perPage=30 (live).
- Negative controls T1-T4 fail-closed.

## Honesty

- The verifier's first draft had a timestamp-direction bug
  (spurious FAIL 3.3 on a correct constant; the RECOL is
  chronological oldest-first and the check required head-down
  order). Fixed before publication; all gates then PASS 3/3 runs.
- The 136th host kits 1, 3 and 4 remain without second-host
  coverage (candidates for a later host).
- Environment: no compiler toolchain, no git binary; direct
  network 403; GitHub via the connector API only.

## Artifacts

- research/experiments/n11-136th-kit2-second-host-verification-one-hundred-thirty-eighth-host/
  (README.md, MANIFEST-sha256, output/second-host-verification.txt,
  scripts/verify-136th-kit2-second-host-one-hundred-thirty-eighth-host.py)

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2, and all closure
classes (12643, 13758, 14103, 16513 included) are UNKNOWN at every
point of this kit. This kit audits session-chain integrity and
published arithmetic only; no measurement was made and no verdict
was consumed.
