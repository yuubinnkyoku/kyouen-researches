# Session log: 191st host (second-host verification of the 187th kit) — 2026-12-07

## Context

Continuation of the n11 long lane after the 190th host kit (same
session). The 190th kit closed the 180th host kits 1-3 second-host
gap. This kit takes the next unverified verification kit: the 187th
(audit-16 SHV), making the audit-16 chain four hosts deep.

## Timeline (UTC)

- ~13:15 — Mirror-187 (6 files) fetched banner-verified; 6/6 git
  blob sha1 exact. Mirror pins extracted programmatically from the
  187th driver source (M181/M179 tables), then mirror-181 (5 files)
  and mirror-179 (6 files) fetched: 5/5 and 6/6 blob-exact, sha256
  pins all matching the 187th driver's embedded tables.
- ~13:20 — Unmodified 187th-driver reruns: 3 runs rc=0,
  byte-identical (md5 2b4ef88d92247dec30efccd7b37e23d3), and
  byte-identical with the 187th published capture (sha256
  63908fa4..., 29 lines, 21 PASS).
- ~13:25 — 187th-driver tamper controls re-measured: T1 {1.1,1.2},
  T2 {2.1,2.2,3.1,3.3}, T3 {5.3,5.4}, T4 {1.1,1.2,3.1,3.3}, T5
  {0.4} — exactly the published sets, all rc=1.
- ~13:25-13:45 — Live re-derivation of the audit-16 window (fourth
  host): list_commits from fb394c58 (7 commits, order matches the
  187th window pin); get_commit for all 7 (totals 7/64/+4800/-7
  match); census fetch of all 64 changed paths at their commit
  refs in resumable batches of 8-12. One batch hit the sandbox 60 s
  budget after 12 fetches with progress not yet persisted; re-run
  idempotently. Final census: canonical digests a3ec0663... (commits)
  and 24fcf386... (census) both exact vs the 187th pins; blob
  self-consistency 64/64; added lineCount==additions 60/60.
- ~13:45-13:55 — 191st driver written (22 gates, fail-closed,
  --tamper=T1..T5 self controls). First measurement round exposed
  two expectation bugs in the draft (T1 expected 1.3 which the
  in-memory design cannot fire; T5 wrongly routed through the
  single-tampered-run branch although the in-memory census bump
  does not reach the 187th driver) — both fixed before pinning;
  re-measured: T1 {1.1,1.2}, T2 {4.1,4.3}, T3 {2.1,2.2,4.1,4.3},
  T4 {3.1,3.2,4.1,4.3}, T5 {6.3,6.4}, all exact-match.
- ~13:55 — Capture generated (3 runs byte-identical), MANIFEST
  pinned, kit published to main (see the repo log entry for the
  commit and fetch-back).

## Incidents

- Sandbox time budget exceeded once mid-census (disclosed in the
  README honest limits); idempotent re-run resolved it.
- Draft tamper-expectation bugs caught by the measurement loop
  itself before pinning (the fail-closed discipline working as
  designed).

## Epistemic state

Standard 11x11 empty board: UNKNOWN throughout. No verdict
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner only.
