# Session log: 187th host, audit-16 SHV second-host verification (2026-12-07)

Session context: continuation of the 2026-12-07 ~12:0xZ session that
resumed the class-12857 lane driver (12:04:01Z, pid 403, deadline
15:04Z), published the 183rd/185th second-host kits and the 183rd
repair, and discovered mid-session that a parallel session had already
staged and launched the class-8956 lane (165th kit, relaunched by the
184th session at 12:06:22Z); this session's duplicate 8956 staging
(186th, nominal) was verified byte-identical to the 165th kit inputs
and then removed to prevent a duplicate-driver launch. With both
class lanes running under drivers (12857 under this session's, 8956
under the parallel session's), this session took the next free
verification task from the gap list: the unverified 181st host kit.

## This session (187th host, nominal at build time)

1. Mirrored the 181st kit (5 files) and the 179th kit (6 files, the
   runtime input of the 181st driver) from live main at HEAD 8947dbea
   with sha-pinned fetches. 11/11 git blob sha1 exact vs the GitHub
   directory listings; all MANIFEST-sha256 pins exact; this host's
   independently recomputed mirror-179 sha256 pins equal the 181st
   driver's hard-coded MIRROR_SHA256 pins 6/6.
2. Ran the unmodified 181st driver 3x against the 179th mirror: rc=0,
   byte-identical, byte-identical with the 181st published capture
   (md5 d8510560c6efe99241c03b4b4b0f5f68). Note for future hosts: the
   181st driver expects the mirror dir in repo layout (scripts/,
   output/), not flat kit layout — a flat layout fail-closes at its
   gate 0.3 before gating (observed, not an error).
3. Re-measured the 181st tamper controls T1-T5 live: exactly the
   published gate sets, all rc=1.
4. Independent live re-derivation: list_commits window shape (7
   commits before 19129fa5, order exact), get_commit stats 7/7
   commits + 64/64 per-file records, full 64-path census re-fetch
   with locally recomputed git blob sha1 (64/64 blob/bytes/lines
   exact, 239,945 bytes total), added-file lineCount==additions
   60/60, canonical digests equal the 181st pins (commits a3ec0663...,
   census 24fcf386...), own record lists canonically byte-equal to
   the 181st dataset. Shipped as output/audit16-shv-reverification-data.json.
5. Built this kit's 20-gate driver with own tamper controls T1-T5
   (T1 {1.1,1.2}; T2 {2.1,2.2,3.1,3.3}; T3 {5.3,5.4}; T4
   {1.1,1.2,3.1,3.3}; T5 {0.4}; all rc=1, measured before pinning).
   One driver bug found and fixed during bring-up: the T3 in-memory
   control initially fell into the layer-3 single-run branch for T5
   and fired 3.1/3.3 spuriously; the branch condition was corrected
   to keep T3 in the normal 3-run block (only 5.3/5.4 fire).
6. Final 3 runs of this kit's driver: rc=0, byte-identical, 20/20
   gates PASS; capture pinned in MANIFEST-sha256.

## Parallel-session coordination facts (this window)

- The 186th ordinal was taken by a parallel session at 12:18:32Z
  (8947dbea, full-census second-host verification of the 176th
  audit-15); this kit is the 187th by the next-free-ordinal
  convention, re-checked against live main immediately before push.
- The class-12857 lane (this session's driver) and the class-8956
  lane (parallel session's driver) were both running during this
  kit's construction; mid-progress assembles of both lanes: BAD=0,
  two-impl agreement 21/21 and 20/20 respectively (recorded in the
  session's KNOWLEDGE.md entry).
- check.py/build.py not run on this host (no repo clone; standing
  disclosure).
