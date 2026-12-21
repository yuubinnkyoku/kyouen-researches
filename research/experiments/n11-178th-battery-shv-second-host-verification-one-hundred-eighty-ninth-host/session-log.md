# Session log — 189th host (nominal at build time)

2026-12-07, long-term n11 lane session (same session as the 187th and
188th host kit publications). Host ordinal re-checked against live
main immediately before publish.

## Timeline (UTC)

- ~12:46Z: selected the 180th host kit 1
  (`n11-178th-battery-second-host-verification-one-hundred-eightieth-host`)
  from the unverified-SH queue; fetched its 7 files banner-sha-verified
  (7/7 git blob sha1 exact).
- ~12:46-12:53Z: fetched the 178th battery kit mirror (68 files = 67
  manifest entries + the MANIFEST itself) with per-file banner git
  blob sha1 verification during fetch; the sandbox 60 s program budget
  required 6 resumable batches (progress file `_progress.json`), all
  67 fetches banner-exact, MANIFEST re-hash 67/67, git blob sha1
  68/68.
- ~12:54Z: unmodified 180th-driver reruns: 3x rc=0 byte-identical
  (md5 66d092e827aec9a55946d6a1526cc6c2, 882 bytes); published
  verify-gates-output.txt == stdout + "rc=0" line (same capture
  convention as kit 3, pinned here as gate 3.3).
- ~12:55Z: **audit finding**: the published G6 "node-exact" slice
  `l.split(",")[3:8]` covers only [replay,id,stones,legal,is_or] and
  excludes nodes (index 10) — the gate label overstates what it
  enforces. Independent verification of the actual claim: all 54
  (row,cap) groups in raw-gate-passes.txt are 4/4 node-exact on
  budget,result,nodes (TRUE), including the raced rows r1231-r1233.
  The kit's T3 control demonstrates the gap live (180th driver passes
  on nodes-tampered input; this kit's 2.1/2.2/5.6 fire).
- ~12:56Z: driver written (21 gates, pins generated programmatically
  from the fetched bytes). Build incidents caught before publish:
  1. gate 4.2 initially required "the other 64 manifest entries
     match" — wrong: the mirror IS the published kit, so 67/67 match;
     the 180th's match=64 was against its own unpublished staging.
     Rewritten to check the comparison document's internal
     consistency (summary arithmetic, DIFFER blocks, cited sha256s)
     with the non-reproducible part disclosed in honest limits.
  2. DIFFER block count initially matched the prose header line too
     (4 instead of 3); anchored to line starts.
- ~12:57Z: 3 clean runs rc=0 byte-identical (md5
  f9833c40d8c0668537c05d48d52bf9f3, 2542 bytes); tamper controls
  measured: T1 {1.1,1.2,1.3}, T2 {1.1,1.2,1.3,3.3}, T3
  {2.1,2.2,5.6} with 3.1-3.3 PASS on the tampered input (the
  demonstration), T4 {0.4} fail-closed, T5 {1.1,1.2,1.3,4.1,4.2},
  all rc=1. Capture saved as output/second-host-verification-189.txt.
- ~13:0xZ: README/session-log finalized, MANIFEST regenerated over
  all 5 files, final 3-run confirmation, then push to main after
  re-fetching latest main and re-checking the 189th ordinal.

## Concurrent-lane note

The 12857 lane driver (164th host, rows 1234-1287) and the 8956 lane
driver (165th host, parallel session) were running during this
verification; this kit is offline and consumed no CPU-bound slot. The
r1254 indef-100m battery kit remained staged, not launched.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner only.
