# n11 165th host: second-host verification of the 155th host kit 1

## What this kit is

The 165th host kit re-verifies, on a second host, the **155th host
kit 1** (dir `n11-150th-kit5-second-host-verification-one-hundred-
fifty-fifth-host`): the second-host verification by the 155th host of
the **150th host kit 5** (the post-repair main state: original push
`1abc4e0d`, repaired by `08a368fe` and `2efba8d1`), itself the
second-host verification of the **149th host kit 8**, the structural
closeout chain audit of the window `(e8a6f2de, 1ed17999]` (whose
dataset head record and dataset sha256 are the continuity bound of
the kit 9 re-verified by the 150th kit 4). Audit-only: no
game-theoretic measurement is made or claimed anywhere in this
chain.

Chain of custody:

```
165th kit (this) -> 155th kit 1 -> 150th kit 5 (post-repair)
 -> 149th kit 8: window (e8a6f2de, 1ed17999] structural audit
```

## What the driver does

`scripts/verify-155th-kit1-second-host-one-hundred-sixty-fifth-host.py`
takes three arguments: the freshly fetched 155th kit 1 mirror and the
155th driver's own two input mirrors (the 150th kit 5 payload, 4
files; the 149th kit 8 payload, 5 files including the window-audit
dataset). Plain python3, offline. 21 gates:

- **[0]** mirror155k1 intake: 4-file layout, 3-entry MANIFEST
  recompute, embedded sha256 pins of all 4 payload files (capture
  `d26f4a659e9d20bc4c705c417814f44396886c99d7bf51e8969003e0b574085d`),
  embedded git blob sha1 pins (fetch-banner provenance).
- **[1]-[2]** independent re-pin of both input mirrors from the fresh
  fetch (sha256 + git blob pins; the values equal the constants
  published inside the 155th kit 1 driver).
- **[3]** live unchanged re-execution of the 155th kit 1 driver: rc=0
  three times, byte-identical across runs, byte-identical with the
  155th host's published capture, 32 gate lines, ALL GATES PASS.
- **[4]** chain fact: the live run's gate 4.2 detail carries the
  150th kit 5 capture sha prefix `8b578c0e36d792c7`, now reproduced by
  a third independent host lineage (150th -> 155th k1 -> 165th);
  inside each run the unchanged 149th kit 8 driver is spawned four
  times, so the 149th kit 8 capture (`87f5a7fb...`) is transitively
  byte-verified by a fourth host lineage.
- **[5]** negative controls, each measured live on this host before
  the expected set was pinned: T1 tampered mirror155k1 README (the
  155th driver's own manifest gate, exactly `{0.2}`); T2 tampered
  150th kit 5 mirror README (exactly
  `{1.2,1.3,1.7,4.1,4.2,4.3,4.4,4.5,6.T2,6.T2b}`); T3 tampered
  149th kit 8 dataset, head-record per-file addition bumped
  (exactly
  `{2.2,2.5,2.8,3.1,3.2,4.1,4.2,4.3,4.4,4.5,6.T1,6.T2}`); T4 tampered
  149th kit 8 mirror README (exactly
  `{2.2,2.3,2.8,4.1,4.2,4.3,4.4,4.5,6.T1,6.T2b}`); T5 usage error
  rc=1 (the 155th driver's own usage convention).
- **[6]** fail-closed wrong-pin self-checks.

## Result

`output/second-host-verification.txt` (sha256
`887cd7983f5ad029fc7b84f9937b610044069ff70a0b3735534a011564993257`)
is the capture of a passing run: **21/21 gates PASS**, summary
`ALL GATES PASS`, reproduced byte-identically three consecutive times
(md5 `6532bd60ff5e9024b357cb08b259de15`).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point of this kit. No verdict is
consumed; all rows are adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. This kit audits reproducibility of
repository closeout-chain structural audits and their continuity
pins only.
