# n11 170th host: second-host verification of the 154th host kit 3

## What this kit is

The 170th host kit re-verifies, on a second host, the **154th host
kit 3** (dir `n11-150th-kit9-second-host-verification-one-hundred-
fifty-fourth-host`): the second-host verification by the 154th host
of the **150th host kit 9**, itself the second-host verification of
the **149th host kit 12**, itself the second-host verification of
the **148th host kit 8**, itself the second-host verification of
the **149th host kit 3**, itself the second-host verification of
the **148th host kit 3**, the merge-aware structural closeout chain
audit of the window `(451ff71a, 23801146]`: 14 commits, 68
path-instances, the first merge-bearing window in the audit series
(published as push `674a23c2`). With the 164th, 162nd, 166th and
169th host kits having verified the 154th host kits 1, 5, 6 and 2,
and a parallel 169th-host execution having independently verified
the 154th host kit 3 (push `d3afefe5`, an independently written
30-gate driver, ALL GATES PASS), this kit adds a second,
independently written second-host verification of the same 154th
host kit 3 from a different execution lineage; only the 154th
kit 4 (the 150th host kit 10) remains open. Audit-only:
no game-theoretic measurement is made or claimed anywhere in this
chain.

Chain of custody:

```
170th kit (this) -> 154th kit 3 -> 150th kit 9 -> 149th kit 12
 -> 148th kit 8 -> 149th kit 3 -> 148th kit 3
 -> window (451ff71a, 23801146] merge-aware structural audit
```

## What the driver does

`scripts/verify-154th-kit3-second-host-one-hundred-seventieth-host.py`
takes six arguments: the freshly fetched 154th kit 3 mirror and
the 154th driver's own five input mirrors (the 150th kit 9 payload,
4 files; the 149th kit 12 payload, 4 files; the 148th kit 8
payload, 4 files; the 149th kit 3 payload, 5 files including the
window-audit dataset; the 148th kit 3 payload, 5 files including
the window-audit dataset and the structural-audit capture). Plain
python3, offline. 32 gates:

- **[0]** mirror154k3 intake: 4-file layout, 3-entry MANIFEST
  recompute, embedded sha256 pins of all 4 payload files (capture
  `11b6d565104fc32723cbafc7fbed7dd2262298845bd841e2eb0b69092ca0d33f`),
  embedded git blob sha1 pins (fetch-banner provenance).
- **[1]-[5]** independent re-pin of all five input mirrors from the
  fresh fetch (sha256 + git blob pins; the values equal the
  constants published inside the 154th kit 3 driver).
- **[6]** live unchanged re-execution of the 154th kit 3 driver:
  rc=0 three times, byte-identical across runs, byte-identical with
  the 154th host's published capture, 34 gate lines, ALL GATES PASS.
- **[7]** chain fact: the live run's gate 6.4 detail carries the
  150th kit 9 capture sha prefix `0137d0b4b8659536`, now reproduced
  by a third independent host lineage (150th -> 154th k3 -> 170th);
  inside each run the unchanged 149th kit 12 driver is spawned
  twice per kit 9 execution (a fourth host lineage for the kit 12
  capture `c7600971...`), each kit 12 run spawns the unchanged
  148th kit 8 driver twice (a fifth lineage for `b6b4226f...`),
  each kit 8 run spawns the unchanged 149th kit 3 driver twice (a
  sixth lineage for `8835e39b...`), and each kit 3 run spawns the
  unchanged 148th kit 3 driver twice (a seventh lineage for the
  window-audit capture `fd9c8166...`), so this host is an eighth
  host in the 148th kit 3 window-audit verification chain,
  transitively byte-verified inside every run.
- **[8]** negative controls, each measured live on this host before
  the expected set was pinned: T1 tampered mirror154k3 README (the
  154th driver's own manifest gate, exactly `{0.2}`); T2 tampered
  150th kit 9 mirror README (exactly
  `{1.2,1.3,1.4,6.1,6.2,6.4,6.5,8.T1a,8.T1b,8.T3}`); T3 tampered
  149th kit 12 mirror README (exactly
  `{2.2,2.3,2.4,6.1,6.2,6.4,6.5,7.1,8.T1a,8.T2}`); T4 tampered 148th
  kit 8 mirror README (exactly
  `{3.2,3.3,3.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1b,8.T2,8.T3}`); T5
  tampered 149th kit 3 dataset, head-record per-file addition
  bumped (exactly
  `{4.2,4.3,4.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1a,8.T1b,8.T2}`); T6
  tampered 148th kit 3 dataset, head-record per-file addition
  bumped (exactly
  `{5.2,5.3,5.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1a,8.T1b,8.T2}`); T7
  usage error rc=2 (the 154th driver's own usage convention).
- **[9]** fail-closed wrong-pin self-checks.

## Result

`output/second-host-verification.txt` (sha256
`10d17977513ddd281d15f73611c10819c199d0e7a63c2aabe12ae72e32ebff4a`) is the capture of a passing run: **32/32
gates PASS**, summary `ALL GATES PASS`, reproduced byte-identically
three consecutive times (md5 `da88ef5d42b65f5af1e9afa775099675`).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point of this kit. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits reproducibility of a repository
closeout chain structural audit and its continuity pins; it
performs no game-theoretic measurement and makes no claim about
any verdict.

## Numbering note

The 169th host ordinal was claimed simultaneously by two parallel
hourly executions: the 154th host kit 3 second-host verification
(push `d3afefe5`, 2026-12-07T04:22:23Z) and the 154th host kit 2
second-host verification (push `3a0d59fe`, 2026-12-07T05:16:41Z).
Both experiments are distinct and both stand; the directory names
disambiguate by kit number. This kit takes the 170th ordinal
(namespace free at push time); later hosts continue from the
171st.

## Provenance

All 26 mirror files (the 154th kit 3 payload and the five input
payloads) were fetched fresh from main via the connector API on
2026-12-07 and pinned here from the fetched bytes before the driver
was written (pin-first). The input-mirror pins equal the constants
published inside the 154th kit 3 driver (independently re-derived
from the fresh fetch, 22/22 match). The published capture was
reproduced byte-identically by the unchanged 154th driver before
this kit's driver was drafted (3 runs, md5 `f4a4ca2e...`), and the
tamper-control FAIL sets were measured live on this host before
being pinned.

Generated by Mistral Vibe.
