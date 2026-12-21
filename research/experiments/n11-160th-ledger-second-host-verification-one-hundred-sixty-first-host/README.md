# n11 160th-ledger second-host verification (161st host, 2026-12-07)

Independent second-host verification of the 160th-host verdict-consolidation
ledger (research/experiments/n11-verdict-consolidation-ledger-one-hundred-
sixtieth-host, push 83daece5). The ledger joined every scattered verdict
source for the pinned probe worklist into one adoption-pending ledger; this
kit re-derives that ledger from the sha-pinned sources on a different host
and confirms it byte-for-byte.

No new measurements here. No verdict is consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.

## What was verified and how

1. Mirror intake. The 9 published files (7 kit payload files + MANIFEST +
   session log) were fetched from main and pinned three ways: MANIFEST
   recompute (gate 0.2), embedded sha256 constants (0.3) and git blob sha1
   constants from the fetch banners (0.4). The 9 verdict sources named by
   the published README were sha256-verified in place (0.5): worklist
   202992f5..., r544end.cache 21f6bf7f..., 143rd asm CSVs fb98dfdb... /
   c9195a09... / ced7fd48..., segment CSVs f581e24e... / 5ef3e46e... /
   47e75f83... / 32f131a4....
2. Snapshot re-derivation. The published merge is position-based over the
   three lane logs, which were still being appended at publication time
   ("parsed at the 2026-12-07T01:40Z snapshot"). The driver reconstructs
   that parse: the logs are truncated at 2026-12-07T01:40:00Z, date-aware
   via the dated LANE*_START anchor lines (the logs cross midnight
   2026-12-06 -> 12-07, so naive string comparison of HH:MM:SS is wrong).
   The reconstruction window is non-trivial: the last final-format line
   included is r985's 30M gate-indef (01:36:27) and the first excluded is
   r1043's 15M result (01:43:24), so any cutoff in [01:36:27, 01:43:24)
   selects the same final-line set (gate 1.1 asserts the window).
3. Byte-compare. The published merge and build algorithms (embedded,
   path-parameterized only) regenerate all four data files from the
   re-derived state: measured-rows.csv (80,674 B), class-health.csv
   (35,886 B), per-root-ledger.csv (820 B), coverage-summary.json
   (3,412 B) - all byte-identical with the published kit (gates 2.1-2.4).
4. Headline re-checks. 1,143 measured rows = 848 LOSS / 292 WIN / 3 INDET;
   992/59,962 distinct keys; class health 44 win_hit / 62 all_loss_partial
   / 2 all_loss_full / 681 unmeasured; 19 roots; INDET rows exactly
   [735, 750, 985]; cap-escalation conflicts exactly r818 -> LOSS(2) and
   r847 -> WIN(1), both resolved by 158th-100m; closure_first/third
   constant within every class; the published README's headline strings
   match (gates 3.1-3.4).
5. Live monotone-superset proof. The PUBLISHED scripts/rebuild_merge.py is
   re-run unmodified except for its BASE/OUT path constants (the rewrite
   diff is asserted to be exactly those two lines, gate 4.1) against the
   live logs. Every one of the 1,143 published verdicts is unchanged
   (zero flips, zero losses); the extra rows are confined to the in-flight
   lane ranges 753-756 / 986-1021 / 1043-1074 (gate 4.2). At capture time
   the extras were 11: r753-r756, r986-r988, r1043-r1046.

## Capture

output/second-host-verification.txt is the driver output of the main run:
23 gates, ALL PASS. Fixed-point: three consecutive runs against the pinned
live-log tree were byte-identical (md5 def5816dc5fed7b621c8d014407d9b12;
capture sha256 c2a3a455e7f6d392655d42ddf9fe7ef8b1e78eb7eb3f3dcb2ea6c1d2eceae810).
The time-dependent live-log inputs were pinned at 2026-12-07T02:21Z:
lane150.log ebc0a1aeb943ae179717561b589cac84b08310fb98680f82205edeb1cad48c42,
lane25835.log e91b4cdcbf1c4a9b71dc61a5bb45256736cc640fa88f8c3c8df6114bb5178316,
lane30565.log 46265efbff9e1779cf67a55216b54f065dd6fca7c2f0a52560a4edfbcc9bf2e3.
The driver accepts the pinned tree as an optional second argument; without
it the live logs are read fresh (the snapshot gates 1.x-3.x stay
byte-reproducible because log history is append-only; only gate 4.2's
extras count grows with lane progress).

## Negative controls (all measured live, then pinned)

Embedded (in-process, temp copies): 9.N1 mirror README 1-byte tamper ->
sha pin detects; 9.N2 10968 source verdict flip -> regenerated
measured-rows.csv differs; 9.N3 published measured-rows.csv tamper ->
MANIFEST recompute detects; 9.N4 injected fake final line for unmeasured
r990 -> row set changes; 9.N5 wrong embedded pin fails closed.

External (tampered mirror copies, driver rc=1):
- T1 mirror README 1-byte append -> FAIL exactly {0.2, 0.3, 0.4}
- T2 measured-rows.csv verdict digit change -> FAIL exactly
  {0.2, 0.3, 0.4, 2.1, 4.2} (intake pins AND byte-compare AND the
  live-superset flip check all fire)
- T3 self-consistent tamper (measured-rows.csv changed AND its MANIFEST
  entry re-pinned to the tampered file) -> FAIL exactly {0.3, 0.4, 2.1,
  4.2}: the embedded constants catch what a manifest-consistent tamper
  would hide
- T4 missing scripts/build_kit.py -> FAIL exactly {0.1, 0.2, 0.3, 0.4},
  fail-closed, no crash
- T5 no arguments -> rc=2 usage error

## Implementation notes (honest record)

- The first driver draft pinned the 16513 asm CSV with a 63-character
  sha256 (one hex digit dropped in transcription); gate 0.5 caught it on
  the first run and the pin was corrected from a fresh sha256sum. The
  published kit's own pins were all correct.
- Gate 4.1's first draft asserted a 2-line diff for the 2-line constant
  rewrite (a diff emits -/+ pairs, i.e. 4 lines); caught in the first
  driver run, fixed before any capture.
- The snapshot cutoff is documented as 01:40Z by the target kit; the
  driver asserts the reconstruction window [01:36:27, 01:43:24) instead
  of trusting the round minute, so the byte-compare is the actual proof
  that the cutoff selects the published final-line set.

## Host numbering disclosure

The 160th namespace was taken by the verdict-consolidation ledger
(83daece5). No 161st+ n11 host commit existed on main at preparation time
(verified via list_commits immediately before the push); local lane-kit
dir labels 161st-167th are nominal and do not reserve namespaces.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third move
{100,108}, S2 and all closure classes (12643, 13758, 14103, 16513, 31600,
10968, 16901, 19749, 23482, 25835, 30565 included) are UNKNOWN at every
point. This kit verifies reproducibility of an adoption-pending scratch
ledger only; it does not adjudicate any WIN/LOSS. check.py/build.py not
run (no repo checkout in sandbox; manual SCHEMA conformance per lane
convention).
