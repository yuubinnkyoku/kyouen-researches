# n11 twenty-third ladder-top selection 2026-11-28

Kit of the twenty-third closure-ladder top-candidate selection
declared single-owner publish-then-execute (declaration commit
`48ab29fd`,
`research/log/2026-11-28-n11-twentythird-ladder-top-selection-declaration.md`),
under the canonical head of record
`merged-exact-s5-chain-plus-twenty-second-k02-20261128.cache`
(sha256 `de640809...`, 6,908 rows WIN 226 / LOSS 6,682) and the
published twenty-second k02 adoption reaudit closure ladder
(`b5a0675b...`, 797 rows; the serving class 34269 stayed in the
ladder at rank 1 with unknown_now 9 -> 8 in that reaudit).

## Selected (closure-ladder rank 1 under the head de640809)

- class 34269 `1152921504624672768:68719476736`, exactly **8 remaining
  unknown S5 keys** (the twentieth selection's k03-k11 minus the
  adopted twentieth k01, twenty-first k02 and twenty-second k02
  WIN rows; resolving all eight completes the class, a candidate
  free_now flip, Board-verified at adoption time)
- k01 `1152921504624738304:68719476736` (s5_index 355050, legal 85)
- k02 `1152921573344149504:68719476736` (s5_index 900276, legal 82)
- k03 `1152921504624672768:68720525312` (s5_index 900687, legal 80)
- k04 `1152921504624689152:68719476736` (s5_index 941211, legal 83)
- k05 `1152921504624672770:68719476736` (s5_index 956329, legal 84)
- k06 `1152921504624676864:68719476736` (s5_index 957713, legal 88)
- k07 `1152921508919640064:68719476736` (s5_index 958080, legal 76)
- k08 `1152921504607899648:73014444032` (s5_index 958143, legal 76)
- ladder basis: the published twenty-second k02 adoption reaudit
  closure ladder (`b5a0675b...`, 797 rows); all 797 rows'
  `unknown_now` recomputed from graph `54f9c364...` + head + update8
  receipts `b658290a...`: 797/797 exact match
- top-5 gated exactly as pre-registered: 34269 (8) / 12264 (33) /
  5343 (46) / 13342 (50) / 30118 (50); scanned ranks 1-12
- selector `select_twentythird_ladder_top.py` sha256 (see
  MANIFEST-sha256.txt), a structural adaptation of the published
  twenty-second selection instrument `deb9a6d2...` (head/ladder pins,
  pre-registered top-5 + selection gates, claim machinery extended
  with the adopted class-34269 k01/k02/k02
  `10376293541479448576:68719476736`,
  `1153484454578094080:68719476736`,
  `1152921504624705536:68719476736` as `class34269_3`); 47
  fail-closed gates PASS; 3 cold runs byte-identical (run json
  sha256 `ef0d03e8...`)
- all eight keys' legal move counts derived independently (repo
  Board vs fresh integer 4x4-determinant concyclicity): 85/85, 82/82,
  80/80, 83/83, 84/84, 88/88, 76/76, 76/76 agreement; no key is in
  the probe-13 supply (proxy null)
- input csvs follow the published twentieth/twenty-second kit's
  input csv format (one per selected key, legal from the dual
  derivation); the eight csvs are byte-identical to the corresponding
  twenty-second kit inputs k01, k03-k09 (same keys, same legal
  counts; k01 here = the twenty-second k01, which stayed UNKNOWN at
  the twenty-second 15M escalation and is parked fresh)
- claim status: all eight keys UNCLAIMED vs focus_35 / cert_38 /
  third_39 / fourth_41 / fifth_44 / sixth_43 / seventh_42 / eighth_43 /
  ninth_45 / tenth_44 / eleventh_46 / twelfth_51 / sbd_101 / parked_6 /
  the adopted ultra-cheap 4 / the adopted thirteenth 2 / the adopted
  fourteenth 1 / the adopted fifteenth 3 / the adopted class20421 5 /
  the adopted class34269 3; fresh vs head; quarantine absent
- tamper battery 5/5 fail-closed (T1 closure rank-1 unknown_now flip
  8->7 w/ pin patched -> P2 recomputation + top-5; T2 head row
  deletion (twenty-second k02 WIN row `1152921504624705536:68719476736`)
  w/ sha + shape pins patched -> P2 recomputation + P3
  class34269-adopted + P4 selection-class/keys/s5-index displaced;
  T3 claim duplicate (34269 k01 `1152921504624738304:68719476736`
  added to class34269_3 w/ sizes pin patched) -> P3
  class34269-adopted + P4 selection displaced to class 12264;
  T4 graph s4_cost UNKNOWN-child removal (34269 loses index 958143
  w/ pin patched) -> P2 + P4 selection-keys/s5-index; T5 update8
  receipt deletion (receipt 115540, visible in class 12264, w/ sha +
  shape pins patched) -> P2 recomputation); all tampered inputs
  restored byte-identical to their pins (head `de640809`, graph
  `54f9c364`, update8 `b658290a`, closure `b5a0675b` re-verified
  after restore); clean control re-PASS byte-identical (`ef0d03e8`)

## Deviation from the pre-registered expectation

None. All pre-registered expectations (797/797 recomputation, top-5,
selection class 34269, the eight keys, s5 indices, dual-legal counts)
matched the selector's machine output exactly; the disclosed pre-pass
(one full-battery run, PASS, byte-identical `ef0d03e8`) agrees with
the declared 3-run execution byte-for-byte.  Disclosure: the first
tamper-battery execution aborted at T2 because the battery driver's
row-matching predicate for the twenty-second k02 WIN row used a wrong
suffix test (StopIteration, a driver bug, not a selector issue); the
predicate was fixed to match the verdict field and the whole battery
was re-executed; the published `tamper-battery-stdout.log` is the
second full execution.  T3 additionally tripped
`P3:class34269-adopted` (a strict superset of the pre-registered
expectation, same fail-closed direction, the same behavior as the
twenty-second T3).

## Claim status

Selection and scheduling bookkeeping only: NO verdict is claimed or
implied.  The standard 11x11 empty board: UNKNOWN.  All 19
central-reply roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN.  Legal counts, proxy and nodes
are bookkeeping, never verdicts.
