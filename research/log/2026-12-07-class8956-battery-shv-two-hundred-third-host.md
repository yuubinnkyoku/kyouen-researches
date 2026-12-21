# 2026-12-07 class-8956 battery independent re-verification (203rd host): fresh live re-measurement of the three WIN rows and the r1331 restoration

Long-term lane, 2026-12-07 ~15:50Z-16:4xZ session (the same host that
owns the running class-6040 lane). Host ordinal re-checked against
live main immediately before push.

## What was done

Independent re-verification of the 198th kit
(`n11-class8956-segment-1288-1341-battery-one-hundred-ninety-eighth-host`):
the class-8956 segment battery, 54 rows (probe worklist 1288..1341),
54/54 resolved at 15M with 3 WIN (r1292/r1321/r1332), 51 LOSS, 0
INDET, two-implementation agreement 54/54.

1. **Mirror (zero manual transcription)**: 68 kit files fetched from
   live main through the connector pipeline and written to the
   persistent mount directly (no re-typing); MANIFEST-sha256 68/68
   sha256 exact; manifest self-hash pinned in the driver.
2. **Offline re-derivation (93 gates, fail-closed, 3 runs
   byte-identical)**: k18 calibration pins; gate transcripts 864
   lines, 54x4 passes node-exact on replay fields 4-8, key/legal
   agreement 54/54, all 15M, no escalation; third transcripts 108
   lines, A/B node-identical (fields 1-8,10-), two-impl agreement
   54/54; results CSV re-derivation 54/54 with bookkeeping sums
   (gate 304,834,840 / third 352,512,952) and the pinned WIN node
   counts; verify-report exact re-derivation (BAD=0);
   inputs/facts/queue consistency; lane log structure (4 STARTs with
   binary pins, 57 row-STARTs, 54+54 result lines agreeing with the
   transcripts, 90 SKIPs, r1331 restoration line, DONE 14:58:12).
3. **Fresh live layer (this kit's distinguishing layer)**: with the
   pinned binary (36542394eb3f...) and pinned third_impl.js
   (08ea958f...), this host re-measured fresh-cold the k18
   calibration, the three WIN rows (gate 4 passes + third A/B
   each), and the r1331 pp1 single pass. **Every measurement is
   node-exact against the kit transcripts**: r1292 result=1 @
   4,296,620 (third 4,902,153), r1321 result=1 @ 9,512,876 (third
   11,198,331), r1332 result=1 @ 8,241,616 (third 9,555,487), r1331
   pp1 `97,0,15000000,2,5651361` (the restoration cross-check),
   k18cal `88,0,15000000,2,2794769`. Records ship as
   `output/fresh-live-winrows-data.json` (per-record sha256 + pins).
4. **Tamper controls (live-measured, pinned)**: T1 {0.3}, T2 coherent
   4-pass node bump {0.3, 4.2, 4.3, 7.4}, T2b single-pass bump
   {0.3, 2.3, 3.4, 4.2, 4.3, 5.1, 7.4}, T3 {0.3, 3.2, 4.2, 4.3, 7.5},
   T4 {0.3, 4.2}, T5 {0.3, 5.1}, T6 {0.3, 7.8}, T7 {8.3}, T8
   {0.3, 2.4, 3.3, 4.2, 6.2, 7.3, 8.3}, T9 {0.1, 0.3}, T10 coherent
   third verdict flip {0.3, 3.4, 4.2, 5.1, 7.5, 8.3}. All rc=1
   fail-closed. A driver robustness bug found by the tamper battery
   itself (KeyError crash instead of clean gate attribution when a
   third pair failed to parse) was fixed before publication; the
   crash was fail-closed (rc=1, no false PASS).

## Parallel-session collision (honest record)

A parallel session published the 202nd kit (transport integrity +
offline re-derivation of the same 198th kit, no search re-run,
commit `22542e95` at 16:05:21Z) while this session's verification was
already in flight (mirror done 15:57Z, live layer running). Per the
multi-host precedent (audit-15: 186th/195th/199th host kits), this
kit publishes as the 203rd host instead of being discarded; the two
offline layers are independent implementations, and this kit adds
the fresh live re-measurement of the WIN rows and the r1331
restoration. The ordinal was re-checked against live main
immediately before push.

## Incidents (honest record)

- **Duplicate-runner incident during the live layer**: the first
  launch ran `./host_bin` from the noexec knowledge mount (all gate
  passes "Permission denied", third runs fine); the fixed relaunch
  raced the stale runner for ~2 minutes. Stale runner and an orphan
  node child killed; r1292 third A/B from the stale runner were
  complete valid measurements and were kept (node-exact confirmed by
  gate 8.3); r1321 third files were deleted and re-measured cleanly.
  Same incident class the 8956 lane itself recorded on its host.
- The class-6040 lane (rows 1726-1780) runs on this host; all live
  layer compute was niced and sequential. No interference.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2, and all closure classes (8956
included) UNKNOWN at all times. Verdicts NOT consumed; all 54 rows
(including the 3 WIN rows) remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping. check.py/build.py not run (no repo clone in the
sandbox; customary disclosure).

## Transport fix (follow-up commit, 2026-12-07 ~16:35Z)

Fetch-back on a fresh host found every published file one byte longer
than the verified local bytes (extra trailing newline; remote sha256
mismatched the kit's own MANIFEST-sha256). Read path proven faithful
via the 198th kit MANIFEST round-trip (byte-identical, 6000 bytes),
so the defect was push-time content construction on the publishing
host (shell-captured stdout gained a trailing newline). Re-pushed
all 7 files byte-exact (content constructed from base64 of the
verified bytes); the kit README gained a transport-fix note and
MANIFEST-sha256 was regenerated. No output/script/JSON byte changed.
Lesson: construct push content from base64 of the verified bytes,
never from shell-captured stdout.
