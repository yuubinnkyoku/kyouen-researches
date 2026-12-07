# 2026-12-07 n11 audit-15 full-census second-host verification (186th host)

Session: scheduled long-lane run, resumed from compaction handoff.
Audit-only: no measurement, no verdict consumption; the standard 11x11
empty board remains UNKNOWN throughout.

## What was done

- Resumed the audit-15 (176th host) second-host verification at census
  91/153. Completed the census re-fetch in 5 resume-safe batches of 13
  (refs/ directory counted before each batch; one batch call had a
  path typo that fail-closed harmlessly and was re-run). 153/153 refs
  + banners, zero nulls.
- Full census verification with Python hashlib (independent of the
  176th session's pure-JS SHA-1): 153/153 git blob sha1 exact (local
  hash == connector banner == dataset localBlob == dataset bannerBlob),
  bytes 153/153 (sum 269,204 == totals.census_bytes), lineCount 153/153,
  status 153/153, worklist-vs-dataset order alignment 0 mismatches.
- Live re-derivation: list_commits 16 commits exact order; per-commit
  stats/date/message and 153 per-file records 16/16 exact vs dataset
  (08d3866e = 56 files = 2 pages, pagination handled).
- Built output/audit15-sh-rederivation-data.json with canonical-JSON
  digests (commits 59cae007..., census_refs c4ce5a60...) and the 7-key
  totals subset.
- 37-gate driver written (181st-host pattern adapted to audit-15 pins;
  section 4 extended with raw-null, merge, multi-NS, and the
  audit-15-specific modified-path gates). All 37 gates PASS against
  the mirror; fixed-point 3-run byte-identical capture (sha256
  541795342224213da0beb4251fed998a2d814c97afb7f28e620ee5b63ff6cb6a).
- Own negative controls measured before pinning: T1 {1.1, 1.7},
  T2 {1.5, 1.7, 2.3}, T3 {1.6, 1.7, 2.3, 2.4}, T4 {5.3, 5.4},
  T5 {0.3}; all rc=1. Mirror-driver tamper sets re-measured live and
  identical to the 176th published sets (T4 fires 9.2, the
  modified-files disclosure gate, not 9.1).

## Race with a parallel session

- This kit was built as the 185th candidate. At 12:15:54Z a parallel
  session pushed f2296596 as the 185th host: the same audit-15
  second-host verification, but with a census sample (11/11) rather
  than the full re-fetch. Per the standing no-conflict rule this kit
  does not overwrite it and publishes instead as the 186th host under
  a distinct directory, extending the 185th sample to 100% census
  coverage. All overlapping facts agree between the two kits (mirror
  pins, capture md5 4c0213ce, tamper sets, 16/16 commit re-collection).
- Host ordinals observed in flight: 183rd (cf83b256, audit-17 SH),
  184th (f18fabae/70a36cd2/955cdcff, audit-17 cross-method), 185th
  (f2296596, audit-15 SH sample), 183rd repair (61d25a4c).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes remain UNKNOWN. No verdicts
consumed; WIN/LOSS adjudication belongs to the chain owner only.
