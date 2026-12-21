# Declaration: n11 k05 956329 15M adoption reaudit flip-census (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh SCEN refresh and measurer runs of this Part.  Any
parallel lane must not run the k05 reaudit until this Part's
completion log appears.

## Scope

Flip-census / scheduling reaudit of the k05 956329 15M canonical
adoption (declaration `22797323`, kit `cb5e9ed`, completion log
`92698622`): the adopted WIN row k05
`1152921504624672770:68719476736` (s5 956329, serving class
34269) advances the canonical head of record from BASE
`d1d68c24...` (6,912 rows WIN 230 / LOSS 6,682) to SCEN
`dadd3d4d...` (6,913 rows WIN 231 / LOSS 6,682).  Declaration
HEAD pin: `92698622efffe99dcfe137d3ae950b78d45abee3`.

## Pre-declaration scratch (disclosed)

- BASE-side reproduction: the published k04 941211 reaudit
  refresh (byte-clone template) re-run on this host against the
  BASE cache `d1d68c24` reproduces the published SCEN-side
  outputs of the k04 reaudit byte-identically x1 (closure
  `89b6317d`, per-root `036cca1f`, summary `1d5ccb8b`).
- BASE-side census statuses of the k05 owner union, MEASURED at
  BASE from graph `54f9c364` + update8 `b658290a` + head cache
  `d1d68c24` (the naive-flip prerequisite of the k05 adoption
  declaration): owners of s5 956329 = [34080, 34081, 34269, 34903]
  (recomputed here, agrees with the inherited batch-summary);
  **34080 / 34081 / 34903 are unknown at BASE; 34269 is
  excluded_now (serving class, ladder rank 1, unknown_now 4)**.
  BASE census recount: unknown 34,340 / excluded_now 180 /
  free_now 39 / excluded 390.
- One SCEN scratch refresh run (k05-adapted byte-clone, three
  regions only: docstring / CACHE path / expected cache sha
  `dadd3d4d`) against the SCEN cache: values below registered
  from that scratch; the fresh post-publication runs must
  reproduce them byte-identically.

## Pre-registered expected values (SSOT = the fresh SCEN runs)

- **Status flips: exactly [34080, 34081, 34903] unknown ->
  excluded_now** (3 flips; the measured flip list is a STRICT
  SUBSET of the owner union; serving class 34269 is already
  excluded_now at BASE - the shared-owner PRE-EXCLUSION caveat
  MATERIALIZES for the serving class exactly as for k04).
- Census: unknown 34,340 -> **34,337**; excluded_now 180 ->
  **183**; free_now 39 unchanged; excluded 390 unchanged.
- Serving class 34269 ladder: rank 1 kept, unknown_now 4 -> **3**,
  ladder rows 797 -> 797, NO ladder exit, NO rank churn, closure
  churn 0.
- Joint greedy 43,177 -> **43,176**; worklist total 64,244 ->
  **64,243** (SCEN worklist regen pin `e194a424...`,
  3,713,498 bytes, unpublished per size policy, byte-identical
  across the fresh x3).
- Per-root greedy deltas: root 12 2,924 -> **2,923**; root 24
  2,768 -> **2,767**; all other roots unchanged.
- update8: resolved_among_baseline_requirement 298 -> **299**;
  remaining_now 31,321 unchanged; groups_free_now 131 unchanged;
  win-hit groups added **0**.
- SCEN refresh x3 byte-identical (closure / per-root / summary /
  worklist); measurer x3 census json byte-identical; per-root
  re-routing measured.

## Tamper battery (pre-registered; all must be fail-closed)

External tamper 4/4 + clean control (byte tamper in each of the
SCEN closure / per-root / summary / census json -> the measurer's
pin checks fail-closed; clean control re-PASS), mirroring the k04
reaudit battery.

## Non-claims / status guard

Reaudit bookkeeping only; NO verdict consumed.  The standard
11x11 empty board, all 19 central-reply roots, the two-stone root
{60,27}, the third-move pair {100,108} and every closure class
(including 34269, 34080, 34081, 34903) stay UNKNOWN; nodes,
expansions and wall_s are bookkeeping.  This lane runs without
access to the user's computer (scheduled task); publication is via
the GitHub API only.
