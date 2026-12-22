# n11 published-winchild registry addendum (1450z, 2026-12-22): 66 new
verdict rows (6503 + path-corrected 11735) + 1 raws-derived WIN (12213) +
in-flight kit sweep

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's alone. WIN rows here are
  projection inputs under ifadopted_r6, not adjudicated verdicts.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 0900z published-winchild registry (n11-published-winchild-registry-
0900z-20261222) swept 108 kit paths: 92 kits with a published
costchild-verdict CSV (1,927 rows, 86 WIN) and 16 in-flight kits with
raws only. This addendum re-aggregates everything published since, with
zero new engine computation:

1. **6503 (closed 1230z, closure claim 201c2d71)**: 8 verdict rows
   (STOP_AT_WIN 3/61 + 5 post-stop in-flight completions), 1 WIN child
   162806 (30M battery resolution: gate b-pass node-exact 17,537,418,
   third A/B pair-identical 20,816,244 @30M). 162806 serves 4364 + 6503
   (u61 children CSV row 182); 4364 already has its own published WIN
   child 162791 (4364 kit, in the 0900z registry), so **no new
   citation-closable class**.
2. **11735 (path correction)**: the 0900z registry fetch list derived the
   kit path n11-11735-battery-0600z-20261220, which does not exist; the
   actual kit is n11-11735-battery-0955z-20261220 (the known
   claim-time != kit-time derivation hazard, 8th observed instance).
   Its verdict CSV has 58 rows, 0 WIN: **11735 is a complete battery
   (58/58 keys, all LOSS(2) two-impl @15M/30M per row)** with no WIN
   child; the class remains in the viable set (not excluded_now). These
   58 rows were entirely missing from the 0900z registry.
3. **12213 (raws-derived WIN, verdict CSV still unpublished)**: the kit
   (n11-12213-battery-0630z-20261221) has 57 done markers and
   stop-first-win.txt `STOP_FIRST_WIN 45072 14:14:10Z`. From the
   published raws: 45072 gate 4x node-exact 6,085,603 @15M, third A/B
   pair-identical 7,042,124/3,900,816 @15M, WIN(1) two-impl. 45072
   serves 12213 only (u61 children CSV row 6633, serves_count 1), so
   **no new citation-closable class**; 12213 is projected excluded_now
   pending chain-owner adjudication, same semantics as the 0900z
   citation-closable set. The verdict-CSV publication remains with the
   12213 kit owner; this addendum cites the raws.
4. **In-flight kit sweep (raws listings fetched this session)**: the
   other 14 in-flight kits (3717, 5947, 6397, 6419, 6475, 11605, 11941,
   29231, 30208, 32595, 33301, 34106, 34700, 34885) have no
   stop-first-win markers; done-marker counts are recorded in
   output/inflight-kit-sweep-1450z.csv. No other unpublished WIN child
   exists among them.

## Updated totals (0900z registry -> this addendum)

- Published verdict rows: 1,927 -> **1,993** (+8 from 6503, +58 from
  11735; 0 duplicates, machine-checked against the 0900z registry).
- WIN rows: 86 -> **88** (+162806, +45072).
- Kits with a published verdict CSV: 92 -> **94** (+6503, +11735).
- In-flight kits (raws only): 16 -> **14** (11735 incorporated via path
  correction; 12213 raws-terminal STOP, WIN row incorporated here).
- u61/u62 citation-closable sets: **unchanged** (u61: 26782, 7486, 9435
  + own-battery closures 8825/6503; u62: 31765, 26779, 29201, 12253).
  Both new WIN children are single-service or already-closed duals.

## Reproduction

- input/ holds the two fetched verdict CSVs (6503, 11735) verbatim, the
  12213 raw excerpts (stop-first-win.txt, gate/third rows for 45072),
  and the 0900z published-verdict-rows.csv verbatim (for the duplicate
  cross-check; identical content to the 0900z registry kit's output).
  scripts/build_addendum.py rebuilds all outputs deterministically from
  input/ alone (asserts row counts, WIN identity, and 0 duplicates vs
  the 0900z registry; verified byte-exact across 2 runs this session).

## Session log

research/log/2026-12-22-registry-addendum-1450z.md
Claim: research/claims/2026-12-22-1450z-registry-addendum-claim.md
