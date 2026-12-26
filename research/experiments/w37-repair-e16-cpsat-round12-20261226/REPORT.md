# Round12 repair-cpsat (task-51): exact CP-SAT bounded repair from verified E=16 near-halves

Scratch-only, untracked, no commits/tracked edits. All 156 E=16 records of the tracked
round11 near-split data were independently validated from wplane geometry. CP-SAT bounded
repair produced valid 2-covers, but **all obtained witnesses belong to existing known
orbits**; no new profile, no asymmetric/new-orbit candidate and no repair with t < 44.

## Input validation (`validate_inputs.py`, `geom.txt`, `candidates_e16.json`)

`geom.txt` is `wplane.build(7)["iso_lines"]` (400 isotropic lines, 8 points each). For every
E=16 record (`gen2_quick_low.json` 146, `r9_quick_low.json` 10):
C = bits of `hex` is a 200-line m=4 cover (every point load 4); H is 100 distinct lines,
H subset C, loads histogram `{1:16, 2:368, 3:16}`, E=16, D=32, exactly 16 excess points
(load 3) and 16 deficient points (load 1). Gen2 E=16 breakdown: 77 NEW_ONLY (class60=50,
111=11,116=10,134=6) + 69 round9_profile_match (class37); r9 10. Geometry mismatches 0.

## Known-family reconstruction and H0 distances (`reconstruct_known1428.py`)

Tracked `pseudo_full_240.log` expanded through the quotient B_pseudo model:
1428 solutions, all 1428 distinct and verified 100 lines/loads{2:400}. Exact skew common-
neighbor profiles: H_A 586, H_B 428, Y0_type 414 (matches K3316). Stored in
`known1428_masks.json`. For each H0, t(Z)=100-|H0 cap Z| over all 1428 fixed masks
(`known1428_distances.json`, `nearest_known_hints.json`):
- minimum distance over all 156 H0 is **t=44** (unique: gen2_4598, class37);
- t=46 for gen2_1633(class134), gen2_4356(class116), gen2_8934(class60), gen2_10139(class116);
- all other H0 have nearest fixed-known distance 48..65.
Thus t<44 would prove a cover outside the fixed known1428 list; t<59 for gen2_404 would
be closer than any fixed list member (yet root's t=39 and our orbit walks show the fixed
list is only a slice of the Sp orbit).

## CP-SAT model (`repair_cpsat.py`)

Binary x_l for all 400 lines; sum_{l ni p} x_l = 2 for all 400 points; sum x_l=100.
Minimize t := sum_{l not in H0} x_l = |H' \ H0| = |H0 \ H'| (half Hamming distance to H0).
OR-Tools 9.15 CP-SAT, 8 workers per instance. Every FEASIBLE/OPTIMAL witness is re-verified
from geom.txt and its exact skew profile is recomputed. `obj_bound` below is the solver's
reported lower bound on t (not independently audited); FEASIBLE is not optimality.

### Pilot (H0 indicator hint, 30 s, seed 1) — `pilot.jsonl`

| id | status | t | obj_bound | profile | ovY0 | known-orbit evidence |
|---|---|---:|---:|---|---:|---|
| gen2_404 | FEASIBLE | 70 | 21 | H_A | 30 | not in fixed1428; random Sp transvection walk hit known1428 at iter **63421** |

### Batch A: valid hint = nearest fixed known1428 member, 60 s, seed 20261226 — `batchA_validhint.jsonl`

| id | nearest known t | status | t returned | obj_bound | profile | direct in fixed known1428 | ovY0 |
|---|---:|---|---:|---:|---|---|---|
| gen2_1633 | 46 | FEASIBLE | 46 | 21 | H_A | yes | 33 |
| gen2_4356 | 46 | FEASIBLE | 46 | 21 | H_A | yes | 33 |
| gen2_8934 | 46 | FEASIBLE | 46 | 18 | H_A | yes | 25 |
| gen2_10139 | 46 | FEASIBLE | 46 | 21 | H_B | yes | 25 |

All four returned exactly the hinted nearest known member (no improvement found in 60 s).
(gen2_1633 and gen2_4356 have the same nearest known mask `31130110...`.)

### Batch B: valid hint = nearest fixed known1428 member, 60 s, seed 20261227 — `batchB_validhint.jsonl`

| id | nearest known t | status | t returned | obj_bound | profile | direct in fixed known1428 | ovY0 |
|---|---:|---|---:|---:|---|---|---|
| gen2_4598 | 44 | FEASIBLE | 44 | 20 | Y0_type | yes | 16 |
| gen2_5025 | 48 | FEASIBLE | 48 | 18 | H_A | yes | 24 |
| gen2_404 | 59 | FEASIBLE | 59 | 21 | H_B | yes | 28 |

Again each returned the hinted fixed member unchanged. All three direct masks are in the
1428 fixed list.

Our independent walk check of root's `repair_idx404.json` (t=48, Y0_type, ovY0=31) also hit
known1428 (seed 20261226, iter 133207), consistent with root's hit at iter4034 with a
different RNG stream.

## Verdict and limits

- 8 valid 2-cover witnesses obtained in total across 8 distinct CP-SAT invocation records
  (gen2_404 appears twice with different solutions t70/t59); 100 distinct lines loads{2:400}
  all independently verified. Profiles only known H_A/H_B/Y0_type.
- 7/8 were direct members of fixed known1428; the remaining pilot t70 H_A hit known1428
  by random Sp walk. Hence 8/8 are existing known-orbit members; no new profile and no
  new-orbit candidate.
- No repair with t<44 was found; all optimality gaps remain open (best solver lower bound
  seen 18, always far below incumbent). UNKNOWN/incumbents are not nonexistence or minimum
  claims. Valid-nearest-hint runs did not improve the hint within 60 s at 8 workers.
- Root separately reported gen2_675 t=39 (H_A, hit1428 iter92654), gen2_1347 t=67,
  r9_128 t=75, all existing known orbits; those are root's runs, not produced here.
- Timebox: ~24 min wall. No further batches launched per lead instruction.
