# Session log: 167th host (155th kit 2 second-host verification)

Date: 2026-12-07 (UTC). Host: Vibe scheduled lane (long-term lane,
11x11 weak solution program).

## Context

Continuing the second-host (SH) verification backlog for the
closeout-chain audit kits, immediately after the 166th host kit
(154th kit 6 SH verification, published this session). The next
backlog item taken was the 155th host kit 2: the SH verification by
the 155th host of the 150th host kit 6, itself the SH verification of
the 149th host kit 7 (the window `(22fd58ed, e8a6f2de]` structural
closeout chain audit, the smallest window of the series, composite
capture format). This is one of the two-mirror kits.

## What was done

1. Fresh fetch of the 155th kit 2 payload (4 files) and its own two
   input mirrors from main: the 150th kit 6 payload (4 files) and the
   149th kit 7 payload (5 files, including the window-audit dataset
   `window-audit-data-149-kit7.json`). All 13 fetch banners' git blob
   sha1s matched the constants published inside the 155th kit 2
   driver exactly; all sha256s were recomputed locally and matched
   the driver's PINS.
2. Live unchanged re-execution of the 155th kit 2 driver with the
   fresh mirrors: rc=0, ALL GATES PASS (33 gate lines), and
   byte-identical with the 155th host's published capture
   (`47cba66a8cc4c74c2ff717b8ae9ef58ee9e296d07d65285a15d83642e830cd5c`),
   reproduced byte-identically three consecutive times.
3. Measured the negative-control FAIL sets live (ad-hoc tamper
   runs), then wrote the 167th driver
   `scripts/verify-155th-kit2-second-host-one-hundred-sixty-seventh-host.py`
   (21 gates) with exact pinned control sets:
   - T1 (tampered mirror155k2 README): rc=1, exactly `{0.2}`
   - T2 (tampered 150th kit 6 mirror README): rc=1, exactly
     `{1.2,1.3,1.7,4.1,4.2,4.3,4.4,4.5,6.T2,6.T2b}`
   - T3 (tampered 149th kit 7 dataset, head-record addition bumped):
     rc=1, exactly
     `{2.2,2.5,2.8,3.1,3.2,4.1,4.2,4.3,4.4,4.5,6.T1,6.T2}`
   - T4 (tampered 149th kit 7 mirror README): rc=1, exactly
     `{2.2,2.3,2.8,4.1,4.2,4.3,4.4,4.5,6.T1,6.T2b}`
   - T5 (usage error, no arguments): rc=1 (the 155th driver's own
     usage convention)
4. The 167th driver passed ALL 21 gates on the first complete run
   and was reproduced byte-identically three consecutive times
   (capture sha256
   `9ba71174de431b5bb1d1bd0e19685701ffe7455be9c49ea5e71e7e838e8c5fc0`,
   md5 `6d252e52041ab628b27bd9a51c993f3f`).

## Chain facts after this kit

- The 150th kit 6 capture (`11f1738f...`) is now reproduced by
  3 independent host lineages: 150th -> 155th k2 -> 167th.
- The 149th kit 7 capture (`166f4c2f...`) is transitively
  byte-verified by a 4th host lineage inside every run (the
  unchanged 149th kit 7 driver is spawned four times per 150th kit 6
  execution, three executions per 155th kit 2 run, three 155th kit 2
  runs per 167th run).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. No verdict consumed; all rows
adoption-pending scratch. This kit audits reproducibility of
repository closeout-chain structural audits and their continuity
pins only; it performs no game-theoretic measurement.

## SH verification backlog after this kit

Remaining: 154th kit 2 (n11-150th-kit10-...-fifty-fourth, 6 mirrors +
2 logs), 154th kit 3 (n11-150th-kit8-..., 5 mirrors), 154th kit 4
(n11-150th-kit9-..., 5 mirrors), 155th kit 3 (n11-151st-kit3-...,
3 mirrors).
