# n11 published-winchild registry addendum-2 (1500z, 2026-12-22): 12213
# closure verdict CSV incorporated (57 rows), 45072 WIN upgraded to
# verdict-CSV-backed, in-flight sweep re-verified

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone. WIN rows here are
  projection inputs under ifadopted_r6, not adjudicated verdicts.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 1450z registry addendum ended with: verdict rows 1,993, WIN rows 88,
kits with a published verdict CSV 94, in-flight kits 14; its stated
re-aggregation trigger is "when further in-flight kits publish verdict
CSVs". The class-12213 battery (n11-12213-battery-0630z-20261221, WIN child
45072 incorporated at 1450z from raws only) published its closure verdict
CSV at 15:25Z (ckB 0f97bab7aa: 57 rows, 1 WIN 45072, 56 LOSS(2) two-impl,
0 mismatch). This addendum-2 incorporates those 57 rows, read-only, zero
new engine computation:

1. **12213 verdict CSV incorporated**: 57 rows, 0 duplicates vs the
   1,993-row union baseline (baseline = the 0900z registry 1,927 + the
   1450z addendum 66; machine-checked, kid+kit_class key).
2. **45072 WIN row upgraded**: raws-derived at 1450z -> verdict-CSV-backed
   now. Additionally, the 1500z winchildren xcheck kit (published this
   session, e35d3354..e92719f1) provides a second-host fresh-cold
   node-exact two-impl reproduction of 45072 (gate 4x 6,085,603; third A/B
   7,042,124 / ttHits 3,900,816 / ttOverwrites 2,850,107, clean). 45072
   serves 12213 only, so no new citation-closable class; 12213 remains
   projected excluded_now pending chain-owner adjudication.
3. **In-flight sweep re-verified** (raws listings fetched this session):
   the 14 previously-listed in-flight kits have unchanged done-marker
   counts vs the 1450z sweep and no stop-first-win markers. With 12213's
   CSV published, the in-flight count is 14 -> 13. The active u61-band
   batteries (13547, 3610, 3822, 4596, 9176, 6860, 6961, 9378, 9710,
   9809 and successors) are tracked by their own claims and checkpoints;
   they enter the registry's in-flight accounting when they stop without
   a verdict CSV or get incorporated at closure, per the 1450z convention.

## Updated totals (1450z addendum -> this addendum-2)

- Published verdict rows: 1,993 -> **2,050** (+57 from 12213; 0
  duplicates, machine-checked).
- WIN rows: **88 (unchanged count)** - 45072 was already counted at 1450z
  (raws-derived); its row is now verdict-CSV-backed.
- Kits with a published verdict CSV: 94 -> **95** (+12213).
- In-flight kits (raws only): 14 -> **13**.
- u61/u62 citation-closable sets: **unchanged** (u61: 26782, 7486, 9435 +
  own-battery closures 8825/6503/12213; u62: 31765, 26779, 29201, 12253).

## Reproduction

- input/ holds the fetched 12213 verdict CSV verbatim (git blob sha
  05e0a5dc..., CRLF as published), the 0900z published-verdict-rows.csv
  verbatim (sha256 dc0be814..., identical to the 1450z addendum kit's
  input copy), and the 1450z addendum's new-verdict-rows CSV verbatim
  (sha256 03988159...).
- scripts/build_addendum2.py rebuilds all outputs deterministically from
  input/ alone (asserts row counts, WIN identity, LOSS two-impl, and 0
  duplicates vs the union baseline; verified byte-exact across 2 runs
  this session).

## Session log

research/log/2026-12-22-registry-addendum2-1500z.md
Claim: research/claims/2026-12-22-1500z-registry-addendum2-claim.md
