# n11 published-winchild registry addendum-3 (1720z, 2026-12-22): 17044
# closure verdict CSV incorporated (2 rows, 1 WIN 556350), in-flight sweep
# re-verified (16 kits)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone. WIN rows here are
  projection inputs under ifadopted_r6, not adjudicated verdicts.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 1500z registry addendum-2 ended with: verdict rows 2,050, WIN rows 88,
kits with a published verdict CSV 95, in-flight kits 13 (plus the
12213/16246/14568 closure CSVs counted in the combined baseline by the
later stakes). The class-17044 battery (n11-17044-battery-1720z-20261222,
this session) closed at 17:38Z and published its closure verdict CSV
(ck1 4e5ddba0: 2 rows, 1 WIN 556350, 1 LOSS(2) 495295, closure audit
34/34 PASS). This addendum-3 incorporates those 2 rows, read-only, zero
new engine computation:

1. **17044 verdict CSV incorporated**: 2 rows, 0 duplicates vs the union
   baseline of 2,056 unique (kid, kit_class) pairs (baseline = the 0900z
   registry 1,927 + the 1450z addendum 66 + the 1500z addendum2 57, which
   is the 12213 closure rows + the 16246 closure 4 + the 14568 closure 2;
   machine-checked, kid+kit_class key). Note: the "2,113-row combined
   registry" count used by the 17004/17044 stakes double-counts the 57
   12213 closure rows (once as addendum2, once as the closure CSV); the
   pair-unique baseline is 2,056, and this addendum's duplicate check is
   pair-based.
2. **556350 WIN row**: verdict-CSV-backed (closure audit 34/34 PASS, gate
   4/4 node-exact 5,021,573 @15M, third A/B pair-identical 5,834,486
   @15M, two-impl). Dual-service: 556350 serves 17044 + 26776 (u56 band,
   viable_rank 20) -- when a 26776 battery is ever staked, this key is
   pre-measured WIN under this lineage. 495295 (LOSS(2)) serves
   17044 + 26782 (u61 citation-closable, viable_rank 132, adjudication
   pending). 17044 remains projected excluded_now pending chain-owner
   adjudication.
3. **In-flight sweep re-verified** (raws listings fetched this session
   17:41-17:42Z): the 14 previously-listed in-flight kits have unchanged
   done-marker counts vs the 1500z sweep and no stop-first-win markers;
   16831 (1550z) re-measurement at 4 done after its env reset #9;
   17004 (1650z) at 2 done with a stop-first-win marker present
   (closure pending with its managing session). 17044 closed this
   session and is not in-flight.

## Updated totals (1500z addendum-2 -> this addendum-3)

- Published verdict rows: 2,050 -> 2,052 pair-unique (2,112 -> 2,115 in
  the double-counted combined-registry convention used by the stakes).
- WIN rows: 88 -> 89 (556350, verdict-CSV-backed, adoption-pending).
- Kits with a published verdict CSV: 95 -> 96.
- In-flight kits: 13 -> 16 accounting (the 1500z 13 + 16831 + 17004
  staked after that sweep; 17044 closed this session).

## Kit

- scripts/build_addendum3.py: deterministic build (2-run byte-exact),
  asserts every input row count, pair-based duplicate check.
- input/: the 6 baseline pieces + the 17044 closure verdict CSV (all
  fetched from main this session byte-exact vs published pins, or
  produced by this session's 17044 battery).
- output/: new-verdict-rows-addendum3.csv (2 rows), inflight-kit-sweep-1720z.csv
  (16 kits), checks.txt.

Claim: research/claims/2026-12-22-1720z-registry-addendum3-claim.md.
Log: research/log/2026-12-22-registry-addendum3-1720z.md.
