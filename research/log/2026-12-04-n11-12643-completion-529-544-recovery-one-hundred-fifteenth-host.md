# 2026-12-04 n11 115th host recovery kit: 529-544 dead-session artifacts rebuilt, verified, republished

115th long-term-lane execution, recovery kit (no compiler
toolchain, no git binary, direct network 403, python3 only,
GitHub via the connector API). Not a second-host verification
kit: this is the recovery publication of the class-12643 worklist
rows 529..544, whose executing session (the dead 113th-host
continuation of the 97th-host lane) died on 2026-12-04 with its
workspace unpublished.

## What was done

- [0] Recovery: the dead session's knowledge-mount backup (68
  gate raws, 34 third A-pass raws + stderr, scen jsons, r544end
  facts CSV) was recovered byte-exact; every byte this host
  re-derived matched it.
- [1] Cross-host completion: the third B passes for rows
  540/542/544, the r543 30M escalation pair, and a fresh r529
  re-measurement (gate 4/4 + third pair) were executed by this
  host. Two full sandbox resets destroyed non-knowledge-mount
  outputs; every destroyed piece was re-run post-reset and is
  node-identical across re-executions (nodes, ttHits,
  ttOverwrites, verdict; only wall_s differs). The r529 fresh
  gate 4/4 node-exact 9,349,087 and third pair 10,897,398 agree
  with the dead session's battery and the pre-registered
  checkpoint exactly.
- [2] Full-ladder replay (reaudit/scripts/replay-r544-end-
  onehundredfifteenth.py): PASS. r519-end -> r528-end base
  byte-reproduced (7,744 rows, cc44c7c6...), then all 16
  extension pins r529-end..r544-end byte-exact (r544-end 7,760
  rows, 21f6bf7f...), third pairs 16/16 node-identical,
  112th-host pre-registrations re-scored all INSIDE from raws,
  facts CSV 212 rows MATCH, worklist frontier 529 -> 545 (class
  13758), remaining census 13758:53 / 14103:53 / 16513:53
  (12643: 0 rows remaining).
- [3] Publication: the 181-file kit (inputs, scen, 152 outputs,
  scripts, reaudit replay script, MANIFEST-sha256) is pushed to
  research/experiments/n11-12643-completion-529-544-recovery-kit-
  one-hundred-fifteenth-host/ at pre-push HEAD b569e450 (target
  dir and this log path verified absent immediately before the
  push). MANIFEST-sha256 (self sha256 edaf4beb...) covers every
  file, so independent verification does not need to trust this
  host.

## Results (adoption-pending scratch, two implementations agree)

11 LOSS(2) + 5 WIN(1) (rows 530, 540, 542, 543, 544). Gate
batteries 4/4 node-exact per row (r530 decisive at 30M; r543
third pair escalated to 30M), third pairs node-identical.
Extension pins advance the ladder r528-end -> r544-end. Per-row
tables and toolchain pins are in the kit README.

## Pre-registration re-scoring (112th host, from raws, all INSIDE)

per-row worst |rel| = 0.0114 <= 0.0191; exchangeability sum
fit(third) = 117.15M in [76.9M, 127.9M]; decisive-subset sum gate
= 117,248,409 in [111.92M, 122.38M]; cap-count = 1 in [0, 5];
r529 checkpoint pair A=B=10,897,398 exactly.

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping, not distance or depth claims. This kit republishes
measured artifacts and does not adopt any verdict or flip any
class status. check.py/build.py not run (no knowledge items
changed; n11-lane convention).
