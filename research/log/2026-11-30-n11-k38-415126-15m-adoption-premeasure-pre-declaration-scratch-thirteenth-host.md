# n11 k38 415126 15M adoption-premeasure PRE-DECLARATION SCRATCH thirteenth host (2026-11-30)

Thirteenth-host pre-declaration scratch for the k38 415126 15M
adoption premeasure (the LOSS worklist head pinned by the published
k38 415126 15M reescalation scratch), run in the same lane session
that published the k36+k37 twelfth-host pin independent verification,
the k37 premeasure and the k38 reescalation scratches (HEAD 5cbe0ca0...),
while the k21 adoption Part is still unpublished by its owner and the
formal k33 WIN-row treatment (WIN-stop rule) is still pending with
the chain owner (single-owner sequencing holds; NOTHING here adopts a
row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
5cbe0ca0... = the thirteenth-host k36+k37 verification + k37 premeasure
+ k38 reescalation scratches; NO newer hourly-run publication was
present at scratch time).  This scratch pre-measures the successor
worklist head k38 selected by the k37 premeasure.

## Host-environment note (disclosed)

Between the same-session k38 reescalation scratch and this premeasure
the sandbox environment was RESET: the local git clone and its
credential store were lost and package installation is blocked in the
reset sandbox (no git binary).  All lane artifacts either survived or
were regenerated deterministically from published bytes; publication
of this and the same-push k39 scratch goes through the GitHub
connector (push_files on main).  Nothing below depends on any
unreproducible local state: the k37 SCEN base was re-verified
byte-exact against the published k37 SCEN pin f6535c2d... before use,
and every pin below is re-checkable from the published bytes.

## Environment reconstruction (all from published bytes, sha-verified)

Identical thirteenth-host environment as the published k37 premeasure
log: pinned planning inputs sha-verified (dependency graph 54f9c364...,
Board independent.py 954d3a10..., evidence policy 78655e94...,
quarantine 81d23160..., update8 plan b658290a...; all six pins
re-verified by the clone's FAIL-closed pin block at run time); gate
sources trio 154f3b7a...; zig 0.13.0 d45312e6...; thirteenth-host
gate binary 8fb5325d...; k18 calibration raw byte-exact 04975a19...
including wall_s 5.  The hand-merge chain is byte-exact through the
k37 SCEN candidate f6535c2d... (the TWENTY-ONE steps of the k37
premeasure plus the k38 row below = TWENTY-TWO steps).

## k38 SCEN candidate (machine-typed)

The k38 SCEN candidate = the k37 SCEN candidate f6535c2d...
(6,945 rows WIN 235 / LOSS 6,710) sort-inserted with the single k38
LOSS row `s5verdict,1152921504606848033,274877906944,5,2,4020057`
(the GATE-PASS 89,15000000,2,4020057 row pinned by the published k38
reescalation scratch): (lo,hi)-ordered insert at row-pos 0-based 123,
giving 6,946 rows WIN 235 / LOSS 6,711, sha256
ee8f01a74e3f018ba6952f3805068a23cd547885e169c1d37da5cdbfddc243ac.

## k38 premeasure clone (three-region byte-clone)

refresh-premeasure-k38-415126.py sha256
827ab046d7eda8fb65cd79cdecc34de6f933cc65008f4e87dc6b40c22118ec9b:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region is
machine-verified byte-identical by reverting the three regions against
the published original.  The clone docstring is NEWLY WRITTEN for this
host (disclosed).  Run 3x from cold (~59-60 s each): all outputs
BYTE-IDENTICAL across the three runs - refresh-summary
226018c5d9d7cf79fb031fc0f861ca1bbae2b24909ea4417af9e47823f8a3ca2,
closure-classes
2b1d35b6d38d8e4aeecc9c9c463e3924aee7d23eb05326f3ee68f43284138a66,
per-root-coverage
62a555a5c09308e23808959a863b0b9ebf16f8b3e1d2493d3e23b6d659951e82,
probe-worklist
fc2387ef51ce94f56929bdf1abaee5701ac97f960c8dcd33380debbaeb0aa473
(stdout JSON d7a123f4e51da78a505fa9d3a654b797550de570af2487930eec451b697bb8cd).

## k37 baseline (same host)

The BASE side of the delta is this host's own k37 premeasure output
(three runs byte-identical; refresh-summary pins reproduced in the
same-push verification log), i.e. a same-host byte-verified baseline.

## MEASURED pre-registered deltas (k37 premeasure baseline -> k38 SCEN)

- **census: ZERO flips** (unknown 34,331 / excluded_now 189 /
  free_now 39 / excluded 390 IDENTICAL on both sides; the k38 row is
  a LOSS row, so the Part EW/EM win-hit mechanism cannot fire).
  Cross-checked by the same independent offline measurer as the k36
  and k37 steps (SEVEN calibration entries ALL PASS; census
  reimplementation reproduces both side censuses exactly, flip list
  EMPTY).
- **MEASURED owner union of s5 415126 = [12264, 12320, 12340,
  33261]** (graph s4_cost membership; all three co-owners are
  OFF-LADDER, absent from the 796-row closure ladder - the k36
  on-ladder co-owner pattern does not repeat here either).
- dual frame: cost frames 12264 4 -> 3, 12320 106 -> 105, 12340
  112 -> 111, 33261 108 -> 107; direct frames 12264 4 -> 3,
  **12320 72 -> 72 NO DROP AND 12340 86 -> 86 NO DROP - the THIRD
  observation of TWO simultaneous direct-frame non-drops in one
  adoption step (the k38 row is a NON-IMMEDIATE descendant of both
  12320 and 12340; first double k34 12323/12335, second k37
  12316/12347; disclosed)**, 33261 95 -> 94.
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO, NO
  tie-crossing; SINGLE-cell churn: the serving class 12264 rank 1
  unknown_now 4 -> 3 via its OWN row.
- worklist 64,206 -> 64,205 (-1, single-serving: the adopted key
  415126 was listed ONCE in the baseline probe-worklist, probe_order 1
  serving 12264): new head **k39 = s5 415127, key
  1152921504606848033:549755813888, legal 91, serving class 12264,
  class_unknown_now 3**; second s5 415128 key
  1152921504606848033:70368744177664 legal 79; third s5 415129 key
  1152921504606848033:16777216 legal 88.
- update8 resolved 331 -> 332 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged).
- joint greedy 41,097 -> 41,096 (-1) - single-step pattern;
  unique_groups 2,115 unchanged.  root 0 greedy_union 2,921 -> 2,920
  AND the customary root-5 single reroute 2,836 -> 2,835;
  free_thirds_now and uncovered_thirds_now churn ZERO on all roots.
- group_best_options_nonfree unchanged (byte-equal both sides).
- inputs 6,945 -> 6,946; cache_rows_in_universe 1,101 -> 1,102;
  known_universe_indices 1,124 -> 1,125.  board_verified_free 39
  unchanged.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads will be
byte-identical to the published SCEN pins, the k34..k37 LOSS rows
adopted into merged heads byte-identical to the k34..k37 SCEN
candidates 6fab65dc... / d326c729... / 86c87f57... / f6535c2d..., and
the worklist head at the k38 selection equal to s5 415126.  If any
adoption Part produces a different merged head, or if the chain
owner's formal k33 WIN treatment does not adopt the k33 row
(WIN-stop), this scratch is VOID as a pre-registration and the formal
k38 premeasure must re-derive everything fresh (the SCEN candidate,
clone and outputs remain reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for any root, NOT a win-hit, NOT a coverage event, and NOT an
adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264, 12320, 12340, 33261 and all co-owners): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The same-push k39 reescalation scratch pre-measures the new
  worklist head k39 selected here (s5 415127) at the 15M budget.
- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the SCEN candidates (regenerable from the k16 head +
  the published rows), and the sha-pinned planning inputs.
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.
- Re-fetch latest main before any further step (hourly parallel runs;
  the k22 adoption Part stays gated on the owner's k21 adoption Part;
  the k33 formal WIN treatment stays with the chain owner).
