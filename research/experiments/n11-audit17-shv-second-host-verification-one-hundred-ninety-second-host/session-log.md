# Session log: n11 audit-17 SHV second-host verification (192nd host, nominal)

Build date: 2026-12-07, ~13:26-13:5xZ. Builder host: this session's
sandbox (Vibe long-term lane, part 4 of the 2026-12-07 session series).

## Build narrative

- Mirrors fetched banner-sha-verified from live main at head
  `ff649be5` (the 191st kit push): 183rd kit 5 files + audit-17 kit
  6 files, 11/11 git blob sha1 exact against the GitHub listing /
  183rd driver pins; capture, dataset and live-recol sha256 pins
  re-verified locally.
- Unmodified 183rd driver: 3 runs rc=0, byte-identical (md5
  `123da6d6c648688efcda57f72c3c0a14`), byte-identical with the
  published capture (1428 bytes).
- Tamper controls measured BEFORE pinning, each on fresh temp copies
  of both mirrors, fail sets collected from ALL FAIL lines of the
  full output (gate-ordering lesson applied):
  T1 {1.1, 1.4}, T2 {1.1, 1.2, 1.4, 2.4, 2.5}, T3 {0.2, 4.1, 4.3, 4.4},
  T4 {0.2}, T5 {1.1, 1.3, 1.4, 2.1, 2.2, 2.4, 3.T1, 3.T3, 3.T4, 3.T5,
  4.3}. All rc=1.
- Third-host live re-collection: 20 get_commit calls (detail=stats).
  BUILD INCIDENT (caught and fixed before pinning): the first pass
  omitted perPage and the default page truncated `edd3b647` to 30 of
  its 56 files (window totals 173/199) - exactly the audit-15
  pagination pitfall the 183rd kit documents. Re-fetched with
  perPage=100: 56 files, totals 10800/24/199, zero mismatches vs
  BOTH the 183rd live-recol and the audit-17 dataset on all 20
  commits and all 199 per-file records.
- Census sample: the same 19 paths as the 183rd kit, re-fetched at
  the pinned window head `2a6e821a`, banner blob sha1 == census pin
  == 183rd sample record, 19/19.
- Driver: 23 gates, capture fixed point at 3 byte-identical runs;
  capture sha256 `8930ef14cabdd8a7d394841649f1ecb27ba2a7ce567185ce66da8e769bae4a81`.

## Parallel-lane state at build time

- 12857 lane (164th): relaunched 13:26Z on this host after a
  driver death (parallel-host environment reset suspected); at
  build time progressing r1286-r1287 (final rows).
- 8956 lane (165th): relaunched 13:26Z; progressing r1321-r1322.
- r1254 100M battery: running on the parallel host (gate 4/4
  node-exact result=1 nodes=40839599 at 13:19:33Z; third A/B pair
  next). Not touched on this host.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2, all closure classes remain
UNKNOWN at every point. Audit-only: no verdict consumed, no
measurement made. check.py/build.py not run (no repo checkout in
the verification sandbox; disclosed per convention).
