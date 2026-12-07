# 2026-12-07 n11 161st host: 160th-ledger second-host verification

Second-host verification of the 160th-host verdict-consolidation ledger
(push 83daece5). Kit: research/experiments/n11-160th-ledger-second-host-
verification-one-hundred-sixty-first-host/ (README.md, MANIFEST-sha256,
scripts/verify-160th-ledger-second-host-one-hundred-sixty-first-host.py,
output/second-host-verification.txt).

## What the target claimed and what this host did

The 160th kit consolidated every scattered verdict source for the pinned
probe worklist into one adoption-pending ledger (1,143 measured rows,
848L/292W/3I, 992/59,962 keys) with merge/build scripts published for
independent verification. This session performed that independent
verification on a different host:

- Fetched the 9 published files from main; pinned them via MANIFEST
  recompute, embedded sha256 constants and git blob sha1 constants
  (fetch banners) - all matched.
- Verified the 9 verdict sources (worklist, r544end.cache, 143rd asm CSVs,
  segment CSVs) against the published sha256 pins - all matched.
- Reconstructed the 01:40Z lane-log snapshot: the three logs are
  date-aware truncated at 2026-12-07T01:40:00Z using the dated
  LANE*_START anchors (the logs cross midnight; naive HH:MM:SS string
  comparison would be wrong). The reconstruction window is
  [01:36:27 (r985 30M gate-indef), 01:43:24 (r1043 15M result)); any
  cutoff inside it selects the same final-line set, and the byte-compare
  is the proof the published set was selected.
- Re-ran the published merge + build algorithms (path-parameterized
  only) on the truncated logs: all four data files regenerate
  byte-identical (measured-rows.csv 80,674 B, class-health.csv 35,886 B,
  per-root-ledger.csv 820 B, coverage-summary.json 3,412 B).
- Re-ran the PUBLISHED scripts/rebuild_merge.py itself (BASE/OUT
  constants rewritten, diff asserted to be exactly those 2 lines)
  against the live logs: all 1,143 published verdicts unchanged
  (0 flips), extras confined to the in-flight ranges (11 at capture
  time: r753-r756, r986-r988, r1043-r1046). Monotone superset proven.

23 gates ALL PASS; three fixed-point runs byte-identical (md5
def5816dc5fed7b621c8d014407d9b12) against the pinned live-log tree
(lane150.log ebc0a1ae..., lane25835.log e91b4cdc..., lane30565.log
46265efb..., staged 02:21Z).

## Negative controls (measured live, then pinned)

Embedded 9.N1-N5 (README tamper, 10968 verdict flip, measured-rows
tamper, injected fake r990 final, wrong pin) all detected. External:
T1 README append -> {0.2,0.3,0.4}; T2 measured-rows verdict digit ->
{0.2,0.3,0.4,2.1,4.2}; T3 self-consistent tamper (file + re-pinned
MANIFEST) -> {0.3,0.4,2.1,4.2} (embedded constants catch it); T4 missing
file -> {0.1,0.2,0.3,0.4} fail-closed; T5 no args -> rc=2.

## Incidents (honest record)

- First driver draft: the 16513 asm CSV pin was transcribed with 63 hex
  chars (one digit dropped); gate 0.5 caught it on the first run, fixed
  from a fresh sha256sum. The target kit's pins were all correct.
- First driver draft: gate 4.1 expected a 2-line diff for a 2-line
  rewrite (diffs emit -/+ pairs = 4 lines); caught on the first run.
- The 9.N2 control first flipped the CSV's last column (third_pair),
  not the verdict column; the control silently passed and was rebuilt to
  target the verdict column by header name.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes remain UNKNOWN at every
point. This verification consumes no verdict; all rows stay
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
check.py/build.py not run (no repo checkout in sandbox).
