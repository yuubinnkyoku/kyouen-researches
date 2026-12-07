# n11 162nd host: second-host verification of the 154th host kit 5

## What this kit is

The 162nd host kit re-verifies, on a second host, the **154th host kit 5**
(push `98fa6837`): the second-host verification by the 154th host of the
**151st host kit 1**, the structural closeout chain audit of the window
`(63976e47, 337bffb8]` (the audit-10 create-then-repair pair, 2 commits,
fully linear). Audit-only: no game-theoretic measurement is made or
claimed anywhere in this chain.

Chain of custody:

```
162nd kit (this) -> 154th kit 5 (98fa6837) -> 151st kit 1 -> 150th kit 2 payload
                                                       (audit-10 window audit
                                                        of (3db2b139, 63976e47])
```

## What the driver does

`scripts/verify-154th-kit5-second-host-one-hundred-sixty-second-host.py`
takes three arguments: the freshly fetched 154th kit 5 mirror, the 151st
kit 1 payload mirror (the 154th driver's own input), and the 151st
session log. Plain python3, offline, runs in seconds. 20 gates:

- **[0]** mirror154 intake: 5-file layout, 3-entry MANIFEST recompute,
  embedded sha256 pin of the published capture
  (`c278db4c24c967f0dddede4c21c5ff952c7aca60cf0f6cb18bd07efc9bf4f3b6`),
  and embedded git blob sha1 pins of all 5 mirror files (provenance:
  fresh main fetch, 8-hex prefixes agree with the fetch banners).
- **[1]** mirror151 intake: independent re-pin of the 151st kit 1 payload
  (README/driver/data JSON/capture sha256 pins, 5-file git blob pins,
  session log sha256 pin).
- **[2]** live unchanged re-execution of the 154th kit 5 driver: rc=0
  three times, byte-identical across runs, and byte-identical with the
  154th host's published capture; 19 gate lines, ALL GATES PASS.
- **[3]** chain fact: inside that run the 151st kit 1 driver reproduces
  its own published capture (`e3c3280352833d7a...`) byte-identically, so
  the 151st kit 1 capture is now reproduced by a third independent host
  lineage (151st -> 154th k5 -> 162nd).
- **[4]** negative controls, each measured live on this host before the
  expected set was pinned: T1 tampered mirror154 README (the 154th
  driver's own gate 0.2 fails, exactly `{0.2}`); T2 tampered mirror151
  README (exactly `{1.2,1.3,1.4,3.1,3.2,3.4,3.5,5.T2b,5.T3}`); T2b
  tampered mirror151 data JSON, `adds_sum` 3710 -> 3711 (exactly
  `{1.2,1.3,1.4,3.1,3.2,3.4,3.5,4.2,5.T1}`); T3 self-consistent
  mirror151 README+manifest tamper (exactly `{1.3,1.4,5.T3}`); T4
  missing mirror151 capture (exactly `{1.1}`, fail-closed, no crash);
  T5 usage error rc=2.
- **[5]** fail-closed wrong-pin self-checks.

## Result

`output/second-host-verification.txt` (sha256
`e89e4bca334b84fa59dd771a838eabfa35cf0ed1263eaa408992277f13144592`)
is the capture of a passing run: **20/20 gates PASS**, summary
`ALL GATES PASS`, reproduced byte-identically three consecutive times
(md5 `c749fbe00e25a0b8fa8ba76d0d10af50`).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point of this kit. No verdict is
consumed; all rows are adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. This kit audits reproducibility of
repository closeout-chain structural audits only.
