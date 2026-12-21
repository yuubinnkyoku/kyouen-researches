# n11 164th host: second-host verification of the 154th host kit 1

## What this kit is

The 164th host kit re-verifies, on a second host, the **154th host kit
1** (dir `n11-149th-kit14-second-host-verification-one-hundred-fifty-
fourth-host`): the second-host verification by the 154th host of the
**149th host kit 14** (commit `f9c02888`), itself the second-host
verification of the 148th host kit 10 (`cb763d00`), itself the
second-host verification of the 149th host kit 5 (`22fd58ed`), itself
the second-host verification of the 148th host kit 5 (`fc481cbd`), the
merge-aware structural closeout chain audit of the merge-bearing window
`(23801146, fe859c39]` (15 commits = 10 spine + 5 side-arm, 4 merges,
106 path-instances, addsSum 14744 / delsSum 15). Audit-only: no
game-theoretic measurement is made or claimed anywhere in this chain.

Chain of custody:

```
164th kit (this) -> 154th kit 1 -> 149th kit 14 (f9c02888)
 -> 148th kit 10 (cb763d00) -> 149th kit 5 (22fd58ed)
 -> 148th kit 5 (fc481cbd): window (23801146, fe859c39] audit
```

## What the driver does

`scripts/verify-154th-kit1-second-host-one-hundred-sixty-fourth-host.py`
takes five arguments: the freshly fetched 154th kit 1 mirror and the
154th driver's own four input mirrors (the 149th kit 14 payload, the
148th kit 10 payload, the 149th kit 5 payload, the 148th kit 5
payload). Plain python3, offline. 29 gates:

- **[0]** mirror154k1 intake: 4-file layout, 3-entry MANIFEST
  recompute, embedded sha256 pins of all 4 payload files (capture
  `0178f4a980c7651b00003a7755916834ab2ec0702f7095c18cfc667f4f7c7e2d`),
  embedded git blob sha1 pins (fetch-banner provenance).
- **[1]-[4]** independent re-pin of all four input mirrors from the
  fresh fetch (sha256 + git blob pins; the values equal the constants
  published inside the 154th kit 1 driver; the 149th kit 5 manifest is
  additionally checked for its full-path structure, 4 kit entries + 1
  session-log entry with the log manifest pin
  `9a6a82a3...`).
- **[5]** live unchanged re-execution of the 154th kit 1 driver: rc=0
  three times, byte-identical across runs, byte-identical with the
  154th host's published capture, 30 gate lines, ALL GATES PASS.
- **[6]** chain fact: the live run's gate 5.4 detail carries the 149th
  kit 14 capture sha prefix `cdd1f0c797a8a8a7`, now reproduced by a
  third independent host lineage (149th -> 154th k1 -> 164th); inside
  each run the nested 148th kit 10 / 149th kit 5 / 148th kit 5 drivers
  are re-executed and byte-verified transitively, so the 148th kit 10
  capture (`b335b090...`) is now reproduced by a fourth host lineage,
  the 149th kit 5 capture (`3393cce8...`) by a fifth, and the 148th
  kit 5 capture (`358a6c87...`) by a sixth.
- **[7]** negative controls, each measured live on this host before
  the expected set was pinned: T1 tampered mirror154k1 README (the
  154th driver's own gate 0.2, exactly `{0.2}`); T2 tampered 149th
  kit 14 mirror README (exactly
  `{1.2,1.3,1.4,5.1,5.2,5.4,5.5,7.T1,7.T1b,7.T3}`); T3 tampered 148th
  kit 5 window data, deletions 0 -> 1 (exactly
  `{4.2,4.3,4.4,5.1,5.2,5.4,5.5,6.1}`); T4 tampered 149th kit 5
  mirror README (exactly
  `{3.2,3.3,3.4,5.1,5.2,5.4,5.5,6.1,7.T1,7.T2}`); T5 usage error
  rc=2.
- **[8]** fail-closed wrong-pin self-checks.

## Result

`output/second-host-verification.txt` (sha256
`db40882aedac198d82e7b94bd416ed17e25a9af0f70daa33b81733669b9e4788`)
is the capture of a passing run: **29/29 gates PASS**, summary
`ALL GATES PASS`, reproduced byte-identically three consecutive times
(md5 `f876e62be2ff111b87703ee83f4899cf`).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point of this kit. No verdict is
consumed; all rows are adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. This kit audits reproducibility of
repository closeout-chain structural audits only.
