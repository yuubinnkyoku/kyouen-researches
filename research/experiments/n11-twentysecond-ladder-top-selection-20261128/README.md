# n11 twenty-second ladder-top selection 2026-11-28

Kit of the twenty-second closure-ladder top-candidate selection
declared single-owner publish-then-execute (declaration commit
`ef24b451`,
`research/log/2026-11-28-n11-twentysecond-ladder-top-selection-declaration.md`),
under the canonical head of record
`merged-exact-s5-chain-plus-twenty-first-k02-20261128.cache`
(sha256 `b6defe10...`, 6,907 rows WIN 225 / LOSS 6,682) and the
published twenty-first k02 adoption reaudit closure ladder
(`6f185058...`, 797 rows; the serving class 34269 stayed in the
ladder at rank 1 with unknown_now 10 -> 9 in that reaudit).

## Selected (closure-ladder rank 1 under the head b6defe10)

- class 34269 `1152921504624672768:68719476736`, exactly **9 remaining
  unknown S5 keys** (the twentieth selection's k03-k11, after the
  twentieth k01 and twenty-first k02 WIN-row adoptions; resolving all
  nine completes the class, a candidate free_now flip,
  Board-verified at adoption time)
- k01 `1152921504624738304:68719476736` (s5_index 355050, legal 85)
- k02 `1152921504624705536:68719476736` (s5_index 809575, legal 90)
- k03 `1152921573344149504:68719476736` (s5_index 900276, legal 82)
- k04 `1152921504624672768:68720525312` (s5_index 900687, legal 80)
- k05 `1152921504624689152:68719476736` (s5_index 941211, legal 83)
- k06 `1152921504624672770:68719476736` (s5_index 956329, legal 84)
- k07 `1152921504624676864:68719476736` (s5_index 957713, legal 88)
- k08 `1152921508919640064:68719476736` (s5_index 958080, legal 76)
- k09 `1152921504607899648:73014444032` (s5_index 958143, legal 76)
- ladder basis: the published twenty-first k02 adoption reaudit
  closure ladder (`6f185058...`, 797 rows); all 797 rows'
  `unknown_now` recomputed from graph `54f9c364...` + head + update8
  receipts `b658290a...`: 797/797 exact match
- top-5 gated exactly as pre-registered: 34269 (9) / 12264 (33) /
  5343 (46) / 13342 (50) / 30118 (50); scanned ranks 1-12
- selector `select_twentysecond_ladder_top.py` sha256 (see
  MANIFEST-sha256.txt), a structural adaptation of the published
  twentieth selection instrument `e3f3a55d...` (head/ladder pins,
  pre-registered top-5 + selection gates, claim machinery extended
  with the adopted class-34269 k01/k02
  `10376293541479448576:68719476736`,
  `1153484454578094080:68719476736` as `class34269_2`); 47
  fail-closed gates PASS; 3 cold runs byte-identical (run json
  sha256 `a3e2bb4c...`)
- all nine keys' legal move counts derived independently (repo
  Board vs fresh integer 4x4-determinant concyclicity): 85/85, 90/90,
  82/82, 80/80, 83/83, 84/84, 88/88, 76/76, 76/76 agreement; no key
  is in the probe-13 supply (proxy null)
- input csvs follow the published twentieth kit's input csv format
  (one per selected key, legal from the dual derivation); the nine
  csvs are byte-identical to the corresponding twentieth kit inputs
  k03-k11 (same keys, same legal counts)
- claim status: all nine keys UNCLAIMED vs focus_35 / cert_38 /
  third_39 / fourth_41 / fifth_44 / sixth_43 / seventh_42 / eighth_43 /
  ninth_45 / tenth_44 / eleventh_46 / twelfth_51 / sbd_101 / parked_6 /
  the adopted ultra-cheap 4 / the adopted thirteenth 2 / the adopted
  fourteenth 1 / the adopted fifteenth 3 / the adopted class20421 5 /
  the adopted class34269 2; fresh vs head; quarantine absent
- tamper battery 5/5 fail-closed (T1 closure rank-1 unknown_now flip
  9->8 w/ pin patched -> P2 recomputation + top-5; T2 head row
  deletion (twenty-first k02 WIN row) w/ sha + shape pins patched ->
  P2 recomputation + P3 class34269-adopted (+ P4 selection displaced);
  T3 claim duplicate (34269 k01 added to class34269_2 w/ sizes pin
  patched) -> P3 class34269-adopted + P4 selection (selection
  displaced to class 12264); T4 graph s4_cost UNKNOWN-child removal
  (34269 loses index 958143 w/ pin patched) -> P2 + P4
  selection-keys/s5-index; T5 update8 receipt deletion (receipt
  115540, visible in class 12264, w/ sha + shape pins patched) -> P2
  recomputation); all tampered inputs restored byte-identical to
  their pins (asserted in-script); clean control re-PASS
  byte-identical (`a3e2bb4c`)

## Deviation from the pre-registered expectation

None. All pre-registered expectations (797/797 recomputation, top-5,
selection class 34269, the nine keys, s5 indices, dual-legal counts)
matched the selector's machine output exactly; the disclosed pre-pass
(one full-battery run, PASS, byte-identical `a3e2bb4c`) agrees with
the declared 3-run execution byte-for-byte.  The tamper battery T2
additionally displaced the P4 selection gates (a strict superset of
the pre-registered expectation, same fail-closed direction).

## Claim status

Selection and scheduling bookkeeping only: NO verdict is claimed or
implied.  The standard 11x11 empty board: UNKNOWN.  All 19
central-reply roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN.  Legal counts, proxy and nodes
are bookkeeping, never verdicts.
