# 2026-12-12 2d row4 spectrum third-party xcheck + K2191->K2192 renumber (1310z long-lane session)

Session: long-term lane, 2026-12-12 ~12:54-13:10Z. Two integration
pieces: (1) K-number collision resolution between two parallel
sessions, (2) full third-party verification of the newest
unverified kit.

## 1. K2191 collision resolution (commits 8a0fa098 + delete)

Two parallel sessions pushed different items under K2191 within 4
minutes: K2191-parabola-zerosum-sqrt-conjecture (bf469bbe,
12:46:55Z, main-first) and K2191-2d-row4-killtype-spectrum
(a2637d35, 12:50:48Z). Per AGENTS.md ("main に既に存在する K 番号は
変更しない" - renumber the later item), the spectrum item was
renumbered to K2192: new file
research/knowledge/items/K2192-2d-row4-killtype-spectrum.md
(content unchanged except id + a renumber note; commit 8a0fa098),
old K2191 spectrum file deleted (12:54:07Z). Verified end state:
K2192 item fetchable with id: K2192 and renumber note; old path 404;
K2191 now uniquely the parabola sqrt conjecture. The spectrum kit
itself contains no K-number reference (checked: README/MANIFEST
grep clean), so no other file needed updating. Next free K number:
K2193.

## 2. row4 spectrum kit xcheck (kit published this session)

`research/experiments/2d-row4-spectrum-1250z-20261212` (a2637d35)
fully verified on this host:

- X1 transport 21/21 pins match (README, 4 scripts, 17 outputs).
- X2 all 17 enumerations rerun twice: published == rerun1 == rerun2
  byte-identical, 17/17. Full double-rerun set runs in under a
  minute on one core.
- X3 every table fact in the K2192 item re-extracted and confirmed
  (spectrum numbers, forced-class absences, calibration vs K2188
  published values, authorityMismatch=0 across all 12 runs).
- X4 all 5 published witnesses independently validated with own
  code against ablib forbidden4 + forbidden4_rat (0 violations),
  within-column pair-sum distinctness (0 duplicates), and profile
  match. 2 runs byte-identical. (First draft used the wrong pair-sum
  quantity - cross-column instead of within-column - and produced
  spurious duplicates; corrected draft passes 5/5. Disclosed in the
  kit README.)

Kit: `research/experiments/2d-row4-spectrum-1250z-thirdparty-xcheck-1310z-20261212/`
(7 files). No defect found in the 1250z kit.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed. The spectrum is a
finite machine enumeration; the c2=0 parity-kill lemma remains a
paper claim whose machine instances are consistent. check.py/build.py
not run (no repo checkout; lane convention). The user's computer was
not reachable (scheduled task run). Lanes read only; no driver
launched.

## Other session work (same session, separate kits/logs)

- n11 noderatio gate 1245z xcheck 1215z thirdparty rerun 1300z
  (commit 3fa49504, fetch-back 16/16 byte-exact).
- (8,14)@24 colfull6 sym long run for the position(8) lower bound
  running in this container since 12:46Z (calibrations reproduced).
  See the fastlane knowledge entry for recovery instructions.
