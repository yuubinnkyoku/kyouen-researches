# Session log: n11 audit-15 SHV second-host verification (195th host, nominal)

Build date: 2026-12-07, ~13:5x-14:1xZ. Builder host: this session's
sandbox (Vibe long-term lane, part 4 of the 2026-12-07 session series,
immediately after the 192nd (audit-17 SHV) and 193rd (class-12857
battery) publications).

## Build narrative

- Mirrors fetched banner-sha-verified from live main at head
  `652c7ead` (the 193rd kit part-3 push): 185th kit 5 files +
  audit-15 kit 6 files, 11/11 git blob sha1 exact; capture, dataset
  and live-recol sha256 pins re-verified locally.
- Unmodified 185th driver: 3 runs rc=0, byte-identical (md5
  `74b9f989b9371416d2f2db123fd23966`), byte-identical with the
  published capture (1427 bytes).
- Tamper controls measured BEFORE pinning, each on fresh temp copies
  of both mirrors, fail sets collected from ALL FAIL lines of the
  full output: T1 {1.1, 1.4}, T2 {1.1, 1.2, 1.4, 2.4, 2.5}, T3 {0.2,
  4.1, 4.3, 4.4}, T4 {0.2}, T5 {1.1, 1.3, 1.4, 2.1, 2.2, 2.4, 3.T1,
  3.T3, 3.T4, 3.T5, 4.3}. All rc=1. Identical shape to the 192nd
  kit's measured sets (same driver family).
- Third-host live re-collection: 16 get_commit calls
  (detail=stats, perPage=100 from the start this time - the 192nd
  build's pagination lesson applied). Zero mismatches vs BOTH the
  185th live-recol and the audit-15 dataset on all 16 commits and
  all 153 per-file records; totals 4057/10/153; `08d3866e` 56 files
  single page.
- Census sample: the same 11 paths as the 185th kit, re-fetched at
  the pinned window head `19129fa5`, banner blob sha1 == census pin
  == 185th sample record, 11/11.
- Driver adapted from the 192nd driver (same 23-gate structure);
  stale-token sweep found and fixed two leftover label texts
  ("20 commit shas" -> 16, "19/19" -> 11/11) before the first run.
- Driver: 23 gates, capture fixed point at 3 byte-identical runs;
  capture sha256 `55037bbd694b8bae72dab31a967998a1adf3fb144e7819c5447909fa7990e88c`.

## Parallel-lane state at build time

- 12857 lane: completed 13:41:50Z, published as the 193rd host kit
  (3 commits, fetch-back 70/70).
- 8956 lane: relaunched 13:26Z on this host, progressing r1328+ at
  build time.
- r1254 100M battery: completed on the parallel host at 13:30:16Z
  (third pair node-identical cap=100000000 result=1 nodes=48,952,725;
  BATTERY100M_DONE). Publish belongs to the parallel host.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2, all closure classes remain
UNKNOWN at every point. Audit-only: no verdict consumed, no
measurement made. check.py/build.py not run (no repo checkout in
the verification sandbox; disclosed per convention).
