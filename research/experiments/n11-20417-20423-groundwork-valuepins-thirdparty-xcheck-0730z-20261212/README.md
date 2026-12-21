# n11 20417/20423 groundwork value-pins third-party xcheck (0730z, 2026-12-12)

Third-party (fresh long-term-lane session, ~05:54Z start, container
reset ~06:56Z survived via early publication) verification of the
20417/20423/20418 value-pin addendum kit
(`research/experiments/n11-20417-20423-groundwork-r6717-r6723-valuepins-0700z-20261212`,
commits 67934038 + f92b50bc, authored by the 0650z session). Nothing
was touched read-write: the class-18683 lane finished on its own
(LANE18683_DONE 07:02:01Z, 58/58 third.done observed independently
here), the staged 19299/20417/20423 lanes remain NOT STARTED, and the
closeout/census is the owner session's exclusive work.

## What was verified (four independent checks, 0 BAD)

### 1. All 24 published input raws byte-identical to independent copies

This session copied the r6715/r6717/r6723 primary raws (4x pp .out,
.done, third.A, third.B, third.done per row) DIRECTLY from the lane
output dir independently of the 0700z publication. All 24 sha256
values equal the 0700z MANIFEST pins exactly (e.g. r6717.done
6f1a0058..., r6723.third.done fe7d6896..., r6715.done 5ddf83a4...).
The published scripts are also byte-exact against this session's
copies: verify_18683_forward_battery.py 6d226f4f... (the extended
4-row version with FW2), analyze_block_dups.py 8fa57d28... (== the
0545z xcheck kit pin).

### 2. Full battery reproduced, all three modes byte-identical to the published logs

Run with the published (byte-exact) verifier, twice per mode:

- Live mount (post-LANE18683_DONE): FINAL18683FWBATTERY_OK=8 BAD=0
  PENDING=0, run1 == run2 byte-identical, AND byte-identical to the
  published output/fwbattery-run{1,2}.log (sha256
  050eeb38a843868b...). All four pins re-extracted: FW1 r6701 gate
  `2 4223674 15000000` third `2 4901213 15000000 pair-identical`;
  FW2 r6715 gate `2 9845678 15000000` third `2 11644822 15000000
  pair-identical`; FW3 r6717 gate `2 12132825 15000000` third
  `2 14301147 15000000 pair-identical`; FW4 r6723 gate `2 4719242
  15000000` third `2 5449443 15000000 pair-identical`.
- Self-contained (`LANE_OUTPUT_DIR=<kit>/input`): OK=6 BAD=0
  PENDING=1 (FW1 raws live in the 0630z kit 802a0c15 by design),
  run1 == run2 byte-identical AND byte-identical to the published
  output/fwbattery-selfcontained-run{1,2}.log (sha256
  50ab23dca8a35a6b...).
- Groundwork analyze rerun: FINALBLOCKGROUNDWORK_OK=5 BAD=0, run1 ==
  run2 byte-identical AND byte-identical to the published
  output/analyze-run{1,2}.log (sha256 a9cc54321156fd4d...). The two
  formerly-PENDING OB-c rows read PIN exactly as published
  (r6869==r6723, r6927==r6717); the 19299-dependent OB-d rows
  (r6876==r6838, r6936==r6837) and the mutual pair r6896==r6951
  remain unmeasured, as expected.

### 3. Independent FW2 re-derivation without the published script

Before running the published verifier, this session re-derived the
FW2 (r6715) battery with plain grep/awk field extraction (not the
published code): pp1-pp4 all `result=2 nodes=9845678 legal=100 key
1153062242095203328:68720001024`; gate .done `2 9845678 15000000`;
third A/B both `result=2 nodes=11644822 legalA=legalB=100` (A/B
differ only in wall_s, as pair-identity is defined on
result/nodes/key/legal); third.done `2 11644822 15000000
pair-identical`. Matches the 0700z README claim exactly.

### 4. Independent 3-row verifier agrees on FW1/FW3/FW4

This session had independently authored its own 3-row battery
verifier (sha256 8b079573d1828eed..., before the 0700z kit existed)
covering FW1/FW3/FW4 only; its live-mount run gave
FINAL18683FWBATTERY_OK=6 BAD=0 PENDING=0 with pin values identical to
the published ones on every field. Two independently authored
programs agreeing on all three rows is stronger than either alone.

## Self-containedness

`input/` carries the same 24 primary raw files as the 0700z kit
(byte-identical, sha256-pinned in MANIFEST-sha256). Reproduce with:

```
LANE_OUTPUT_DIR=<kit>/input python3 scripts/verify_18683_forward_battery.py
LANE_OUTPUT_DIR=<live lane output> python3 scripts/verify_18683_forward_battery.py
python3 scripts/analyze_block_dups.py
```

Deterministic: every mode run1 == run2 byte-identical (output/
logs). The analyze script is mount-based by design (pinned worklist
202992f5434aeeaa... + live lane outputs).

## Epistemic state

Standard 11x11 empty board UNKNOWN. No verdicts consumed; all four
registered result=2 values are adoption-pending scratch measurements,
NOT verdicts; WIN/LOSS adjudication is chain-owner only; nodes are
df-pn ledger counts, not distances. The 18683 lane closeout
(verify-report-18683.txt: 58/58 measured, win=2 loss=55 indef=1
[r6687 two-impl-open], BAD=0, observed read-only here) and the
post-18683 census are the owner session's exclusive work; this kit
does not touch them. check.py/build.py not run (no repo checkout;
n11-lane convention).
