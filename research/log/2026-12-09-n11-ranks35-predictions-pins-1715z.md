# 2026-12-09 n11 ranks 3-5 lane predictions pins (17:15Z, long-lane session)

## What

Per-lane dup-partner predictions pins for closeout-queue ranks 3-5
(classes 9001 / 11426 / 11779), published BEFORE any of the three staged
lanes launches: preanalysis kit checklist step 3 closed
(`n11-next-lanes-preanalysis-1600z-20261209`, dec6716e + addenda
61d95637/ecab8add).

Kit: `research/experiments/n11-ranks35-lane-predictions-pins-1715z-20261209/`
(README + 3 pin files + MANIFEST-sha256).

## Content and machine pre-verification

- Each `dup-partner-predictions-<cls>.txt` is byte-identical to the file
  placed in the staged lane's output dir (`_n11-186th-class9001-lane`,
  `_n11-187th-class11426-lane`, `_n11-188th-class11779-lane`) before
  launch; the ranks35 verifier's P11 cross-checks it against the
  preanalysis pin file when present.
- 12 backward-dup rows (4 per class) pin the PARTNER's gate+third values;
  the lane's fresh measurement must reproduce verdict AND node count
  exactly. r7783 (11426) carries the 30M-escalation-required flag
  (partner r1682 measured at 30M, 15,410,484 nodes).
- 6 cross-pair rows (pairs A/B/C of the cross-pair addendum) carry
  second-measurer node-exact obligations with NO verdict expectations
  (both sides unmeasured at pin time; queue order 9001 -> 11426 -> 11779).
- P11 compatibility machine-verified BEFORE publication: 12/12 pinned rows
  grep-match their pinned gate/third expectation strings in the
  corresponding pin file (4/4/4 per class).

## Pins

- dup-partner-predictions-9001.txt:  af4c51de5826ea9cd6a3ee3c88e6715f61bde540d044ec9d78924dd66ac1f4e7
- dup-partner-predictions-11426.txt: 49ea3c1f030621ac479daaf917cea894761d75e2066f4cb709eb238517fb4585
- dup-partner-predictions-11779.txt: 3970e60d91aacb91ea987ee4518313893aa22ed8fc7b64ee74af9d52d6088dd9

## Launch protocol honored

The three lanes remain UNLAUNCHED at publication time. The 9001 driver
launch (queue order first) happens strictly AFTER this pin is on main.
Driver syntax checked (bash -n OK on all three lane scripts), per-row
inputs complete (59/59 per lane), fleet pins P1-P4 byte-identical
(host_bin 36542394..., third_impl 08ea958f..., k18.input 40a6aa78...,
worklist 202992f5...).

## Epistemic state

No verdict is consumed; all pinned rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger counts.
**11x11 empty board: UNKNOWN.** check.py/build.py not run (no repo
checkout; standing convention disclosure). The user's computer (mount)
was unreachable this session (scheduled task); lane dirs read are the
session-persistent knowledge copies.
