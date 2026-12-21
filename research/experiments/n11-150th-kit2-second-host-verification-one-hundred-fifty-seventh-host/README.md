# n11 157th host kit 3: second-host verification of the 150th host kit 2 (structural closeout chain audit of the window (3db2b139, 63976e47], audit-10, fifth bound-bypass window, 2 merges, chain exit IS the bound's parent)

Experiment date: 2026-12-06. Long-term lane, 157th host execution, third
kit of the session (kit 1: second-host verification of the 148th host
kit 4, commit 9633f565; kit 2: second-host verification of the 150th
host kit 1, commit 6a0ba8f5). Audit-only profile. No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The 150th host kit 2 (published in the window it audits, at the head
63976e47) is the structural closeout chain audit of the window
(3db2b139, 63976e47]: 12 commits (7 chain + 5 side arms), the first
window of the series with two merges, the fifth bound-bypass window,
with the new variant that the chain exit e505fa2f IS the bound's
parent, the new walk phenomenon (ae00b2f1's second parent at walk
position 3, date-ordered) and the new stats phenomenon (b): b53564a6's
API stats inflated by +761/-12 relative to the 31-blob measurement.
This kit re-verifies the 150th kit 2 itself on a second host. With
this kit, the 150th host kits 1-2 are both second-host verified; the
remaining unverified kits of the closeout audit series are the 154th
host kits 1-6 and the 155th host kits 1-3.

## What was verified

1. **Mirror + unchanged re-run**: the 150th kit 2 payload (5 files:
   README, MANIFEST, driver, dataset JSON, capture) was mirrored from
   main; the 3-entry manifest matched, and the sha256 + git blob sha1
   of all 5 files matched the pins embedded in this kit's driver
   (API-reported blob sha1s equal to local recomputation). The 150th
   kit 2 driver was run three times unchanged: rc=0 all runs, the
   three outputs byte-identical, and byte-identical with the 150th
   host's published output/structural-audit.txt (sha256
   723ef53c6023138de2955225af02a28977a4665b95d9cb7e91e1bad1be5769c2),
   all 40 gate lines PASS (23 numbered gates + the 17 embedded
   negative controls 9.N1-9.N17), ~0.1 s per run (the audit driver is
   fully offline, all facts embedded).
2. **Embedded-pin cross-derivation**: the unchanged 150th driver
   source pins DATA_SHA256 equal to the mirrored dataset's sha256 and
   KIT10_DATASET_SHA256 equal to the dataset's own
   kit10_dataset_sha256_at_head field; both re-derived and matched.
3. **Kit 10 continuity independently re-derived from main**: the
   149th host kit 10 dataset (window-audit-data-149-kit10.json, the
   audit of the kit 9 window, whose head is the bound 3db2b139) was
   fetched fresh from main; its sha256 equals the
   KIT10_DATASET_SHA256 constant embedded in the unchanged 150th
   driver source, its head record equals the KIT10_HEAD_RECORD
   constant extracted from that source, equals the 150th dataset's
   bound_commit_record, and its head is the bound. The continuity
   claim of the 150th kit 2's gate 1.4 is therefore re-derived on this
   host against live main, not merely re-checked against the pinned
   constant.

## Negative controls (all measured live on this host before pinning)

The 150th audit driver runs in ~0.1 s, so every control of this kit is
a live subprocess control; no direct-expression shortcuts were needed.
T1: a tampered mirror README (byte appended) is rejected by the
unchanged 150th driver with rc=1 failing exactly gate 0.2. T2: a
tampered dataset (one per-file addition +1, re-serialized) is rejected
with rc=1 failing exactly gates 0.2/0.3/0.4 (manifest, pinned-constant
and embedded-DATA layers all trip). T3: a tampered capture (byte
appended) is detected by the byte-identity expression of gate 3.5.
T4: a tampered kit 10 dataset head record breaks the continuity
expression of gate 4.2. T5: a renamed driver script (kit layout
tamper) fails closed live - the driver resolves its kit directory from
its own script path and raises FileNotFoundError, rc=1. T6:
fail-closed self-checks - each wrong-pin variant (all-zero sha256,
all-zero/f sha1) fails the same check expression that produces the
PASS results.

## Files

| Path | Role |
|---|---|
| `scripts/verify-150th-kit2-second-host-one-hundred-fifty-seventh-host.py` | offline verification driver (checks [0]-[4], negative controls T1-T6; embeds the sha256/git-blob-sha1 pins of the 150th kit 2 payload and the kit 10 dataset) |
| `output/second-host-verification.txt` | the driver's output (fixed-point runs byte-identical; sha256 7f8678e65bf24890ac8f92c95226cc7ab674be7418020bf8370d3f66d8997754) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
# 1. mirror the 150th kit 2 payload (5 files) and the 149th kit 10
#    dataset (MANIFEST + dataset JSON) from main with the connector
#    (get_file_contents; keep the directory layout, the 150th driver
#    resolves its kit dir from its own script path)
# 2. run this kit's driver against the mirrors (pure stdlib)
python3 scripts/verify-150th-kit2-second-host-one-hundred-fifty-seventh-host.py \
    <mirror-of-150th-kit2> <mirror-of-149th-kit10-dataset>
```

The driver is offline and takes ~2 s (three clean runs plus five
tamper runs).

## Epistemic statement

This kit audits reproducibility of a structural closeout-chain window
audit and its kit 10 continuity pin. It performs no game-theoretic
measurement and makes no claim about any verdict. The standard 11x11
empty board, 19 roots, two-stone root {60,27}, third move {100,108},
S2 and all closure classes remain UNKNOWN at every point.
