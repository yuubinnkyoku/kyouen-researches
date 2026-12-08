# n11 coverage census 11490-closeout kit (aa6fd033) independent re-parse verification

Experiment date: 2026-12-08 (~04:28-04:32Z UTC, long-term-lane
session; the same session that claimed and launched the class-5160
and class-23966 lanes). Point-in-time verification record; **no host
ordinal** (same convention as the 218th-kit and census re-parse
records).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## What was verified

The 11490-closeout coverage census kit
(`research/experiments/n11-coverage-census-11490-closeout-20261208/`,
aa6fd033, published 2026-12-08 04:04:47Z) claims: class 11490
machine-confirmed as the **31st row+key-secured class** (55/55 rows,
55/55 keys), row-secured 31 == key-secured 31, free cross-class
coverage 0, measured keys 1,782/59,962, same-row gate true conflicts
0, dup groups 3,597 of which 14 closed (>=2 raw gate members) all
PASS node-exact / FAIL 0 (new closure [r2047, r2086], class 22637),
and the closeout queue 22637(1) > 6040(6) > 11641(13) > 25835(19) >
34912(47) > 5160(50) > 23966(51) > 5746(52) > 34197(52) > 14171(53)
> 15601(54) > 14161(55).

This experiment independently re-runs the kit's two sha-pinned scripts
(`dupkey_ledger_v2.py` f935090d..., `class_planner.py` 1c2b071d...,
byte-identical to the published kit MANIFEST pins) over the kit's
published inputs, from a fresh working directory, and compares every
output byte-for-byte.

## Method

1. Input reconstruction and pin check (all EXACT, see
   `verify/input-pin-check.txt`):
   - raw-done-snapshot: the publishing session's 7,212-line mount
     snapshot, split LINE-ALIGNED at 2,404 lines into 3 parts, sha256
     equals the published kit part pins dc3b83c0... / f1846851... /
     b2e2d962... (so the re-parse input is byte-identical to the
     published snapshot parts; direct concatenation reconstructs the
     original).
   - ledger-measured-rows parts 1/2: sha256 equals the published
     dup-key ledger v2 kit pins d0d611de... / 26ea737b....
   - results-170th-kit.md (868320c3...) and results-180th-shv.md
     (1776dd87...): equal to the ledger v2 kit pins.
   - probe-worklist.csv: 202992f5434aeeaa... (re-asserted by both
     scripts at run time via hard assert).
   - scripts: sha256 equal to the census kit MANIFEST pins
     (f935090d..., 1c2b071d...).
2. Fresh re-run of both scripts from a clean output directory
   (console transcript in `verify/reparse-console.txt`), then a
   second full re-run for determinism.
3. sha256 comparison of all 5 outputs against the published kit
   MANIFEST pins.

## Result: ALL 5 OUTPUTS BYTE-IDENTICAL (sha256-exact)

| output | sha256 (re-run == published pin) |
|---|---|
| class-planner.csv | 78e11ac7966684208... |
| closed-groups.csv | 97dcbe5907e46b063... |
| closeout-queue.csv | 23feba24508d33c32... |
| key-secured-gain.txt | 42ddab613d34bfab4... |
| ledger-v2-report.txt | 6eb81d81766f96e2... |

The re-run console independently reproduces the kit's headline
numbers: dup groups 3,597; closed 14, PASS node-exact 14, FAIL 0;
pending 265 (1 raw) / 3,318 (0 raw); class 11490 55/55; closeout queue
identical (the planner tail shows 23966(51) > 5746(52) > 34197(52) >
14171(53) > 15601(54) > 14161(55)). The second full re-run produced
byte-identical outputs again (determinism).

The kit's claim set (31st row+key-secured class, 14 closed dup groups
all node-exact, FAIL 0, closeout queue) is therefore independently
machine-verified from the published artifacts by a session other than
the publisher. The 5 re-run outputs are republished here (output/) so
the sha comparison is checkable without re-running; they are
byte-identical to the census kit's own outputs.

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior kits). No knowledge
item was created or changed by this record; the session log records
the operational facts. Standard 11x11 remains UNKNOWN.
