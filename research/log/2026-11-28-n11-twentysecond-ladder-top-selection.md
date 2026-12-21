# 2026-11-28 n11 twenty-second ladder-top selection log

Completion log of the twenty-second closure-ladder top-candidate
selection Part, declared single-owner publish-then-execute at
`ef24b451` (declaration
`research/log/2026-11-28-n11-twentysecond-ladder-top-selection-declaration.md`,
HEAD pin 595411df) and executed by this lane on 2026-11-28.

## Outcome

- Selected (closure-ladder rank 1 under the head of record
  `b6defe10...`, 6,907 rows WIN 225 / LOSS 6,682): **class 34269
  `1152921504624672768:68719476736` with its remaining 9 unknown S5
  keys** (the twentieth selection's k03-k11):
  k01 `1152921504624738304:68719476736` (s5 355050, legal 85),
  k02 `1152921504624705536:68719476736` (s5 809575, legal 90),
  k03 `1152921573344149504:68719476736` (s5 900276, legal 82),
  k04 `1152921504624672768:68720525312` (s5 900687, legal 80),
  k05 `1152921504624689152:68719476736` (s5 941211, legal 83),
  k06 `1152921504624672770:68719476736` (s5 956329, legal 84),
  k07 `1152921504624676864:68719476736` (s5 957713, legal 88),
  k08 `1152921508919640064:68719476736` (s5 958080, legal 76),
  k09 `1152921504607899648:73014444032` (s5 958143, legal 76).
- All pre-registered expectations matched exactly: 797/797 closure
  rows' unknown_now recomputed from graph `54f9c364...` + head +
  update8 receipts `b658290a...`; top-5 gated 34269 (9) / 12264
  (33) / 5343 (46) / 13342 (50) / 30118 (50); ranks 1-12 scanned;
  47 fail-closed gates PASS; 3 cold runs byte-identical (run json
  sha256 `a3e2bb4c...`), equal to the disclosed pre-pass run.
- Claim machinery extended with the adopted class-34269 k01/k02
  (twentieth and twenty-first lanes) as `class34269_2`; all nine
  selected keys UNCLAIMED vs all 21 standing claim sets, fresh vs
  head, quarantine-free, 5-stone, D4-canonical, canonical-safe,
  dual-legal agreement 85/85, 90/90, 82/82, 80/80, 83/83, 84/84,
  88/88, 76/76, 76/76, none in the probe-13 supply.
- Tamper battery 5/5 fail-closed with the tampered-input shas
  re-pinned (T1 closure rank-1 unknown_now flip 9->8; T2 head row
  deletion of the twenty-first k02 WIN row w/ sha + shape pins
  patched; T3 claim duplicate 34269 k01 into `class34269_2` w/
  sizes pin patched, selection displaced to class 12264; T4 graph
  s4_cost UNKNOWN-child removal 958143 from class 34269; T5 update8
  receipt 115540 deletion w/ sha + shape pins patched); all tampered
  inputs restored byte-identical to their pins (in-script sha
  asserts); clean control re-PASS byte-identical (`a3e2bb4c`).
- Kit: `research/experiments/n11-twentysecond-ladder-top-selection-20261128`
  (selector `select_twentysecond_ladder_top.py` sha256
  `deb9a6d2...`, 9 input csvs byte-identical to the twentieth kit's
  k03-k11 inputs, 3 run jsons + 3 stdouts, tamper log,
  MANIFEST-sha256.txt).
- Dependency pins re-verified on this host before publication:
  graph `54f9c364`, update8 `b658290a`, supply `31f0d29b`,
  candidates `2a4c2382`, geometry `146be80b`, independent.py
  `954d3a10`, policy `78655e94`, quarantine `81d23160`, fifth
  selector `af68af3c`, keymap `0aa054c8`, 8 selection-key jsons,
  parked2 x2 + parked4 x4 inputs, closure `6f185058` (from kit
  9a62770d), head `b6defe10` (from kit 81d62d9c).
- Deviation: none. T2 additionally displaced the P4 selection gates
  (strict superset of the pre-registered expectation, same
  fail-closed direction); disclosed in the kit README.

## Next (resume)

- The next escalation Part for class 34269 is k03 (s5 355050,
  `1152921504624738304:68719476736`, legal 85) per this selection's
  probe order (the standing 2M all-UNKNOWN record from the twentieth
  escalation kit `44290797` remains the stage-1 baseline; fresh
  declaration required).
- Rank-2 class 12264 (33 keys) is the expected next ladder-top once
  34269 resolves; re-fetch latest main before any further Part.

## Claim status

Selection and scheduling bookkeeping only: NO verdict is claimed or
consumed.  The standard 11x11 empty board: UNKNOWN.  All 19
central-reply roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN.  Every closure class (34269
included) stays UNKNOWN; legal counts, proxy and nodes are
bookkeeping, never verdicts.
