# 2026-11-29 n11 k21/k22 adoption-premeasure refresh SECOND-HOST reproduction

Verification bookkeeping, follow-up to the k21 adoption
independent-verification pre-scratch (ead17d06).  Same fresh host,
nothing adopted, no verdict consumed.

## Published k21 premeasure refresh reproduced byte-exact (second host)

- Script refresh-premeasure-k21-415109.py (published sha b454c244...,
  commit 751f6449) fetched from main and run 3x against the k21
  SCEN rebuilt BY THIS HOST'S OWN DUAL-CONSTRUCTION hand-merge
  (published k20 head a6dfdd15 fetched + sha-verified from the k20
  adoption kit + the single k21 row -> merged 30db3ff3... BYTE-
  IDENTICAL to the published premeasure SCEN pin, 6,929 rows WIN 234
  / LOSS 6,695, insert pos 767 0-based).
- All pinned inputs sha-verified first: dependency graph 54f9c364...,
  Board independent.py 954d3a10..., evidence policy 78655e94...,
  quarantine 81d23160..., update8 plan b658290a....
- ALL FOUR outputs byte-identical to the published k21 premeasure
  pins AND to each other across the 3 runs (~60 s per run):
  refresh-summary 934a4a8c..., closure-classes 2b0b65ea...,
  per-root-coverage 804b1b30..., probe-worklist 5ed98a59...
  (3,713,014 B).

## Published k22 premeasure refresh reproduced byte-exact (second host)

- The k22 SCEN was rebuilt from the same hand-merged k21 SCEN plus
  the single k22 row s5verdict,1152921573326324769,0,5,2,2829839 ->
  merged f8691176... BYTE-IDENTICAL to the published k22 premeasure
  SCEN pin (6,930 rows WIN 234 / LOSS 6,696, insert pos 795 0-based).
- Script refresh-premeasure-k22-415110.py (published f306885e...,
  commit adb40c36, this lane's own premeasure) run 3x on this host:
  ALL FOUR outputs byte-identical to the published k22 premeasure
  pins and to each other: refresh-summary d3f05554...,
  closure-classes 647b790d..., per-root-coverage be1b75cf...,
  probe-worklist d2698a1f... (3,712,907 B).

## Meaning

- The k21 adoption reaudit refresh (owner's LATER Part) and the k22
  adoption reaudit refresh (this lane, after the k22 adoption Part)
  are now pre-validated on TWO independent hosts with byte-exact
  pins, with the SCEN inputs themselves reconstructed by
  dual-construction hand-merge from published bytes only.
- The standard 11x11 empty board, all 19 central-reply roots, the
  two-stone root {60,27}, its remaining third moves {100,108}, S2
  and every closure class (12264, 12288, 12289, 30683 and the k22
  union 12264/12290/12291/29734 included) remain UNKNOWN at all
  times; verdicts are not consumed; nodes/wall are bookkeeping.
