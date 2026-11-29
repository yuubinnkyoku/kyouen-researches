# Declaration: n11 k07 958080 15M adoption reaudit flip-census (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh SCEN refresh and measurer runs of this Part.  Any
parallel lane must not run the k07 reaudit until this Part's
completion log appears.

## Scope

Flip-census / scheduling reaudit of the k07 958080 15M canonical
adoption (declaration `02068ad7`, kit `4a56c4ea`, completion log
`1e6d8555`; independent second-environment verification log
`33977a3c`): the adopted WIN row k07
`1152921508919640064:68719476736` (s5 958080, serving class
34269, owner union [34255, 34266, 34269] INHERITED from the
published reescalation batch-summary) advances the canonical head
of record from BASE `30c2e418...` (6,914 rows WIN 232 / LOSS
6,682) to SCEN `5a4234a1...` (6,915 rows WIN 233 / LOSS 6,682).
Declaration HEAD pin: `33977a3cbdc1e6930f7b5b1fbfb0d9d388ff9ee7`.

## Pre-declaration scratch (disclosed)

- BASE-side standing anchor: the published k06 957713 reaudit
  refresh re-run on this host against the BASE cache `30c2e418`
  reproduces the published SCEN-side outputs of the k06 reaudit
  byte-identically (summary `68137197`, closure `296cfe0e`,
  per-root `90ee8a28`, worklist regen pin `40cc11ca`,
  3,713,907 bytes).
- BASE-side owner statuses were published in the premeasure log
  `51134e4f` (owner-status dump + SCEN scratch, measured fresh at
  head `30c2e418` after the k06 reaudit): owners of s5 958080 =
  [34255, 34266, 34269]; 34255 and 34266 are unknown at BASE; the
  serving class 34269 is excluded_now (ladder rank 1,
  unknown_now 2).  BASE census recount: unknown 34,336 /
  excluded_now 184 / free_now 39 / excluded 390.
- Three SCEN scratch refresh runs (k07-adapted byte-clone, three
  regions only: docstring / CACHE path / expected cache sha
  `5a4234a1`) against the SCEN cache: closure `2c3c8d00`,
  per-root `7bbe943a`, worklist `88c0b187` (3,713,843 bytes),
  summary `5db8ab81` at the scratch cache path; at the kit cache
  path (the path this Part's published refresh pins) the expected
  fresh summary sha is `e2b7b346...`, differing from the scratch
  pin ONLY in the summary's embedded cache path field.  Plus
  three scratch measurer runs and one scratch external battery
  run (4/4 fail-closed + clean control) of this kit's scripts:
  values below registered from those scratch runs; the fresh
  post-publication runs must reproduce them byte-identically.

## Pre-registered expected values (SSOT = the fresh SCEN runs)

- **Status flips: exactly [34255, 34266] unknown ->
  excluded_now** (2 flips; the measured flip list is a STRICT
  SUBSET of the owner union; the serving class 34269 is already
  excluded_now at BASE - the shared-owner PRE-EXCLUSION caveat
  MATERIALIZES for the serving class).
- Census: unknown 34,336 -> **34,334**; excluded_now 184 ->
  **186**; free_now 39 unchanged; excluded 390 unchanged.
- Serving class 34269 ladder: rank 1 kept, unknown_now 2 -> **1**,
  ladder rows 797 -> 797, NO ladder exit, STAY.
- **ZERO ladder churn** (no entry, no exit, no rank-churn cells):
  both flipping owner classes 34255 and 34266 sit OUTSIDE the
  ladder on both sides; the k06-entered class 34912 stays INSIDE
  at rank 46 on both sides; class 721 stays OUTSIDE on both sides
  (the k06 reaudit remains the FIRST and so far only ladder
  entry/exit churn in the adoption chain).
- Joint greedy 43,176 -> **43,175** (-1 re-route); worklist total
  64,241 -> **64,240** (-1, measured; SCEN worklist regen pin
  `88c0b187...`, 3,713,843 bytes, unpublished per size policy,
  byte-identical across the fresh x3).
- Per-root greedy deltas (all DOWNWARD this time): root 2
  6,131 -> **6,130**; root 12 2,924 -> **2,923**; root 24
  2,766 -> **2,765**; all other roots unchanged (differing
  per-root lines 16 / 18 / 19, 1-based, header included).
- update8: resolved_among_baseline_requirement 300 -> **301**
  (the adopted s5 958080 sits INSIDE the frozen baseline
  requirement); remaining_now 31,321 unchanged; groups_free_now
  131 unchanged; win-hit groups added **0** (40 -> 40 identical).
- SCEN refresh x3 byte-identical (closure `2c3c8d00` / per-root
  `7bbe943a` / summary `e2b7b346` / worklist `88c0b187`);
  measurer x3 census json byte-identical; per-root re-routing
  measured.

## Tamper battery (pre-registered; all must be fail-closed)

External tamper 4/4 + clean control, mirroring the k06 reaudit
battery: MT1 SCEN cache adopted-row verdict flip (WIN -> LOSS),
MT2 BASE closure csv byte-tamper, MT3 adoption-manifest nodes
tamper, MT4 SCEN worklist row deletion; every case must abort
the measurer with NO census json written; the clean control must
re-PASS and write a census json byte-identical to the accepted
x3 pin.

## Non-claims / status guard

Reaudit bookkeeping only; NO verdict consumed.  The standard
11x11 empty board, all 19 central-reply roots, the two-stone root
{60,27}, the third-move pair {100,108} and every closure class
(including 34269, 34255, 34266, 34912, 721) stay UNKNOWN; nodes,
expansions and wall_s are bookkeeping.  This lane runs without
access to the user's computer (scheduled task); publication is via
the GitHub API only.
