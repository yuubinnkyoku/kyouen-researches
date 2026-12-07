# n11 169th host: second-host verification of the 154th host kit 2

## What this kit is

The 169th host kit re-verifies, on a second host, the **154th host
kit 2** (dir `n11-150th-kit8-second-host-verification-one-hundred-
fifty-fourth-host`): the second-host verification by the 154th host
of the **150th host kit 8**, itself the second-host verification of
the **149th host kit 11**, itself the second-host verification of
the **148th host kit 7**, itself the second-host verification of
the **149th host kit 2**, itself the second-host verification of
the **148th host kit 2**, the structural closeout chain audit of
the window `(a630ca6c, 451ff71a]`: 9 commits, 97 path-instances,
addsSum 29830 / delsSum 17 (published as push `23801146`). With the
164th, 162nd and 166th host kits having verified the 154th host
kits 1, 5 and 6, this kit closes the second-host gap for the 154th
host kit 2; the 154th kits 3 and 4 (the 150th host kits 9 and 10)
remain open gaps recorded in the knowledge base. Audit-only: no
game-theoretic measurement is made or claimed anywhere in this
chain.

Chain of custody:

```
169th kit (this) -> 154th kit 2 -> 150th kit 8 -> 149th kit 11
 -> 148th kit 7 -> 149th kit 2 -> 148th kit 2
 -> 147th kit 3: window (a630ca6c, 451ff71a] structural audit
```

## What the driver does

`scripts/verify-154th-kit2-second-host-one-hundred-sixty-ninth-host.py`
takes six arguments: the freshly fetched 154th kit 2 mirror and
the 154th driver's own five input mirrors (the 150th kit 8 payload,
4 files; the 149th kit 11 payload, 4 files; the 148th kit 7
payload, 4 files; the 149th kit 2 payload, 5 files including the
live-recol dataset; the 148th kit 2 payload, 5 files including the
live-recol dataset). Plain python3, offline. 32 gates:

- **[0]** mirror154k2 intake: 4-file layout, 3-entry MANIFEST
  recompute, embedded sha256 pins of all 4 payload files (capture
  `acff81e5bf36c4cb64302b3edf629e0c2f4a9fb61424c1fe4260a7404582b95f`),
  embedded git blob sha1 pins (fetch-banner provenance).
- **[1]-[5]** independent re-pin of all five input mirrors from the
  fresh fetch (sha256 + git blob pins; the values equal the
  constants published inside the 154th kit 2 driver).
- **[6]** live unchanged re-execution of the 154th kit 2 driver:
  rc=0 three times, byte-identical across runs, byte-identical with
  the 154th host's published capture, 34 gate lines, ALL GATES PASS.
- **[7]** chain fact: the live run's gate 6.4 detail carries the
  150th kit 8 capture sha prefix `78ffee1a21785220`, now reproduced
  by a third independent host lineage (150th -> 154th k2 -> 169th);
  inside each run the unchanged 149th kit 11 driver is spawned
  twice per kit 8 execution (a fourth host lineage for the kit 11
  capture `5c9935f8...`), each kit 11 run spawns the unchanged
  148th kit 7 driver twice (a fifth lineage for `42a51e49...`),
  each kit 7 run spawns the unchanged 149th kit 2 driver twice (a
  sixth lineage for `64cec2e8...`), and each kit 2 run spawns the
  unchanged 148th kit 2 driver twice (a seventh lineage for
  `78b216ee...`), so this host is an eighth host in the 147th kit 3
  window-audit verification chain, transitively byte-verified inside
  every run.
- **[8]** negative controls, each measured live on this host before
  the expected set was pinned: T1 tampered mirror154k2 README (the
  154th driver's own manifest gate, exactly `{0.2}`); T2 tampered
  150th kit 8 mirror README (exactly
  `{1.2,1.3,1.4,6.1,6.2,6.4,6.5,8.T1a,8.T1b,8.T3}`); T3 tampered
  149th kit 11 mirror README (exactly
  `{2.2,2.3,2.4,6.1,6.2,6.4,6.5,7.1,8.T1a,8.T2}`); T4 tampered 148th
  kit 7 mirror README (exactly
  `{3.2,3.3,3.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1b,8.T2,8.T3}`); T5
  tampered 149th kit 2 dataset, head-record per-file addition
  bumped (exactly
  `{4.2,4.3,4.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1a,8.T1b,8.T2}`); T6
  tampered 148th kit 2 dataset, head-record per-file addition
  bumped (exactly
  `{5.2,5.3,5.4,6.1,6.2,6.4,6.5,7.1,7.2,8.T1a,8.T1b,8.T2}`); T7
  usage error rc=2 (the 154th driver's own usage convention).
- **[9]** fail-closed wrong-pin self-checks.

## Result

`output/second-host-verification.txt` (sha256
`c73d36007977ffff9e386fefeac272e90d820318bae6a4973f97e809d4b88c62`) is the capture of a passing run: **32/32
gates PASS**, summary `ALL GATES PASS`, reproduced byte-identically
three consecutive times (md5 `6a42b4aca9fefef3cfadee7083574d93`).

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

## Provenance

All 26 mirror files (the 154th kit 2 payload and the five input
payloads) were fetched fresh from main via the connector API on
2026-12-07 and pinned here from the fetched bytes before the driver
was written (pin-first). The input-mirror pins equal the constants
published inside the 154th kit 2 driver (independently re-derived
from the fresh fetch, 22/22 match). The published capture was
reproduced byte-identically by the unchanged 154th driver before
this kit's driver was drafted (3 runs, md5 `4a0a12fa...`), and the
tamper-control FAIL sets were measured live on this host before
being pinned.

Generated by Mistral Vibe.
