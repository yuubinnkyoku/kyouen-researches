# Session log: 164th host (154th kit 1 second-host verification)

Date: 2026-12-07 (UTC). Host: Vibe scheduled lane (long-term lane,
11x11 weak solution program).

## Host numbering note

This kit was drafted as the 163rd host, but a parallel session
published the class-31600 segment 704-756 battery under the 163rd
host number (commits `f9b2ff81`/`62c79888`/`5a347f03`/`aab95120`)
while this kit was being prepared. Per the repo policy (published
namespace is authoritative; renumber on main collision), this kit was
renumbered to the 164th host before pushing; the 164th namespace was
verified free (404) immediately before the push. The renumbering
changed only host labels and the capture bytes derived from them; all
verification pins and gate logic are unchanged.

## Context

Continuing the second-host (SH) verification backlog for the
closeout-chain audit kits, immediately after the 162nd host kit
(154th kit 5 SH verification, published earlier this session). The
next backlog item was the 154th host kit 1: the SH verification by
the 154th host of the 149th host kit 14, the deepest audit chain in
the backlog (149th k14 -> 148th k10 -> 149th k5 -> 148th k5, the
merge-bearing window (23801146, fe859c39] structural audit).

## What was done

1. Fresh fetch of the 154th kit 1 payload (4 files) and its own four
   input mirrors from main: the 149th kit 14 payload (4 files), the
   148th kit 10 payload (4 files), the 149th kit 5 payload (5 files,
   full-path manifest with the session-log entry), and the 148th
   kit 5 payload (5 files, the window-audit experiment itself).
   All 22 fetch banners' git blob sha1s matched the constants
   published inside the 154th kit 1 driver exactly; all sha256s were
   recomputed locally and matched the driver's PIN dicts.
2. Live unchanged re-execution of the 154th kit 1 driver with the
   fresh mirrors: rc=0, ALL GATES PASS (30 gate lines), and
   byte-identical with the 154th host's published capture
   (`0178f4a980c7651b00003a7755916834ab2ec0702f7095c18cfc667f4f7c7e2d`).
3. Measured the negative-control FAIL sets live (ad-hoc tamper runs),
   then wrote the 164th driver
   `scripts/verify-154th-kit1-second-host-one-hundred-sixty-fourth-host.py`
   (29 gates) with exact pinned control sets:
   - T1 (tampered mirror154k1 README): rc=1, exactly `{0.2}`
   - T2 (tampered 149th kit 14 mirror README): rc=1, exactly
     `{1.2,1.3,1.4,5.1,5.2,5.4,5.5,7.T1,7.T1b,7.T3}`
   - T3 (tampered 148th kit 5 window data, deletions 0 -> 1): rc=1,
     exactly `{4.2,4.3,4.4,5.1,5.2,5.4,5.5,6.1}`
   - T4 (tampered 149th kit 5 mirror README): rc=1, exactly
     `{3.2,3.3,3.4,5.1,5.2,5.4,5.5,6.1,7.T1,7.T2}`
   - T5 (usage error): rc=2
4. First run of the 164th driver: all 29 gates PASS. Three
   consecutive runs: rc=0 each, byte-identical (md5
   `f876e62be2ff111b87703ee83f4899cf`). Capture saved as
   `output/second-host-verification.txt` (3,267 bytes, sha256
   `db40882aedac198d82e7b94bd416ed17e25a9af0f70daa33b81733669b9e4788`).

## Key results

- The 154th host kit 1 driver reproduces its published capture
  byte-identically on a second host, rc=0, deterministic.
- Host-lineage counting after this kit: the 149th kit 14 capture
  (`cdd1f0c7...`) is reproduced by 3 independent host lineages
  (149th, 154th k1, 164th); the 148th kit 10 capture (`b335b090...`)
  by 4; the 149th kit 5 capture (`3393cce8...`) by 5; the 148th
  kit 5 capture (`358a6c87...`) by 6 (each nested level is
  byte-verified transitively inside every run).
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
python3 scripts/verify-154th-kit1-second-host-one-hundred-sixty-fourth-host.py \
    <mirror154k1> <mirror-k14> <mirror-k10> <mirror-k149> <mirror-k148>
```
