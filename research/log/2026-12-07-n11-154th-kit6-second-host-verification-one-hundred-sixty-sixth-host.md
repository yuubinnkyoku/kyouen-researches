# Session log: 166th host (154th kit 6 second-host verification)

Date: 2026-12-07 (UTC). Host: Vibe scheduled lane (long-term lane,
11x11 weak solution program).

## Context

Continuing the second-host (SH) verification backlog, immediately
after the 165th host kit (155th kit 1 SH verification, published
this session). This kit closes the 154th host's own kit series gap:
the 154th host published six SH-verification kits (its kits 1-6);
kits 1 and 5 were re-verified this session as the 164th and 162nd
host kits, and this kit re-verifies its kit 6 (the SH verification
of the 151st host kit 2, window `(24726982, 3db2b139]` chain).

## What was done

1. Fresh fetch of the 154th kit 6 payload (4 files) and its own
   three input mirrors from main: the 151st kit 2 payload (4 files),
   the 150th kit 3 payload (4 files), and the 149th kit 10
   window-audit payload (5 files, including the dataset
   `window-audit-data-149-kit10.json`, 27,452 bytes). All 17 fetch
   banners' git blob sha1s matched the constants published inside
   the 154th kit 6 driver exactly; all sha256s were recomputed
   locally and matched the driver's PIN dicts.
2. Live unchanged re-execution of the 154th kit 6 driver with the
   fresh mirrors: rc=0, ALL GATES PASS (25 gate lines), and
   byte-identical with the 154th host's published capture
   (`8efc06844ac8795bc53dfc717bbcfb19dc5e74469d39a370b88923b81b113cec`).
3. Measured the negative-control FAIL sets live (ad-hoc tamper
   runs), then wrote the 166th driver
   `scripts/verify-154th-kit6-second-host-one-hundred-sixty-sixth-host.py`
   (24 gates) with exact pinned control sets:
   - T1 (tampered mirror154k6 README): rc=1, exactly `{0.2}`
   - T2 (tampered 151st kit 2 mirror README): rc=1, exactly
     `{1.2,1.3,1.4,4.1,4.2,4.4,4.5,6.T1,6.T2,6.T4}`
   - T3 (tampered 150th kit 3 mirror README): rc=1, exactly
     `{2.2,2.3,2.4,4.1,4.2,4.4,4.5,6.T2,6.T3,6.T4}`
   - T4 (tampered 149th kit 10 dataset, head-record addition
     bumped): rc=1, exactly
     `{3.2,3.3,4.1,4.2,4.4,4.5,6.T1,6.T3,6.T4}`
   - T5 (usage error): rc=2
4. First run of the 166th driver: all 24 gates PASS. Three
   consecutive runs: rc=0 each, byte-identical (md5
   `3fc3c840935e3c3031aaff3d9c45000a`). Capture saved as
   `output/second-host-verification.txt` (3,240 bytes, sha256
   `6a3673f505832e9f9fba29912bf19b605710902569224d919c53b3c62141afd5`).

## Key results

- The 154th host kit 6 driver reproduces its published capture
  byte-identically on a second host, rc=0, deterministic.
- Host-lineage counting after this kit: the 151st kit 2 capture
  (`ecc3d6a5...`) is reproduced by 3 independent host lineages
  (151st, 154th k6, 166th); the 150th kit 3 capture
  (`41497b60...`) by 4; the 149th kit 10 window-audit capture
  (`e43c3ae8...`) by 5 (each nested level transitively byte-verified
  inside every run).
- All negative controls fail closed with exactly the pinned gate
  sets.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. No verdict consumed; no
game-theoretic measurement made. All rows adoption-pending scratch.

## Reproducibility

Driver + mirrors + this log are kept locally under the knowledge work
dir; the published kit on main is self-contained (README,
MANIFEST-sha256, driver, capture). Re-verify with:

```
python3 scripts/verify-154th-kit6-second-host-one-hundred-sixty-sixth-host.py \
    <mirror154k6> <mirror-of-151st-kit2> <mirror-of-150th-kit3> \
    <mirror-of-149th-kit10>
```
