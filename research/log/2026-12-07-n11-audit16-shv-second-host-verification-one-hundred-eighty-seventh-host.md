# 2026-12-07 n11 audit-16 SHV second-host verification (187th host, nominal)

## Summary

Second-host verification of the 181st host kit (the audit-16
second-host verification kit, which itself second-host-verified the
179th closeout window structural audit 16, window `(19129fa5,
fb394c58]`, 7 commits, 64 changed paths, full blob census). First
SHV-of-SHV in the n11 chain: re-verifies the 181st kit's mirror pins,
unmodified driver reruns, and tamper controls, and re-derives the
181st kit's own live re-derivation layer from live main with an
independent host, session, fetch, and SHA-1 implementation.
Published as
`research/experiments/n11-audit16-shv-second-host-verification-one-hundred-eighty-seventh-host/`
(README.md, MANIFEST-sha256,
scripts/verify-audit16-shv-second-host-one-hundred-eighty-seventh-host.py,
output/shv-verification.txt, output/audit16-shv-reverification-data.json).

## What was verified (all offline against main-fetched mirrors)

1. Mirror payload: 11/11 files git blob sha1 exact across both
   mirrors (181st kit 5 files + 179th kit 6 files, the latter being
   the runtime input of the 181st driver; fetched via
   get_file_contents sha-pinned at collection head `8947dbea`;
   banner blob sha == local recomputed git blob sha1 for all 11);
   all MANIFEST-sha256 pins exact; this host's independently
   recomputed mirror-179 sha256 pins equal the 181st driver's
   hard-coded MIRROR_SHA256 pins 6/6.
2. Unmodified 181st driver: 3 live runs rc=0, byte-identical, and
   byte-identical with the 181st published capture (sha256
   `f4298040bb7cbaf4241df1959ef5fa7d5b5d4d1d661361e9a7c431a3411c2391`,
   md5 `d8510560c6efe99241c03b4b4b0f5f68`, 40 lines). Operational
   note: the 181st driver expects the 179th mirror in repo layout
   (scripts/, output/); a flat kit layout fail-closes at its gate 0.3
   before gating (observed, not an error).
3. 181st-driver tamper controls re-measured live: T1 rc=1 {1.1,
   1.7}; T2 rc=1 {1.5, 1.7, 2.3}; T3 rc=1 {1.6, 1.7, 2.3, 2.4};
   T4 rc=1 {5.3, 5.4}; T5 rc=1 fail-closed {0.3} — exactly the sets
   published in the 181st README.
4. Independent live re-derivation of the 181st re-derivation layer
   (2026-12-07 ~12:3x-12:4xZ, collection head `8947dbea`):
   list_commits window shape exact (7 commits before the boundary
   19129fa5, same order); get_commit detail=stats for all 7 commits:
   dates, message first lines, per-commit stats, and all 64 per-file
   records exact (zero-vs-null normalization disclosed: the live API
   omits zero-valued deletions/additions keys; both sides normalized
   to 0). Full 64-path census re-fetch at pinned commit SHAs: 64/64
   blob sha1 exact (local Python hashlib == connector banner ==
   181st dataset), bytes 64/64 (total 239,945 == 181st claim),
   lineCount 64/64, added-file lineCount == per-file additions
   60/60. Canonical-JSON digests recomputed from this host's own
   records: commits `a3ec0663fb76c94d318a98a0ad94f91d1e7456664b47a0c35ba7d2b6a77da82d`,
   census_refs `24fcf3860916e9a0c9a78715f0dfb3776b415c2333051923c015693ee01d59f6`
   — both equal the 181st kit's pinned digests, and this host's
   record lists are canonically byte-equal to the 181st's.
5. This kit's own 20-gate driver: 3 runs rc=0, byte-identical, 20/20
   gates PASS; capture sha256
   `63908fa4bf80081a6c3789d0275b00e5030740aea375f441c036d15f442f9a86`
   (29 lines), pinned in MANIFEST-sha256; a post-pinning run
   reproduces the pinned capture byte-identically. Own tamper
   controls (measured before pinning; T2/T4 stage tampered mirror
   copies on disk so the subprocess layer sees them): T1 rc=1
   {1.1, 1.2}; T2 rc=1 {2.1, 2.2, 3.1, 3.3}; T3 rc=1 {5.3, 5.4};
   T4 rc=1 {1.1, 1.2, 3.1, 3.3}; T5 rc=1 fail-closed {0.4}. One
   driver bug found and fixed during bring-up: the T3 in-memory
   control initially fell into the layer-3 single-run branch for T5
   and fired 3.1/3.3 spuriously; corrected before any pinning.

## Session context

Same session as the class-12857 lane resume (12:04:01Z driver,
deadline 15:04Z) and the 8956 duplicate-staging discovery (parallel
session's 165th kit running; this session's duplicate removed after
byte-identical cross-verification). Mid-progress assembles of both
running lanes: BAD=0, two-impl agreement 21/21 (12857) and 20/20
(8956). The 186th ordinal was taken by the parallel full-census
audit-15 kit (8947dbea, 12:18:32Z); this kit took the next free
ordinal, re-checked against live main (HEAD 76cce474 at pre-push)
immediately before publishing.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes remain UNKNOWN at all times.
No verdicts consumed; all lane rows remain adoption-pending scratch;
WIN/LOSS adjudication belongs to the chain owner only. This kit
performs no measurement; nodes/wall_s figures in the verified kits'
audited commits are df-pn bookkeeping owned by their respective
lanes. check.py/build.py not run on this host (no repo clone;
standing disclosure).
