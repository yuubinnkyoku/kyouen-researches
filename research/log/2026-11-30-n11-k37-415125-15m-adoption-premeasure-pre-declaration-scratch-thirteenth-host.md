# n11 k37 415125 15M adoption-premeasure PRE-DECLARATION SCRATCH thirteenth host (2026-11-30)

Thirteenth-host pre-declaration scratch for the k37 415125 15M
adoption premeasure (the LOSS worklist head pinned by the published
twelfth-host k37 reescalation scratch), prepared in the same session
as the same-push k36+k37 twelfth-host pin independent verification,
while the k21 adoption Part is still unpublished by its owner and the
formal k33 WIN-row treatment (WIN-stop rule) is still pending with
the chain owner (single-owner sequencing holds; NOTHING here adopts a
row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch (HEAD c3d9639f... = the
twelfth-host k36 premeasure + k37 reescalation scratches; every pin
of that publication reproduced byte-exactly by this host - see the
same-push independent-verification log; the k21 415109 15M adoption
Part still NOT published).  This scratch pre-measures the successor
worklist head k37 selected by the k36 premeasure.

## Environment reconstruction (all from published bytes, sha-verified)

Identical thirteenth-host environment as the same-push verification
log: pinned inputs sha-verified; gate sources trio 154f3b7a
sha-verified; zig 0.13.0 d45312e6... verified; gate built with
`zig c++ -std=c++20 -O2` (thirteenth-host binary 8fb5325d...); the k18
CALIBRATION raw byte-exact 04975a19... including wall_s 5.  The
hand-merge chain is byte-exact through the k37 SCEN candidate (the
TWENTY steps through the k36 SCEN 86c87f57... of the same-push
verification log plus the k37 row below = TWENTY-ONE steps).

## k37 SCEN candidate (machine-typed)

The k37 SCEN candidate = the k36 SCEN candidate 86c87f57...
(6,944 rows WIN 235 / LOSS 6,709) sort-inserted with the single k37
LOSS row `s5verdict,1152921504606848033,137438953472,5,2,3836181`
(the GATE-PASS 90,15000000,2,3836181 row pinned by the published k37
reescalation scratch): (lo,hi)-ordered insert at row-pos 0-based 122,
giving 6,945 rows WIN 235 / LOSS 6,710, sha256
f6535c2d233fe797d5fbcd8b350d0f32e6b6da850d79b039ac9c81f0b8d4d3ad.

## k37 premeasure clone (three-region byte-clone)

refresh-premeasure-k37-415125.py sha256
ba428ec2e42e8d61fe936cc3a04733cf4122f519921991bc0010568ac5717884:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region is
machine-verified byte-identical by reverting the three regions against
the published original.  The clone docstring is NEWLY WRITTEN for this
host (disclosed).  Run 3x from cold (~59 s each): all outputs
BYTE-IDENTICAL across the three runs - refresh-summary
24372ac28cb1e6d9e15c9497630a01e5f9e96ad347cbd4c9d7c17a0dc4084550,
closure-classes
b42c4106c6266e85dc1c76e31ec697a0e5893ebf5cfb66de5d0df1c7fd2d69c0,
per-root-coverage
93f9e17463a35265fa87efe4323bbc560ab0b0842839d30650a1b91b0fb7eda7,
probe-worklist
e2ef34cc1cc6e0f6b806ede4846f49813ee7a9f8637b255fda84e73114954c88
3,711,926 B.

## k36 baseline (same host)

The BASE side of the delta is this host's own k36 premeasure output
(three runs byte-identical AND byte-identical to the published
twelfth-host pins - see the same-push verification log), i.e. a
same-host byte-verified baseline.

## MEASURED pre-registered deltas (k36 premeasure baseline -> k37 SCEN)

- **census: ZERO flips** (unknown 34,331 / excluded_now 189 /
  free_now 39 / excluded 390 IDENTICAL on both sides; the k37 row is
  a LOSS row, so the Part EW/EM win-hit mechanism cannot fire).
  Cross-checked by the same independent offline measurer as the k36
  step (SEVEN calibration entries ALL PASS; census reimplementation
  reproduces both side censuses exactly).
- **MEASURED owner union of s5 415125 = [12264, 12316, 12347,
  34681]** (graph s4_cost membership; all three co-owners are
  OFF-LADDER, absent from the 796-row closure ladder - the k36
  on-ladder co-owner pattern does NOT repeat here).
- dual frame: cost frames 12264 5 -> 4, 12316 108 -> 107, 12347
  110 -> 109, 34681 112 -> 111; direct frames 12264 5 -> 4,
  **12316 73 -> 73 NO DROP AND 12347 89 -> 89 NO DROP - the SECOND
  observation of TWO simultaneous direct-frame non-drops in one
  adoption step (the k37 row is a NON-IMMEDIATE descendant of both
  12316 and 12347; the first double was k34 12323/12335;
  disclosed)**, 34681 99 -> 98.
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO, NO
  tie-crossing; SINGLE-cell churn: the serving class 12264 rank 1
  unknown_now 5 -> 4 via its OWN row.
- worklist 64,207 -> 64,206 (-1, single-serving: the adopted key
  415125 was listed ONCE in the baseline probe-worklist, probe_order 1
  serving 12264): new head **k38 = s5 415126, key
  1152921504606848033:274877906944, legal 89, serving class 12264,
  class_unknown_now 4**; second s5 415127 key
  1152921504606848033:549755813888 legal 91; third s5 415128 key
  1152921504606848033:70368744177664 legal 79.
- update8 resolved 330 -> 331 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged).
- joint greedy 41,098 -> 41,097 (-1) - back to the single-step
  pattern after the k36 +2,462 cascade; unique_groups 2,115
  unchanged.  root 0 greedy_union 2,922 -> 2,921 AND the customary
  root-5 single reroute 2,837 -> 2,836; free_thirds_now and
  uncovered_thirds_now churn ZERO on all roots.
- group_best_options_nonfree 2,076 unchanged.
- inputs 6,944 -> 6,945; cache_rows_in_universe 1,100 -> 1,101;
  known_universe_indices 1,123 -> 1,124.  board_verified_free 39
  unchanged.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads will be
byte-identical to the published SCEN pins, the k34..k36 LOSS rows
adopted into merged heads byte-identical to the k34..k36 SCEN
candidates 6fab65dc... / d326c729... / 86c87f57..., and the worklist
head at the k37 selection equal to s5 415125.  If any adoption Part
produces a different merged head, or if the chain owner's formal k33
WIN treatment does not adopt the k33 row (WIN-stop), this scratch is
VOID as a pre-registration and the formal k37 premeasure must
re-derive everything fresh (the SCEN candidate, clone and outputs
remain reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for any root, NOT a win-hit, NOT a coverage event, and NOT an
adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264, 12316, 12347, 34681 and all co-owners): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The same-push k38 reescalation scratch pre-measures the new
  worklist head k38 selected here (s5 415126) at the 15M budget.
- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the SCEN candidates (regenerable from the k16 head +
  the published rows), and the sha-pinned planning inputs.
- Working tree /home/user/lane72/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log and the same-push verification log (gate sources 154f3b7a trio,
  zig d45312e6, gate_runner 2f69483d, third_impl 08ea958f).
- Re-fetch latest main before any further step (hourly parallel runs;
  the k22 adoption Part stays gated on the owner's k21 adoption Part;
  the k33 formal WIN treatment stays with the chain owner).
