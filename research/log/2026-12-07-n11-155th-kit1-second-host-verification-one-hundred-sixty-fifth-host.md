# Session log: 165th host (155th kit 1 second-host verification)

Date: 2026-12-07 (UTC). Host: Vibe scheduled lane (long-term lane,
11x11 weak solution program).

## Context

Continuing the second-host (SH) verification backlog for the
closeout-chain audit kits, immediately after the 164th host kit
(154th kit 1 SH verification, published this session). The next
backlog item taken was the 155th host kit 1: the SH verification by
the 155th host of the 150th host kit 5, itself the SH verification of
the 149th host kit 8 (the window `(e8a6f2de, 1ed17999]` structural
closeout chain audit). This is one of the two-mirror kits, the
lightest remaining backlog item.

## What was done

1. Fresh fetch of the 155th kit 1 payload (4 files) and its own two
   input mirrors from main: the 150th kit 5 payload (4 files) and the
   149th kit 8 payload (5 files, including the window-audit dataset
   `window-audit-data-149-kit8.json`, 24,070 bytes). All 13 fetch
   banners' git blob sha1s matched the constants published inside
   the 155th kit 1 driver exactly; all sha256s were recomputed
   locally and matched the driver's PINS.
2. Live unchanged re-execution of the 155th kit 1 driver with the
   fresh mirrors: rc=0, ALL GATES PASS (32 gate lines), and
   byte-identical with the 155th host's published capture
   (`d26f4a659e9d20bc4c705c417814f44396886c99d7bf51e8969003e0b574085d`).
3. Measured the negative-control FAIL sets live (ad-hoc tamper
   runs), then wrote the 165th driver
   `scripts/verify-155th-kit1-second-host-one-hundred-sixty-fifth-host.py`
   (21 gates) with exact pinned control sets:
   - T1 (tampered mirror155k1 README): rc=1, exactly `{0.2}`
   - T2 (tampered 150th kit 5 mirror README): rc=1, exactly
     `{1.2,1.3,1.7,4.1,4.2,4.3,4.4,4.5,6.T2,6.T2b}`
   - T3 (tampered 149th kit 8 dataset, head-record addition bumped):
     rc=1, exactly
     `{2.2,2.5,2.8,3.1,3.2,4.1,4.2,4.3,4.4,4.5,6.T1,6.T2}`
   - T4 (tampered 149th kit 8 mirror README): rc=1, exactly
     `{2.2,2.3,2.8,4.1,4.2,4.3,4.4,4.5,6.T1,6.T2b}`
   - T5 (usage error): rc=1 (the 155th driver's own convention)
4. First run of the 165th driver had one honest FAIL: the live-run
   gate count was written as 31 from a miscount; the measured count
   is 32 (2+7+8+4+5+2+4 gate lines of the 155th driver). Fixed the
   constant to the measured value and re-ran. Three consecutive
   runs: rc=0 each, byte-identical (md5
   `6532bd60ff5e9024b357cb08b259de15`). Capture saved as
   `output/second-host-verification.txt` (3,130 bytes, sha256
   `887cd7983f5ad029fc7b84f9937b610044069ff70a0b3735534a011564993257`).

## Key results

- The 155th host kit 1 driver reproduces its published capture
  byte-identically on a second host, rc=0, deterministic.
- Host-lineage counting after this kit: the 150th kit 5 capture
  (`8b578c0e...`) is reproduced by 3 independent host lineages
  (150th, 155th k1, 165th); the 149th kit 8 capture (`87f5a7fb...`)
  by 4 (149th, 150th k5, 155th k1, 165th; transitively byte-verified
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
python3 scripts/verify-155th-kit1-second-host-one-hundred-sixty-fifth-host.py \
    <mirror155k1> <mirror-of-150th-kit5> <mirror-of-149th-kit8>
```
