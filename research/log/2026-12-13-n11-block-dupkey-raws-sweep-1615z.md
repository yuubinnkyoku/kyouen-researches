# 2026-12-13 n11 block dup-key raws sweep (1615z long-lane session, second kit)

Session: 1535z long-lane continuation (standard 11x11 weak-solve lane).
Second kit of the session; the first
(n11-20418-remaining4pins-inrepo-closure-1535z-20261213, commit df9f3698)
closed the remaining 4 class-20418 pins in-repo.

## What was done

Fleet-wide duplicate-key agreement sweep for the
18683/19299/20417/20423/20418/16686/16901/19749 block: all 22
registered C5 pairs of the block-pin-registry xcheck (0920z) were
re-derived on BOTH sides from published in-repo raws only and checked
for agreement.

Motivation: the 1535z first kit showed that rows the 1435z xcheck had
treated as prose-tier (segment kit partners) are in fact raw-grounded
in-repo. Generalizing that observation to the whole block, every one
of the 22 C5 pair rows now has in-repo raws (18683 livecheck kit
per-row raws, 0630z valuepin kit, 0800z newrows partners/lane20423
raws, 0800z 20423-xcheck lane20423-new raws, plus the consolidated
lane/segment kits), so the entire pair set could be verified
mechanically with no prose and no mount-local state.

New raw sources identified and used (first time all combined):
- 18683 full-livecheck kit (1215z): input/lane18683/output per-row
  raws for r6675/r6677/r6706 (previously only r6715 had been used),
  input/lane20423/output for r6907/r6909.
- 0800z newrows kit: input/lane20423 per-row raws for r6927 (the only
  in-repo copy), input/partners per-row copies for
  r6717/r6723/r1994/r1995/r835/r842/r912/r914.
- 0800z 20423-xcheck kit: input/lane20423-new per-row raws for
  r6936/r6942/r6951/r6952.

## Result

- DUPKEY_SWEEP_OK=1290 BAD=0, exit 0, two runs byte-identical.
- 22/22 pairs agree on key, legal, gate result+nodes (4/4 node-exact
  batteries on both sides), third verdict+nodes (A/B pair-identical
  clean on both sides), and ttOverwrites signature.
- Cross-cap pairs (4, all 20418-side third at 30M vs partner 15M):
  nodes AND ttOverwrites identical, extending the cross-cap
  determinism observation of the first kit to the full pair table.
- The 0920z registry's 9 prose-tier rows (r1973, r1994, r1995, r835,
  r842, r862, r894, r912, r914) are now raw-grounded; the prose tier
  is fully discharged for this block.
- Cross-copy byte-identity: r6715 (3 in-repo copies), r6717/r6723
  (3 copies each), r6701 (2 copies for the 5 files the registry kit
  carries) all byte-identical.
- pincheck_20423.py (6 pins) and pincheck_20418.py (7 pins) constants
  all match the raw-derived values on both sides.

## Repo-side findings (pre-existing, recorded not repaired)

- FINDING-1: the 20423 lane completion kit (1000z) MANIFEST lists
  output/raw-gate-passes.txt and input/lane-output-gather-20423.txt,
  but neither file exists in the repo (per tree listing of main at
  86871606). Publication gap; the sweep works around it via per-row
  raws in three other kits and cross-references the kit's own CSV and
  raw-third (all agree). Owner-side repair: publish the two files or
  regenerate the manifest.
- FINDING-2: the 0800z 20423-xcheck kit MANIFEST entry for README.md
  is stale (aae38db4... vs published 2851bcf8...). Cosmetic; README
  not used as evidence.

## Kit

research/experiments/n11-block-dupkey-raws-sweep-1615z-20261213/
(README.md, MANIFEST-sha256, scripts/dupkey_sweep_block.py,
output/dupkey-sweep-transcript.txt, output/dupkey-sweep-transcript-run2.txt)

## Epistemic state

Standard 11x11 empty board remains UNKNOWN. No verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. This session verifies
measurement-record agreement across published kits only.

## Environment notes

- Lane containers unreachable (scheduled task, no desktop app): the
  4137 lane (deadline 21:04Z) and 4725 lane driver states were NOT
  collected this session; next run should recover them.
- Concurrent write observed: main moved df9f3698 -> 86871606 (s0
  deep-multi 1530z lane, unrelated paths) during this session; the
  push below was made on top of 86871606 after re-fetching latest
  main, no conflict.
