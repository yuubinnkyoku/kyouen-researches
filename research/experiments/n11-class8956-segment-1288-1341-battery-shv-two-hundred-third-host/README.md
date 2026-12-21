# n11 203rd host: independent re-verification of the 198th kit (class-8956 segment 1288-1341 battery) - with a fresh live re-measurement of the three WIN rows and the r1331 restoration

Experiment date: 2026-12-07. Long-term lane. Host ordinal re-checked
against live main immediately before push (202nd was the last used
n11 host ordinal at push-prep time; the 202nd kit
`n11-class8956-segment-1288-1341-battery-shv-two-hundred-second-host`
was published by a parallel session at 16:05:21Z while this session's
verification was already running - see "Relation to the 202nd kit").

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this kit; all 54 rows remain
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner only; nodes/wall_s are df-pn bookkeeping.**

## What is verified

The 198th host kit
(`research/experiments/n11-class8956-segment-1288-1341-battery-one-hundred-ninety-eighth-host/`)
measured probe-worklist rows 1288..1341 (54 rows, class 8956) under
the pinned lane battery protocol: 54/54 resolved at 15M (3 WIN
r1292/r1321/r1332, 51 LOSS, 0 INDET), two-implementation agreement
54/54. This kit re-verifies it on an independent host:

1. Mirror fetch from live main (zero manual transcription): 68 kit
   files, MANIFEST-sha256 68/68 sha256 exact, manifest self-hash
   pinned (gates 0.1-0.3).
2. Re-derivation from the raw transcripts only: k18 calibration
   (2-pass `88,0,15000000,2,2794769` + third prefix exact); gate
   864 tagged lines, 54x4 passes, 4/4 node-exact per row on replay
   fields 4-8, key/legal agreement with the pinned inputs 54/54, all
   budgets 15M, no INDET, no 30M escalation lines (gates 2.x); third
   108 lines, A/B node-identical on fields 1-8,10- (wallS excluded),
   clean markers, two-implementation agreement 54/54 (gates 3.x);
   results CSV re-derivation 54/54 including the bookkeeping sums
   (gate node sum 304,834,840; third node sum 352,512,952) and the
   pinned WIN rows r1292 (gate 4,296,620 / third 4,902,153),
   r1321 (9,512,876 / 11,198,331), r1332 (8,241,616 / 9,555,487)
   (gates 4.x); verify-report exact re-derivation, BAD=0 (gate 5.x);
   inputs/facts/queue consistency (gates 6.x); lane log structure -
   4 LANE8956_START lines with binary pins, 57 row-START lines
   (r1303/r1318/r1333 twice, restarts), 54 "15M 4/4 node-exact"
   lines and 54 third lines agreeing with the transcripts, 90 SKIP
   lines, the pinned r1331 restoration line
   `13:58:54 r1331 15M 4/4 node-exact result=2 nodes=5651361`,
   and LANE8956_DONE 14:58:12 (gates 7.x).
3. Fresh live layer (this kit's distinguishing layer): this host
   re-measured, with the pinned gate binary (sha256 36542394eb3f...)
   and pinned third_impl.js (sha256 08ea958f...), fresh-cold: the k18
   calibration (gate 2 passes + third), the three WIN rows
   (r1292/r1321/r1332: gate 4 passes each + third A/B pair each),
   and the r1331 pp1 single pass (the restoration cross-check).
   Every measurement is node-exact against the kit transcripts:
   k18cal `88,0,15000000,2,2794769`; r1292 `82,0,15000000,1,4296620`
   + third result=1 @ 4,902,153; r1321 `80,0,15000000,1,9512876` +
   third result=1 @ 11,198,331; r1332 `76,0,15000000,1,8241616` +
   third result=1 @ 9,555,487; r1331 pp1 `97,0,15000000,2,5651361`.
   The raw texts ship as `output/fresh-live-winrows-data.json`
   (per-record sha256, pins included; gates 8.x) so any later host
   can re-check without re-running.

93 gates, offline, fail-closed. Capture:
`output/second-host-verification.txt`; 3 runs byte-identical.

## Relation to the 202nd kit

A parallel session published the 202nd kit (transport integrity +
offline re-derivation of the same 198th kit, no search re-run) at
16:05:21Z, while this session's verification was already in flight.
Per the multi-host precedent (audit-15 was verified by the 186th,
195th and 199th host kits), this kit publishes as the 203rd host
rather than being discarded. The two kits are independent
implementations of the offline layer (different gate code, different
gate numbering); this kit additionally re-measures the k18
calibration, the three WIN rows and the r1331 restoration live on a
third host, node-exact. The ordinal was re-checked against live main
immediately before push.

## Tamper controls (live-measured, then pinned)

- T1 (mirror README +1 byte): rc=1, gates {0.3}
- T2 (gate node bump, all 4 passes of r1288 coherently): rc=1,
  gates {0.3, 4.2, 4.3, 7.4} - intra-transcript consistency survives
  a coherent bump; the CSV/sums/log cross-checks catch it
- T2b (gate node bump, single pass of r1288): rc=1, gates
  {0.3, 2.3, 3.4, 4.2, 4.3, 5.1, 7.4}
- T3 (third A node bump): rc=1, gates {0.3, 3.2, 4.2, 4.3, 7.5}
- T4 (results CSV r1292 verdict 1->2): rc=1, gates {0.3, 4.2}
- T5 (verify-report BAD=0->BAD=1): rc=1, gates {0.3, 5.1}
- T6 (lane log DONE line dropped): rc=1, gates {0.3, 7.8}
- T7 (fresh-live JSON r1321 pp1 node bump): rc=1, gates {8.3}
  (record sha256 self-check + node-exact comparison)
- T8 (input r1292 legal 82->83): rc=1, gates
  {0.3, 2.4, 3.3, 4.2, 6.2, 7.3, 8.3}
- T9 (MANIFEST entry hash rewritten): rc=1, gates {0.1, 0.3}
- T10 (third verdict flip r1292, coherent A/B): rc=1, gates
  {0.3, 3.4, 4.2, 5.1, 7.5, 8.3}

## Incidents (honest record)

1. **Duplicate-runner incident during the live layer (16:00-16:03Z).**
   The first launch of the live script used `./host_bin` directly on
   the persistent knowledge mount, which is noexec: every gate pass
   failed with "Permission denied" (empty .out files), while the
   third_impl.js runs (plain `node`) succeeded. A second launch with
   the binary copied to an exec-allowed work dir then ran correctly,
   but the first runner was still alive and the two raced for ~2
   minutes - the same incident class the 8956 lane itself suffered
   on its recording host. Resolution: the stale runner and an orphan
   node child were killed; r1292 third A/B from the first runner were
   complete, valid, arg-correct measurements and were kept (gate 8.3
   confirms A/B identity and node-exactness against the kit
   transcripts); the orphan's r1321 third files were deleted and
   re-measured cleanly by the second runner. The final shipped
   records all pass the driver's record self-hash and node-exact
   checks. Lesson: exec-mount path belongs in the launch script from
   the start; check for a live runner before relaunching.
2. The 6040 lane (rows 1726-1780) was running on this host
   throughout, niced; the live layer was also niced (nice -n 19) and
   sequential. No interference observed (the lane kept producing
   rows on schedule).

## Reproduction

```
python3 scripts/verify-8956-battery-shv-two-hundred-third-host.py <mirror-198>
python3 scripts/gen-fresh-live-json.py   # only if re-measuring
```

Mirror is the 198th kit fetched from live main (68 files, kit
layout). The fresh-live JSON is located relative to the driver
(`../output/fresh-live-winrows-data.json`).

## Honest limits

- Only the k18 calibration, the three WIN rows and the r1331 pp1
  pass were re-run live on this host (~10 minutes); the other 51
  LOSS rows are verified by transport integrity + re-derivation
  from the raw transcripts, not by fresh re-measurement.
- Verdicts are NOT consumed; the 3 WIN rows remain adoption-pending
  scratch like every other row.
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).

## Transport fix (2026-12-07, follow-up commit, same day)

The post-push fetch-back check on a fresh host found that the original
publication commit had placed every one of the 7 kit files on main
with one extra trailing newline byte relative to the verified local
bytes (remote sha256 no longer matched this MANIFEST-sha256). The
read path was proven faithful first: the 198th kit's MANIFEST-sha256
round-trips byte-identical (6000 bytes), so the defect was in the
push-time content construction on the publishing host (shell-captured
stdout gained a trailing newline), not in GitHub storage. The
follow-up commit re-pushes all 7 files with byte-exact content
constructed from base64 of the verified bytes, so MANIFEST-sha256
matches the files on main again. No output, script or JSON byte
changed; the 93-gate capture output/second-host-verification.txt is
unchanged from the original publication. Only this README (this
note) and MANIFEST-sha256 (regenerated) differ from the first push.
