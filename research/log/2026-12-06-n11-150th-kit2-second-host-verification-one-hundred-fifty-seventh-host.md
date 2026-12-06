# 2026-12-06 n11 157th host kit 3: second-host verification of the 150th host kit 2 (closeout window structural audit-10 of (3db2b139, 63976e47]) published

Experiment dir: `research/experiments/n11-150th-kit2-second-host-verification-one-hundred-fifty-seventh-host/`
(push commit: see below; 5 files: README.md, MANIFEST-sha256, scripts/verify-150th-kit2-second-host-one-hundred-fifty-seventh-host.py, output/second-host-verification.txt, this log).

## What this kit is

Continuing the 157th session's gap-closing work (kit 1 closed the last
open gap of the 148th host kits 1-10, kit 2 second-host-verified the
150th host kit 1 and thereby the deepest nested verification chain in
the repo), this kit second-host-verifies the 150th host kit 2
(published inside the window it audits, at the head 63976e47,
2026-12-06): the structural closeout chain audit of the window
(3db2b139, 63976e47] - 12 commits (7 chain + 5 side arms), the first
window of the series with two merges, the fifth bound-bypass window,
with the new bypass variant (chain exit e505fa2f IS the bound's
parent), the new walk phenomenon (second parent at walk position 3,
date-ordered) and the new stats phenomenon (b) (b53564a6's API stats
inflated by +761/-12 against the 31-blob measurement). With this kit
the 150th host kits 1-2 are both second-host verified; the remaining
unverified kits of the audit web are the 154th host kits 1-6 and the
155th host kits 1-3.

## What was done

1. **Mirrors**: the 150th kit 2 payload (5 files: README 9619 B,
   MANIFEST-sha256 320 B, driver 83710 B, dataset JSON 49524 B,
   capture 4069 B) mirrored from main; the 3-entry manifest matched,
   and the sha256 + git blob sha1 of all 5 files matched the pins
   (connector banner blob shas equal to local recomputation at fetch
   time). Additionally the 149th host kit 10 dataset
   (window-audit-data-149-kit10.json, 27508 B, plus its MANIFEST) was
   mirrored fresh from main for the continuity re-derivation.
2. **Unchanged re-run of the 150th kit 2 driver**: three runs, all
   rc=0 and byte-identical with the 150th host's published capture
   (sha256
   723ef53c6023138de2955225af02a28977a4665b95d9cb7e91e1bad1be5769c2),
   40 gate lines ALL PASS (23 numbered gates + the 17 embedded
   negative controls 9.N1-9.N17), ~0.08 s per run - the audit driver
   is fully offline with all facts embedded, so this kit needed no
   scipy and no detached runs.
3. **Kit 10 continuity independently re-derived from main**: the kit
   10 dataset's sha256 equals the KIT10_DATASET_SHA256 constant
   embedded in the unchanged 150th driver source
   (d5533a3333e781aabe39e580b76114fe8252aafc59e72b1d8d9b8e02b240ae26),
   its head record equals the KIT10_HEAD_RECORD constant extracted
   from that source and the 150th dataset's bound_commit_record, and
   its head is the bound 3db2b139. The 150th kit 2's continuity gate
   1.4 is therefore re-derived on this host against live main, not
   merely re-checked against the pinned constant.
4. **Negative controls, all measured live before pinning** (the
   target runs in ~0.1 s, so no direct-expression shortcuts were
   needed): T1 tampered mirror README rejected live rc=1 failing
   exactly gate 0.2; T2 tampered dataset (per-file addition +1,
   re-serialized) rejected live rc=1 failing exactly gates
   0.2/0.3/0.4; T3 tampered capture detected by the byte-identity
   expression; T4 tampered kit 10 head record breaks the continuity
   expression; T5 renamed driver script fails closed live
   (FileNotFoundError, rc=1 - the driver resolves its kit dir from
   its own script path, a fail-closed property first observed by
   accident when a renamed local copy was executed); T6 fail-closed
   wrong-pin self-checks.
5. **Kit driver**: 26 gates. [0] own manifest; [1] the 150th kit 2
   mirror (5 files, 3-entry manifest, sha256 + git-blob pins);
   [2] embedded-pin cross-derivation from the unchanged source;
   [3] three live unchanged runs (rc=0, determinism, byte-identity
   with the published capture, 40 gate lines = 23 + 17 controls);
   [4] the kit 10 continuity re-derivation; [5] the measured controls
   T1-T6.
6. **Fixed point**: capture sha256
   7f8678e65bf24890ac8f92c95226cc7ab674be7418020bf8370d3f66d8997754,
   reached via the two-stage bootstrap (the first full run failed
   gates 0.1/0.2/1.1 on bootstrap artifacts: a stray test-run file
   inside the mirror and the mirror nested inside the kit dir; both
   were layout mistakes of the bootstrap, corrected before any result
   was recorded); three runs of the final driver state byte-identical.
   Driver runtime ~2 s per run.

## Implementation notes

1. The 150th audit driver resolves its kit dir from its own script
   path and its manifest gates make it fail closed on any layout
   tampering (renamed script, extra files, moved mirrors); this
   property is now pinned as control T5.
2. The kit 10 dataset mirror needs only MANIFEST-sha256 and the
   dataset JSON; the kit 10 README/driver are pinned by the kit 10
   MANIFEST entries and were not re-mirrored (disclosed; the
   continuity re-derivation only consumes the dataset).
3. No environment reset occurred during this kit's runs (the
   previous kit lost run 4 to one).

## Parallel-run situation

Kits 1 and 2 of this session were pushed at 9633f565 and 6a0ba8f5;
the dimcirc lane's last observed push was 4beb3277 (K1784/K1785). No
n11 lane conflicts; namespace and log duplicates checked before this
kit's push. HEAD re-checked immediately before the push.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes (12643, 13758, 14103, 16513
included) are UNKNOWN at every point. No verdict is consumed, all rows
are adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping. This kit audits
reproducibility of a structural closeout-chain window audit and its
kit 10 continuity pin; no measurement was made. check.py/build.py not
run (no repo checkout in the sandbox; manual adherence to the
SCHEMA.md / kit conventions, disclosed as usual).

## Next resume

1. The 154th host kits 1-6 and the 155th host kits 1-3 have no
   second-host verification yet (154th kit 5/6 verified the 151st
   kits 1/2, 155th kits 1-3 verified the 151st kit 3, 150th kits 5/6
   and 149th kit 5).
2. The next closeout window audit target is (337bffb8, new HEAD].
3. The 152nd/153rd host measurement batteries (class-10968/16901/19749)
   are measurement-lane publications, not part of this audit chain.
