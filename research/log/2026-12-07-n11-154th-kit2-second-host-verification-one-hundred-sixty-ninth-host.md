# 2026-12-07 n11 169th host: second-host verification of the 154th host kit 2

Long-term lane session (started ~04:20Z). Audit-only kit; no
game-theoretic measurement is made or claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

Second-host verification of the **154th host kit 2** (dir
`n11-150th-kit8-second-host-verification-one-hundred-fifty-fourth-host`),
the second-host verification by the 154th host of the **150th host
kit 8**, itself the SH verification of the **149th host kit 11**,
itself the SH verification of the **148th host kit 7**, itself the
SH verification of the **149th host kit 2**, itself the SH
verification of the **148th host kit 2**, the structural closeout
chain audit of the window `(a630ca6c, 451ff71a]` (9 commits, 97
path-instances, addsSum 29830 / delsSum 17; push `23801146`).
This closes the SH gap left open after the 161-168 host session
closed the 154th kits 1/5/6 (via the 164th/162nd/166th hosts);
the 154th kits 3 and 4 (the 150th host kits 9 and 10) remain the
only open ones.

## What was verified

1. **Mirror + pins (pin-first)**: the 154th kit 2 payload (4 files)
   and its five input payload mirrors (the 150th kit 8 payload,
   4 files; the 149th kit 11 payload, 4 files; the 148th kit 7
   payload, 4 files; the 149th kit 2 payload, 5 files including
   `live-recol-149-kit2.json`; the 148th kit 2 payload, 5 files
   including `live-recol-148-kit2.json`) were fetched fresh from
   main via the connector API; all 26 files are pinned by embedded
   sha256 and git blob sha1 constants computed from the fetched
   bytes before the driver was written. The 22 input-mirror pins
   equal the constants published inside the 154th kit 2 driver
   (22/22 exact match, zero mismatches).
2. **Live unchanged re-execution** of the 154th kit 2 driver:
   rc=0 three times (~75-82 s per run uncontended), byte-identical
   (md5 `4a0a12fa5e4ca88ad37c7daa6e31a263`), and byte-identical
   with the 154th host's published capture (sha256
   `acff81e5bf36c4cb64302b3edf629e0c2f4a9fb61424c1fe4260a7404582b95f`),
   ALL GATES PASS (34 gate lines). This pre-drafting reproduction
   validated the mirrors before the 169th driver was written.
3. **The 169th driver** (32 gates): mirror intakes with pins,
   3-run live re-execution of the unchanged 154th driver
   (byte-identical with the published capture), chain-fact gate,
   seven negative controls measured live then exact-pinned, and
   fail-closed wrong-pin self-checks. Result: **32/32 gates PASS**,
   summary ALL GATES PASS, three runs byte-identical (capture
   sha256
   `c73d36007977ffff9e386fefeac272e90d820318bae6a4973f97e809d4b88c62`,
   md5 `6a42b4aca9fefef3cfadee7083574d93`).
4. **Negative controls (measured, then pinned)**: T1 tampered kit
   mirror README -> exactly `{0.2}` (the 154th driver's own
   manifest gate); T2 tampered 150th kit 8 mirror README ->
   exactly `{1.2,1.3,1.4,6.1,6.2,6.4,6.5,8.T1a,8.T1b,8.T3}`; T3
   tampered 149th kit 11 mirror README -> exactly
   `{2.2,2.3,2.4,6.1,6.2,6.4,6.5,7.1,8.T1a,8.T2}`; T4 tampered
   148th kit 7 mirror README -> exactly
   `{3.2,3.3,3.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1b,8.T2,8.T3}`; T5
   tampered 149th kit 2 dataset (head-record addition bumped) ->
   exactly `{4.2,4.3,4.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1a,8.T1b,8.T2}`;
   T6 tampered 148th kit 2 dataset -> exactly
   `{5.2,5.3,5.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1a,8.T1b,8.T2}`; T7
   usage error rc=2 (the 154th driver's own convention).
5. **Host-lineage counting after this kit**: the 150th kit 8
   capture `78ffee1a...` is now reproduced byte-exactly by 3
   independent hosts; the 149th kit 11 capture `5c9935f8...` by 4;
   the 148th kit 7 capture `42a51e49...` by 5; the 149th kit 2
   capture `64cec2e8...` by 6; the 148th kit 2 capture
   `78b216ee...` by 7; this host is thereby an **eighth host** in
   the 147th kit 3 window-audit verification chain.

## Incidents (honest record)

- The first contended attempt to run the 154th driver (while four
  lane drivers occupied both cores) exceeded the 180 s bash cap and
  reset the execution environment, killing the four freshly
  restarted lane drivers. Known lesson repeated: audit-kit compute
  and lane drivers must not share the 2 cores; the lanes were left
  paused during the kit work and are resumed after publication.
- One run_typescript fetch batch exceeded its 60 s budget after 13
  tool calls (6 of 22 mirror files written); the remaining fetches
  were completed in three follow-up batches with no data loss
  (fetches are idempotent; byte-exactness verified afterwards by
  the pin match).

## Lane status at publication time

The four frontier lanes (25835 / 30565 / 5690 / 34263) were
resume-safe restarted at 04:20-04:21Z after an ~2 h driver outage,
progressed (25835 r989 30M escalation, 30565 r1047, 5690 r1084,
34263 r1149 started), and were killed by the environment reset at
~04:35Z noted above; they are restarted after this publication.
Row counts at last full count: 25835 20/53, 30565 25/53, 5690
10/53, 34263 22/53 (all rows adoption-pending scratch; no verdict
consumed; class verdicts remain UNKNOWN).

check.py/build.py not executed (no repo checkout in this sandbox;
SCHEMA followed manually per convention).
