# Session log: 162nd host (154th kit 5 second-host verification)

Date: 2026-12-07 (UTC). Host: Vibe scheduled lane (long-term lane,
11x11 weak solution program).

## Context

Continuing the second-host (SH) verification backlog for the
closeout-chain audit kits. The 161st host kit (verdict-consolidation
ledger second-host verification) was published earlier this session
(commit `ccfd0319`). The next backlog item was the 154th host kit 5,
the SH verification of the 151st host kit 1 (structural closeout chain
audit of the window `(63976e47, 337bffb8]`, the audit-10
create-then-repair pair).

## What was done

1. Fresh fetch of the 154th kit 5 payload (5 files: README,
   MANIFEST-sha256, driver, capture, session log) and its own inputs,
   the 151st kit 1 payload mirror (5 files) plus the 151st session log,
   all from main. All 11 fetch banners' 8-hex sha256/blob prefixes
   matched the locally recomputed full digests.
2. Wrote the 162nd driver
   `scripts/verify-154th-kit5-second-host-one-hundred-sixty-second-host.py`
   (20 gates). All pins are full 64/40-hex constants computed from the
   exact fetched bytes on this host; a drafting-stage placeholder-pin
   incident (fabricated hex beyond the known 8-char prefixes) was
   caught before any run and fully replaced by measured constants.
3. First live run: all 20 gates PASS. The negative-control FAIL sets
   were measured live, then the assertions were tightened from
   subset-checks to exact pinned sets:
   - T1 (tampered mirror154 README): rc=1, exactly `{0.2}`
   - T2 (tampered mirror151 README): rc=1, exactly
     `{1.2,1.3,1.4,3.1,3.2,3.4,3.5,5.T2b,5.T3}`
   - T2b (data JSON `adds_sum` 3710->3711): rc=1, exactly
     `{1.2,1.3,1.4,3.1,3.2,3.4,3.5,4.2,5.T1}`
   - T3 (self-consistent README+manifest tamper): rc=1, exactly
     `{1.3,1.4,5.T3}`
   - T4 (missing mirror151 capture): rc=1, exactly `{1.1}`
   - T5 (usage error): rc=2
4. Three consecutive runs of the tightened driver: rc=0 each,
   byte-identical (md5 `c749fbe00e25a0b8fa8ba76d0d10af50`). Capture
   saved as `output/second-host-verification.txt` (2,596 bytes,
   sha256 `e89e4bca334b84fa59dd771a838eabfa35cf0ed1263eaa408992277f13144592`).

## Key results

- The 154th host kit 5 driver reproduces its published capture
  (`c278db4c24c967f0dddede4c21c5ff952c7aca60cf0f6cb18bd07efc9bf4f3b6`)
  byte-identically on a second host, rc=0, deterministic.
- Inside that run the 151st kit 1 driver reproduces its own published
  capture (`e3c3280352833d7a...`) byte-identically: the 151st kit 1
  capture is now reproduced by a third independent host lineage
  (151st -> 154th k5 -> 162nd).
- All negative controls fail closed with exactly the pinned gate sets.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. No verdict consumed; no
game-theoretic measurement made. All rows adoption-pending scratch.

## Reproducibility

Driver + mirrors + this log are mirrored locally under the knowledge
work dir; the published kit on main is self-contained (README,
MANIFEST-sha256, driver, capture). Re-verify with:

```
python3 scripts/verify-154th-kit5-second-host-one-hundred-sixty-second-host.py \
    <mirror154> <mirror151> <151st-session-log>
```
