# 2026-12-07 n11 170th host: second-host verification of the 154th host kit 3

Long-term lane session (same host execution as the 154th kit 2 SHV
published as the 169th host, continued). Audit-only kit; no
game-theoretic measurement is made or claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class are UNKNOWN
at all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

Second-host verification of the **154th host kit 3** (dir
`n11-150th-kit9-second-host-verification-one-hundred-fifty-fourth-host`),
the second-host verification by the 154th host of the **150th host
kit 9**, itself the SH verification of the **149th host kit 12**,
itself the SH verification of the **148th host kit 8**, itself the
SH verification of the **149th host kit 3**, itself the SH
verification of the **148th host kit 3**, the merge-aware
structural closeout chain audit of the window `(451ff71a, 23801146]`
(14 commits, 68 path-instances, addsSum 27235 / delsSum 34; the
first merge-bearing window in the audit series; push `674a23c2`).
After the 169th host kit closed the 154th kit 2, and a parallel
169th-host execution independently verified the 154th kit 3
(push `d3afefe5`, an independently written 30-gate driver, ALL
GATES PASS, fetched and cross-checked against this kit's mirrors:
same pins in different hash namespaces, no contradiction), this
kit adds a second, independently written second-host verification
of the 154th kit 3; only the 154th kit 4 (the 150th host kit 10)
remains open in the 154th host series.

## What was verified

1. **Mirror + pins (pin-first)**: the 154th kit 3 payload (4 files)
   and its five input payload mirrors (the 150th kit 9 payload,
   4 files; the 149th kit 12 payload, 4 files; the 148th kit 8
   payload, 4 files; the 149th kit 3 payload, 5 files including
   `window-audit-data-149-kit3.json`; the 148th kit 3 payload,
   5 files including `window-audit-data-148-kit3.json` and the
   structural-audit capture) were fetched fresh from main via the
   connector API; all 26 files are pinned by embedded sha256 and
   git blob sha1 constants computed from the fetched bytes before
   the driver was written. The 22 input-mirror pins equal the
   constants published inside the 154th kit 3 driver (22/22 exact
   match, zero mismatches).
2. **Live unchanged re-execution** of the 154th kit 3 driver:
   rc=0 three times (~70 s per run uncontended), byte-identical
   (md5 `f4a4ca2ea394e166e24e38e5074970bf`), and byte-identical
   with the 154th host's published capture (sha256
   `11b6d565104fc32723cbafc7fbed7dd2262298845bd841e2eb0b69092ca0d33f`),
   ALL GATES PASS (34 gate lines). This pre-drafting reproduction
   validated the mirrors before the 170th driver was written.
3. **The 170th driver** (32 gates): mirror intakes with pins,
   3-run live re-execution of the unchanged 154th driver
   (byte-identical with the published capture), chain-fact gate,
   seven negative controls measured live then exact-pinned, and
   fail-closed wrong-pin self-checks. Result: **32/32 gates PASS**,
   summary ALL GATES PASS, three runs byte-identical (capture
   sha256 `10d17977513ddd281d15f73611c10819c199d0e7a63c2aabe12ae72e32ebff4a`, md5 `da88ef5d42b65f5af1e9afa775099675`).
4. **Negative controls (measured, then pinned)**: T1 tampered kit
   mirror README -> exactly `{0.2}` (the 154th driver's own
   manifest gate); T2 tampered 150th kit 9 mirror README ->
   exactly `{1.2,1.3,1.4,6.1,6.2,6.4,6.5,8.T1a,8.T1b,8.T3}`; T3
   tampered 149th kit 12 mirror README -> exactly
   `{2.2,2.3,2.4,6.1,6.2,6.4,6.5,7.1,8.T1a,8.T2}`; T4 tampered
   148th kit 8 mirror README -> exactly
   `{3.2,3.3,3.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1b,8.T2,8.T3}`; T5
   tampered 149th kit 3 dataset (head-record addition bumped) ->
   exactly `{4.2,4.3,4.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1a,8.T1b,8.T2}`;
   T6 tampered 148th kit 3 dataset -> exactly
   `{5.2,5.3,5.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1a,8.T1b,8.T2}`; T7
   usage error rc=2 (the 154th driver's own convention).
5. **Host-lineage counting after this kit**: the 150th kit 9
   capture `0137d0b4...` is now reproduced byte-exactly by 3
   independent hosts; the 149th kit 12 capture `c7600971...` by 4;
   the 148th kit 8 capture `b6b4226f...` by 5; the 149th kit 3
   capture `8835e39b...` by 6; the 148th kit 3 window-audit capture
   `fd9c8166...` by 7; this host is thereby an **eighth host** in
   the 148th kit 3 window-audit verification chain.

## Incidents (honest record)

- One transient infrastructure error ("Failed to execute Koyeb
  remote command") reset the execution environment between the
  tamper measurement and the driver write; the knowledge-mount
  kit workspace (mirrors, pins, tamper results) survived intact
  and the driver was written after the reset with no data loss.
- Numbering collision, recorded not forced: two parallel hourly
  executions independently took the 169th host ordinal (the kit 3
  SHV, push `d3afefe5` 04:22:23Z, and the kit 2 SHV, push
  `3a0d59fe` 05:16:41Z). Both stand, disambiguated by kit number
  in the dir names; this kit takes 170th, later hosts continue
  from 171st.
- The lane drivers remain paused during this audit-kit work (see
  the 169th host log for the contended-run lesson); they are
  resumed after this publication.

check.py/build.py not executed (no repo checkout in this sandbox;
SCHEMA followed manually per convention).
