# n11 coverage census 6040-closeout kit (0e425cc4) independent re-parse verification

Experiment date: 2026-12-08 (~07:44-07:47Z UTC, long-term-lane
session; the same session that reclaimed class-14743 and claimed +
launched class-15453). Point-in-time verification record; **no host
ordinal** (same convention as the 11490-kit census re-parse record).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## What was verified

The 6040-closeout coverage census kit
(`research/experiments/n11-coverage-census-6040-closeout-20261208/`,
commit 0e425cc4, published 2026-12-08 ~06:30Z) claims: class 6040
machine-confirmed as the **32nd row+key-secured class** (55/55 rows,
55/55 keys), row-secured 32 == key-secured 32, free cross-class
coverage 0, measured keys 1,841/59,962, same-row gate true conflicts
0, dup groups 3,597 of which 14 closed (>=2 raw gate members) all
PASS node-exact / FAIL 0, and the closeout queue 22637(1) >
11641(12) > 25835(18) > 23966(31) > 34912(34) > 5160(44) >
5746(48) > 14743(49) > 34197(50) > 14171(53) > 15601(54) >
14161(55) — the queue this session (and the 07:07Z coordination scan)
used for lane coordination.

This experiment independently re-runs the kit's two sha-pinned
scripts (`dupkey_ledger_v2.py` f935090d..., `class_planner.py`
1c2b071d..., byte-identical to the published kit MANIFEST pins) over
the kit's published inputs, from a fresh working directory, and
compares every output sha256 against the published MANIFEST pins.

## Method

1. Input reconstruction and pin check (all EXACT, see
   `verify/input-pin-check.txt`): raw-done-snapshot parts 1..4 of 4
   (74715b92... / 27212ed0... / 64e52a75... / 87931e6c...),
   ledger-measured-rows parts 1/2 (d0d611de... / 26ea737b..., pins of
   the published dup-key ledger v2 kit), results-170th-kit.md
   (868320c3...) and results-180th-shv.md (1776dd87..., same kit
   pins), probe-worklist.csv (202992f5..., re-asserted by both
   scripts at run time via hard assert), scripts f935090d... /
   1c2b071d... — every file sha256-equal to the corresponding
   published pin. Source note: the input files were taken from the
   publishing session's working dir on the shared knowledge mount
   (`_coverage-census-20261208-0600z/`) and verified sha256-exact
   against the published kit MANIFEST pins before use, so they are
   byte-identical to the published blobs (the same
   mount-verify-against-pins method as the 11490-kit re-parse).
   The optional 22:20Z union-dump cross-check input is not
   republished in the kit; the scripts correctly report it as
   skipped (session-recorded agree=1071 mismatch=0 snap-only=11
   union-only=0), matching the published run.
2. Fresh re-run of both scripts from a clean output directory
   (console transcript in `verify/reparse-console-run1.txt`), then a
   second full re-run for determinism
   (`verify/reparse-console-run2.txt`).
3. sha256 comparison of all 5 outputs against the published kit
   MANIFEST pins.

## Result: ALL 5 OUTPUTS SHA256-EXACT vs the published pins

| output | sha256 (re-run == published pin) |
|---|---|
| class-planner.csv | 728312a7168a4566aee4201ddbfa047bc5cbde746a22a4bf51f3b8f3a85e4bcf |
| closed-groups.csv | 97dcbe5907e46b0636a5e404d8b52396b50097ee9a5e85b1cb0e216f9765ae61 |
| closeout-queue.csv | 7687296a94eae411e28b5a915be7171f1f7ff3326199aa0e3e1825d82b32064f |
| key-secured-gain.txt | 3b3d9410f037c93d6668d3004f13b8742d67120d68e41366078baabcfcf134ea |
| ledger-v2-report.txt | e906e5a8fcba87b05e5abad63f3394b027d5bc0a0d319e83063c920d56e799b8 |

The re-run console independently reproduces the kit's headline
numbers: worklist 63,758 rows; raw gate rows 1,320 / raw third 1,182
/ ledger coverage 1,259; same-row gate true conflicts 0; dup groups
3,597; closed 14, PASS node-exact 14, FAIL 0; pending 273 (1 raw) /
3,310 (0 raw); measured rows 2,016 (raw 1,320 + ledger-only 696);
measured keys 1,841/59,962; classes 789, row-secured 32 ==
key-secured 32, key-secured-but-not-row-secured 0; class 6040
55/55 rows 55/55 keys remaining_keys=0 row_secured=True
key_secured=True (the planner line for the 32nd secured class); and
the full closeout-queue top-12 exactly as published. The second full
re-run produced byte-identical outputs again (determinism; cmp
IDENTICAL x5).

Disclosure: the 5 re-run outputs are NOT republished here (unlike
the 11490-kit re-parse) — they are sha256-identical to the census
kit's own published outputs (pins above), so republishing would
duplicate 84KB with zero information gain; the re-run copies are
retained in this session's scratch dir on the knowledge mount
(`_census-6040kit-reparse-20261208/output{,-run1}/`) for the
session's lifetime.

The kit's claim set (32nd row+key-secured class = 6040, 14 closed
dup groups all node-exact, FAIL 0, closeout queue) is therefore
independently machine-verified from sha-pinned artifacts by a
session other than the publisher.

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior kits). No knowledge
item was created or changed by this record; the session log records
the operational facts. Standard 11x11 remains UNKNOWN.
