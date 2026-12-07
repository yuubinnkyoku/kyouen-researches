# n11 166th host: second-host verification of the 154th host kit 6

## What this kit is

The 166th host kit re-verifies, on a second host, the **154th host
kit 6** (dir `n11-151st-kit2-second-host-verification-one-hundred-
fifty-fourth-host`): the second-host verification by the 154th host
of the **151st host kit 2**, itself the second-host verification of
the **150th host kit 3**, itself the second-host verification of the
**149th host kit 10**, the structural closeout chain audit of the
window `(24726982, 3db2b139]` (push `eecc03d3`). Audit-only: no
game-theoretic measurement is made or claimed anywhere in this
chain.

Chain of custody:

```
166th kit (this) -> 154th kit 6 -> 151st kit 2 -> 150th kit 3
 -> 149th kit 10: window (24726982, 3db2b139] structural audit
```

## What the driver does

`scripts/verify-154th-kit6-second-host-one-hundred-sixty-sixth-host.py`
takes four arguments: the freshly fetched 154th kit 6 mirror and the
154th driver's own three input mirrors (the 151st kit 2 payload, 4
files; the 150th kit 3 payload, 4 files; the 149th kit 10
window-audit payload, 5 files including the dataset). Plain python3,
offline. 24 gates:

- **[0]** mirror154k6 intake: 4-file layout, 3-entry MANIFEST
  recompute, embedded sha256 pins of all 4 payload files (capture
  `8efc06844ac8795bc53dfc717bbcfb19dc5e74469d39a370b88923b81b113cec`),
  embedded git blob sha1 pins (fetch-banner provenance).
- **[1]-[3]** independent re-pin of all three input mirrors from the
  fresh fetch (sha256 + git blob pins; the values equal the
  constants published inside the 154th kit 6 driver).
- **[4]** live unchanged re-execution of the 154th kit 6 driver:
  rc=0 three times, byte-identical across runs, byte-identical with
  the 154th host's published capture, 25 gate lines, ALL GATES PASS.
- **[5]** chain fact: the live run's gate 4.4 detail carries the
  151st kit 2 capture sha prefix `ecc3d6a58e81d9de`, now reproduced
  by a third independent host lineage (151st -> 154th k6 -> 166th);
  inside each run the 150th kit 3 capture (`41497b60...`) is
  reproduced by a fourth and the 149th kit 10 capture
  (`e43c3ae8...`) by a fifth host lineage, transitively
  byte-verified.
- **[6]** negative controls, each measured live on this host before
  the expected set was pinned: T1 tampered mirror154k6 README (its
  own manifest gate, exactly `{0.2}`); T2 tampered 151st kit 2
  mirror README (exactly
  `{1.2,1.3,1.4,4.1,4.2,4.4,4.5,6.T1,6.T2,6.T4}`); T3 tampered
  150th kit 3 mirror README (exactly
  `{2.2,2.3,2.4,4.1,4.2,4.4,4.5,6.T2,6.T3,6.T4}`); T4 tampered
  149th kit 10 dataset, head-record per-file addition bumped
  (exactly `{3.2,3.3,4.1,4.2,4.4,4.5,6.T1,6.T3,6.T4}`); T5 usage
  error rc=2.
- **[7]** fail-closed wrong-pin self-checks.

## Result

`output/second-host-verification.txt` (sha256
`6a3673f505832e9f9fba29912bf19b605710902569224d919c53b3c62141afd5`)
is the capture of a passing run: **24/24 gates PASS**, summary
`ALL GATES PASS`, reproduced byte-identically three consecutive times
(md5 `3fc3c840935e3c3031aaff3d9c45000a`).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes remain UNKNOWN at every point of this kit. No verdict is
consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner. This kit audits
reproducibility of repository closeout-chain structural audits and
their layers of second-host verification only.
