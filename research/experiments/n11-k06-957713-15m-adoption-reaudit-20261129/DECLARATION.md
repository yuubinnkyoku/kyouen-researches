# Declaration: n11 k06 957713 15M adoption reaudit flip-census (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh SCEN refresh and measurer runs of this Part.  Any
parallel lane must not run the k06 reaudit until this Part's
completion log appears.

## Scope

Flip-census / scheduling reaudit of the k06 957713 15M canonical
adoption (declaration `babe9e73`, kit `bba7f133`, completion log
`e4b09c9ac`): the adopted WIN row k06
`1152921504624676864:68719476736` (s5 957713, serving class
34269) advances the canonical head of record from BASE
`dadd3d4d...` (6,913 rows WIN 231 / LOSS 6,682) to SCEN
`30c2e418...` (6,914 rows WIN 232 / LOSS 6,682).  Declaration
HEAD pin: `a6ad56ce324a3cb4d06f200bd59f49bbf522a327`.

## Pre-declaration scratch (disclosed)

- BASE-side reproduction: the published k05 956329 reaudit
  refresh re-run on this host against the BASE cache `dadd3d4d`
  reproduces the published SCEN-side outputs of the k05 reaudit
  byte-identically x1 (summary `1a6168bf`, closure `f090a663`,
  per-root `eff8148b`, worklist regen pin `e194a424`,
  3,713,498 bytes).
- BASE-side census statuses of the k06 owner union, MEASURED at
  BASE from graph `54f9c364` + update8 `b658290a` + head cache
  `dadd3d4d` (the naive-flip prerequisite of the k06 adoption
  declaration): owners of s5 957713 = [34207, 34269, 34912]
  (recomputed here, agrees with the adoption kit batch-summary);
  **34207 is unknown at BASE; 34269 is excluded_now (serving
  class, ladder rank 1, unknown_now 3) AND the non-serving owner
  34912 is ALSO pre-excluded at BASE (excluded_now, outside the
  ladder, cost-unknown 56)**.  BASE census recount: unknown
  34,337 / excluded_now 183 / free_now 39 / excluded 390.
- One SCEN scratch refresh run (k06-adapted byte-clone, three
  regions only: docstring / CACHE path / expected cache sha
  `30c2e418`) against the SCEN cache, plus one scratch measurer
  run of this kit's measurer script: values below registered
  from those scratch runs; the fresh post-publication runs must
  reproduce them byte-identically.

## Pre-registered expected values (SSOT = the fresh SCEN runs)

- **Status flips: exactly [34207] unknown -> excluded_now** (1
  flip; the measured flip list is a STRICT SUBSET of the owner
  union; serving class 34269 AND the non-serving owner 34912 are
  already excluded_now at BASE - the shared-owner PRE-EXCLUSION
  caveat MATERIALIZES for the serving class AND for a non-serving
  owner, the first such double materialisation in the adoption
  chain).
- Census: unknown 34,337 -> **34,336**; excluded_now 183 ->
  **184**; free_now 39 unchanged; excluded 390 unchanged.
- Serving class 34269 ladder: rank 1 kept, unknown_now 3 -> **2**,
  ladder rows 797 -> 797, NO ladder exit, STAY.
- **Ladder entry/exit churn (the FIRST in the adoption chain;
  k01-k05 reaudits all measured zero churn)**: the pre-excluded
  owner class 34912 owns the adopted k06 row itself, so its
  cost-unknown drops 56 -> 55 (NOT via a status flip) and it
  CROSSES the ladder admission boundary: **34912 ENTERS the
  ladder at rank 46**, displacing the previous rank-68 member
  **class 721 (unknown_now 56, unchanged) OUT** of the 797-row
  list, with EXACTLY **22 rank-churn cells** below rank 46,
  pre-registered cell-by-cell:
  1016 46->47, 4137 48->49, 4725 49->50, 5596 50->51, 6203
  47->48, 6239 51->52, 7791 52->53, 8247 53->54, 8816 54->55,
  10237 61->62, 13080 62->63, 13938 55->56, 14102 67->68,
  14295 63->64, 15601 56->57, 17061 57->58, 23426 58->59,
  23966 64->65, 25487 65->66, 26776 66->67, 29046 59->60,
  34197 60->61.
- Joint greedy 43,176 -> **43,176** (NO re-route, unlike the k05
  adoption); worklist total 64,243 -> **64,241** (-2, measured;
  SCEN worklist regen pin `40cc11ca...`, 3,713,907 bytes,
  unpublished per size policy, byte-identical across the fresh
  x3).
- Per-root greedy deltas (OPPOSITE directions this time): root
  12 2,923 -> **2,924** (rises); root 24 2,767 -> **2,766**
  (drops); all other roots unchanged.
- update8: resolved_among_baseline_requirement 299 -> **300**;
  remaining_now 31,321 unchanged; groups_free_now 131 unchanged;
  win-hit groups added **0** (40 -> 40 identical).
- SCEN refresh x3 byte-identical (closure / per-root / summary /
  worklist); measurer x3 census json byte-identical; per-root
  re-routing measured.

## Tamper battery (pre-registered; all must be fail-closed)

External tamper 4/4 + clean control (byte tamper in each of the
SCEN closure / per-root / summary / census json -> the measurer's
pin checks fail-closed; clean control re-PASS), mirroring the
k05 reaudit battery.

## Non-claims / status guard

Reaudit bookkeeping only; NO verdict consumed.  The standard
11x11 empty board, all 19 central-reply roots, the two-stone root
{60,27}, the third-move pair {100,108} and every closure class
(including 34269, 34207, 34912, 721) stay UNKNOWN; nodes,
expansions and wall_s are bookkeeping.  This lane runs without
access to the user's computer (scheduled task); publication is via
the GitHub API only.
