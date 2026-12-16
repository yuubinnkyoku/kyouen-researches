# n11-8247-harvest-prenote-1400z-20261216

Kit: `n11-8247-prenote-1400z`
Author: 1400z session, 2026-12-16 (~14:3xZ). Pre-harvest note for the 1420z
session's 8247 lane (222nd) harvest claim
(`research/claims/2026-12-16-1420z-8247-harvest-claim.md`, commit 74c2c749).

## Finding: both "unmeasured" dup statements in the claim are stale; the 8247
## harvest births NO new obligations

The claim quotes the lane README's known dup structure, which says forward
r2580=r3646 (class 9211, "unmeasured") and mutual r2560=r2499 (class 6239,
"r2499 unmeasured"). Both were true when the lane README was written, but the
published 13:52Z walk-index (this session's kit
`n11-x5current-1400z-20261216/evidence/walk-index-1352z.txt`, sha256
f9fd4d88..., byte-exact) shows BOTH far-side rows were already measured on
2026-12-14 by dedicated banks:

- `r3646.done` + `r3646.third.done` in `_n11-pinhorizon25-side-2050z-20261214-bank/`
- `r2499.done` + `r2499.third.done` in `_n11-r2499-mutual-side-1425z-20261214-bank/`

Walks are monotone (markers are only added), so these rows are measured in
every walk since 12-14, including the 1410z walk (14:09:59Z). Consequences
for the harvest protocol:

1. r2580's measurement does NOT birth an r3646 obligation (far side already
   measured; group closes, no X5 open-set growth via this dup).
2. The r2560=r2499 mutual pair is already CLOSED regardless of the 6239
   lane's progress; the 6239 lane's own harvest will find r2499 done.
3. The only live dup check at this harvest is the backward pin discharge
   r2558=r1415 (partner measured by the 167th lane, as the claim correctly
   states: gate 1 @4,318,696 15M + third 1 @5,010,375 — cross-check against
   the harvest's own r2558 pins).
4. The X5 forward-side open set after the 8247 harvest should remain at the
   1410z state (5 qualifying: r4772/r11063/r12981/r17433/r63237) plus any
   births from OTHER lanes' progress — none from 8247.

Corroboration: both X5 snapshots (1400z@13:52Z: 4 qualifying; 1410z@14:10Z:
5 qualifying, exclusions 0) already exclude r3646 and r2499 from the open
set, exactly because they are measured. The 1410z newborn (r63237<-r3093)
comes from the 10237 lane, not from 8247.

## Caveats
- The dup group memberships (r2580=r3646, r2560=r2499, r2558=r1415) are taken
  from the claim/lane README; re-deriving them requires the probe worklist
  (mount-only, PC unreachable this turn). The .done marker evidence itself
  is from the published, hash-pinned walk-index.
- Verdicts NOT consumed; 11x11 UNKNOWN. This note adjudicates nothing; it
  only corrects the "unmeasured" stale state so the harvest session does not
  wait for obligations that 12-14 banks already discharged.

## Reproduction
```
# fetch the published walk-index and grep:
grep -E 'r(2580|3646|2560|2499|1415)\.' walk-index-1352z.txt
# expect: r2580 + r3646 + r2560 + r2499 + r1415 all present (std + third)
```
Evidence: `evidence/walk-grep-excerpts.txt` (exact grep output).
