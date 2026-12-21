# 2026-12-09 n11 coverage census 0800Z session log

Session: 2026-12-09 ~07:42-08:2xZ long-term-lane session. This
session owns the 3 lanes 14171 / 15601 / 5160 (reclaimed from the
~07:01Z owner env-death per claim 109e3e17, drivers relaunched
07:45Z with setsid, deadline 10:41Z); the census itself is a third
party (owns no lane verdicts).

## Context

The 0545Z census left row-secured at 42 and closed groups at 35.
Since then: the 34197 and 14168 lane queues completed (other
sessions / earlier generations), this session completed the 14171
lane (LANE14171_DONE 07:49:27Z) and closed r2774 by the third-60M
battery (prereg 640b90e3, kit 51fd8f71, BATTERY_END 07:58:35Z).
The supplement-E dup-key groups (r3058==r1175, r5911==r2777,
r5947==r597, r6409==r1898, r649==r5954, commit 0fee1943) were
expected to close in this edition; all 5 confirmed PASS
node-exact.

## What was done

1. Staged _coverage-census-20261209-0800z from the 0545Z staging:
   scripts sha256-verified (dupkey 575dab80..., planner 9bff90bd...,
   integrity f8eebb91... byte-identical to the 0545Z pins), pinned
   inputs sha256-verified (worklist 202992f5..., ledger parts,
   results-170th/180th).
2. Extended the gather DIRS list +1 (_r2773-third60m-battery/output,
   no markers, for completeness). New gather sha256
   e64d76fce81aed52... (diff = 1 DIRS line + header edition note).
   bash -n OK.
3. Gather v3 to completion (68 DIRS, 57 sections with markers,
   12,285 snapshot lines, 4,095 marker headers: 2,123 gate + 1,972
   third; all 57 section headers unique).
4. Split the assembled snapshot into 5 parts (2457 lines each;
   rejoin cmp byte-exact). Operational lesson recorded in the
   README: the v4 parser reads ONLY part files; assembled-only
   staging yields 0 snapshot rows (first parser run showed 6 gate
   rows from the kit/shv results files only - caught before any
   results were consumed).
5. dupkey_ledger_v4.py + class_planner_v4.py over the pinned
   inputs. Determinism re-run: all five outputs byte-identical
   (verify/determinism-check.txt).
6. Snapshot integrity check (verify/snapshot-integrity.log): 57
   sections, 2 explained FAILs (this session's own mid-flight
   lanes 5160 and 15601, file-list growth only).

## Results

- measured keys 2,585 of 59,962 (+63 vs 0545Z's 2,522); measured
  rows 2,773 (raw 2,093 + ledger-only 680).
- row-secured classes 42 -> 45: 34197 (56/56), 14168 (58/58),
  14171 (56/56) machine-confirmed.
- closed dup groups 35 -> 40, all PASS node-exact, 0 FAIL, 0
  verdict-only; 5 newly closed groups (r3058=r1175, r5911=r2777,
  r5947=r597, r6409=r1898, r649=r5954).
- csv-format markers 9 (unchanged set).
- closeout queue head: 8583 remaining_keys=4 (54/58), 15601: 8
  (48/56), 14170: 9 (46/58), 5160: 13 (42/55). 34197 / 14168 /
  14171 left the queue.

## Lane states at census close (~08:15Z)

- 14171: DONE (queue complete 56/56, all rows two-impl closed from
  primary raws; r2774 via the 60M battery kit 51fd8f71).
- 15601: r2826 two-impl WIN(1) closed; r2827 gate escalated 15M
  INDET -> 30M WIN(1) @25,194,165 (08:12:34Z), third pair at 30M in
  flight; remaining r2828-r2835.
- 5160: r1436-r1438 two-impl WIN(1) closed @15M; r1439 15M 4/4
  INDET -> 30M escalation (08:11:24Z); remaining through r1450.
- 14170 / 8583: other sessions' active lanes, not touched.

## Incidents (disclosed)

- The part-file parser input issue (step 4) was caught by the
  first parser run's anomalous row counts before any result was
  consumed or published; no rework of published data needed.
- No env-reset kills hit this staging (all long commands run with
  explicit timeout headroom; drivers setsid-detached per the
  07:45Z relaunch lesson).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).

## Publication note

The census kit commit publishes README, session-log, MANIFEST-sha256
(28 pins), the 5 snapshot parts, the five outputs (class-planner.csv,
closed-groups.csv, closeout-queue.csv, key-secured-gain.txt,
ledger-v2-report.txt), the gather v3 script (DIRS +1 edition,
e64d76fc...), the determinism check, the integrity log and the four
parser/planner run logs, plus this log - one commit, ~330KB. The
remaining staging files (assembled snapshot, pinned inputs
worklist/ledger/results - byte-identical to the 0545Z kit pins -
and the byte-identical parser/planner/integrity scripts) are
sha256-pinned in the MANIFEST and staged in
_coverage-census-20261209-0800z; they are published in the prior
census kits unchanged.
