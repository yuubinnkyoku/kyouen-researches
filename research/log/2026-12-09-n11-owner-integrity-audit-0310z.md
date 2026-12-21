# n11 owner integrity audit 14161/14168/14170/8583 ~0310Z 2026-12-09

**Standard 11x11 empty board: UNKNOWN.** All closure classes UNKNOWN at
all times; no verdict consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only.

## Summary

Owner-run (claim 526dd133) read-only integrity audit of the 4
reclaimed lanes this session drives, with the generic from-scratch
V0-V4 parser (`preverify_lane.py`, adapted from the 5160 from-scratch
parser, kit 5e0cc901). Re-derives every completed row from raw
transcripts (no .done trust). Snapshot ~02:57-03:03Z.

- **V0 pins 4/4 on all 4 lanes; V1 input-vs-worklist 232/232 exact;
  V3 k18cal fleet values OK on all 4.**
- **V2 backward dup scan: 20 dups, ALL = lane-README disclosed sets,
  0 NEW.**
- **133 PASS (24 WIN / 109 LOSS / 0 INDET), 0 substantive FAILs.**
- **r5757 strict-FAIL root-caused**: 0-byte `third.A.15000000`
  (third-impl transient empty-output failure at 15M; lane protocol
  absorbs via cap escalation; row validly closed two-impl LOSS(2) at
  30M: gate @5,879,972 + third pair @6,870,085). First recorded
  instance of this failure mode; 0-byte scan over 4 lanes found no
  other historical instance.
- **r5871 = r1275 pin obligation CLOSED node-exact** (14168): gate
  WIN(1) @7,055,066 + third pair WIN(1) @8,238,527 @15M, both
  matching the 193rd-host pin exactly.
- Post-snapshot driver closures disclosed: r5786 LOSS(2) two-impl,
  r6395 LOSS(2) two-impl, r5941 30M gate LOSS(2) @17,043,687.

## Files

- `research/experiments/n11-owner-integrity-audit-14161-14168-14170-8583-0310z-20261209/`:
  README.md, scripts/preverify_lane.py, audit-14161.txt,
  audit-14168.txt, audit-14170.txt, audit-8583.txt

## Epistemic footer

Read-only audit; no verdict adjudicated, consumed, or published.
check.py/build.py not run (no repo checkout; conventional
disclosure). Computer unreachable (scheduled-task execution).
