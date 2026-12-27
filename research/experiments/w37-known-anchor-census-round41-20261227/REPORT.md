# Round41 — Deterministic PSp-transport census of known anchored-C4 completions

Task: task-198. All new files are under `scratch/known-anchor-gen-round41/`; no commits and no tracked edits.

## 1. Headline result (constructive, exact for the six known orbits)

Using the six tracked known PSp(4,7) 2-cover orbits O1..O6 and the tracked order-144
anchor stabilizer H, a deterministic transport census produces:

| quantity | value |
|---|---:|
| anchored-C4 raw completions in known six orbits | **37,296** |
| expected conditional total (round38 table) | 37,296 |
| difference | **0** |
| distinct H-orbits | **286** |
| sum of orbit weights | **37,296** |
| explicit prior-known H-orbits (see §5 correction) | 104 (14,580 raw) |
| not in that prior-known tracked evidence set | 182 orbits (22,716 raw) |
| stated baseline "existing91" (87+3+1) | all 91 included; 12,708 raw, missing 0 |

This is **not** a seed-sampling estimate and not an incomplete partial list: for each
of the six known PSp orbits it enumerates every anchored completion constructively
from one explicit seed cover. It therefore also exhausts the known-six side of the
anchored-C4 problem. It is **not** a proof that no anchored completion exists outside
the six known PSp orbits; that still requires blocking these orbits in the exact
residual SAT model and obtaining UNSAT.

## 2. Method (why one seed per PSp orbit suffices)

Let `A = {0,7,16,329}` be the tracked anchor 4-set. For a fixed valid 2-cover seed `C`
in a PSp orbit O, the anchored completions in O are `{gC : A ⊆ gC, g ∈ PSp(4,7)}`.
For any such g, `T := g^{-1}(A)` is a 4-subset of C lying in the PSp orbit of A, whose
BFS size is 960,400. Conversely, for every 4-subset `T ⊆ C` in that orbit choose
`w_T` with `w_T(A)=T`. If `g^{-1}(A)=T`, then `g∘w_T` stabilizes A, i.e.
`g = h∘w_T^{-1}` for `h ∈ H = Stab_PSp(A)`. Hence the anchored completions whose
inverse image of A is T are exactly `h(w_T^{-1}(C))`, `h ∈ H`. Taking the union over
all T gives the complete anchored-completion set of O.

Implementation (`census.cpp`, 14.5 s):
1. Read five tracked PSp line-permutation generators and tracked `H_144x400.u16`.
2. BFS sorted 4-tuples from root A under the generators; orbit size exactly 960,400;
   store parent pointers/generator and reconstruct `w_T` with `w_T(A)=T` for each hit.
3. For each of six seeds, enumerate all `C(100,4)` 4-subsets and look them up in the
   BFS orbit map. Hits per seed: O1 412, O2 412, O3 292, O4 342, O5 292, O6 342
   (total 2,092 `T` hits).
4. Compute `D = w_T^{-1}(C)`, verify D has 100 lines and contains A, apply all 144 h∈H,
   deduplicate (stabilizers), take the numeric-min mask as canonical H-orbit rep,
   and insert every distinct `h(D)` into the global raw-mask set.

Seeds (`seeds.tsv`) are the first literal occurrence of each round36 label in tracked
`targets10080_labeled.txt` (0-based row indices): O1=0, O2=1, O3=7, O4=9, O5=34, O6=12.
Each seed was independently checked to be a valid 100-line 2-cover.

## 3. Orbit/raw distribution by PSp orbit and H-orbit size

| PSp label | H-orbits | weight-144 | weight-72 | weight-36 | raw weight |
|---|---:|---:|---:|---:|---:|
| O1 | 29 | 23 | 5 | 1 | 3,708 |
| O2 | 29 | 23 | 5 | 1 | 3,708 |
| O3 | 23 | 14 | 8 | 1 | 2,628 |
| O4 | 91 | 82 | 5 | 4 | 12,312 |
| O5 | 23 | 14 | 8 | 1 | 2,628 |
| O6 | 91 | 82 | 5 | 4 | 12,312 |
| **all** | **286** | **238** | **36** | **12** | **37,296** |

`weight` is the distinct H-orbit size and `stab = 144/weight`: stabilizer-order
distribution is order 1: 238 orbits, order 2: 36 orbits, order 4: 12 orbits.
The H action is nonfree: 3,024 raw completions lie in non-free orbits
(36·72 + 12·36), and 34,272 lie in free orbits (238·144). The naive free-orbit count
37296/144 = 259 is therefore not the orbit count; the exact count is **286**.

## 4. Independent verification (`audit.py` -> `audit.json`, AUDIT PASS)

- **Raw masks:** all 37,296 unique hex masks parsed independently; each is a valid
  2-cover (100 distinct lines, every one of 400 point loads exactly 2) and contains
  all four anchor lines. Label counts from seed provenance:
  O1 3,708; O2 3,708; O3 2,628; O4 12,312; O5 2,628; O6 12,312.
- **H-orbit recomputation:** Python recomputed every `h(D)` from the 286 canonical
  reps independently using tracked H. All 286 canonical reps are numeric minima of
  their H-orbits; recomputed weight/stabilizer match; all orbit members are in the
  raw set with same label; orbits are pairwise disjoint; their union equals all
  37,296 raw masks. Therefore sum of weights = distinct raw count = 37,296.
- **Positive orbit-label crosscheck:** tracked `classify_walk.c` (unmodified) against
  tracked `transvections.bin` and `targets10080_labeled.txt` gave positive hits for
  **286/286** reps with **0 label mismatches** vs construction provenance; hit steps
  36..88,998 (so all labels are also independently certified, not assumed).
- **Reproduced prior baseline:** 118 `base_out.tsv` models all valid, all inside the
  census, canonicalize to the known **87 H-orbits** with weight histogram
  144:82, 72:4, 36:1 and raw union 12,132. Their labels from generation are
  O1 15, O2 13, O3 10, O4 41, O5 5, O6 34, exactly matching round38's independently
  reported positive-classification counts.
- **Round40 new reps:** three round40 SAT-enum new reps canonicalize to three census
  orbits labelled O6 (the partial TSV has 2 flushed rows; the third hex is taken from
  tracked `summary_final.json` and matches the first two rows); the round40 canon new
  rep is one census orbit labelled O1. Their full H-orbits have 144 raw each and are
  included in the raw set. Together with baseline87 these are exactly the stated 91
  H-orbits / 12,708 raw, all present with zero missing.

## 5. Important correction: tracked CP-SAT models already contain 13 further H-orbits

The stated "existing91" is **not** the union of all already-explicit tracked anchored
completions. Tracked `research/experiments/w37-c4-cpsat-round40-20261227/union_models.tsv`
contains 24 distinct valid anchored models (round40 report did not orbit-classify
them). Canonicalizing them under H:

- 24 raw models lie in **23 distinct H-orbits** (all weight 144, stabilizer order 1;
  one O4 orbit contains two of the models).
- Overlap with baseline87: 8 orbits. Overlap with the stated 91: 10 orbits.
  (Specifically one CP-SAT orbit is one of the three round40 SAT O6 orbits, and one
  is the round40 canon O1 orbit.)
- **13 CP-SAT orbits lie outside the stated 91**, contributing 13·144 = **1,872** raw
  completions. By generated-orbit label: O4 3, O5 1, O6 9.
- All 24 models are valid, anchored and present in the census raw set; their model
  label counts from generation are O1 3, O4 8, O5 1, O6 12.

Therefore, among tracked artifacts audited here, the honest prior-known union is
**104 H-orbits = 14,580 raw completions**:
- baseline 87 orbits: raw 12,132
- round40 SAT-enum new: 3 orbits, raw 432
- round40 canon new: 1 orbit, raw 144
- round40 CP-SAT additional: 13 orbits, raw 1,872
with weight histogram 144:99, 72:4, 36:1, and labels
O1 11, O2 11, O3 8, O4 31, O5 3, O6 40 (also recorded in `audit.json`).
Relative to this prior-known union, the census still supplies
**182 more H-orbits / 22,716 raw** completions (relative to stated91: 195 orbits /
24,588 raw). Any further untracked scratch models not in tracked artifacts were not
audited; the census contains every H-orbit in the known six PSp orbits regardless.

## 6. Limits, non-claims, and next step

- **Conditional completeness only.** Exactness of 37,296 relies on tracked facts:
  the five generators generate full PSp(4,7) of order 138,297,600 (K3554/round36);
  H is the full stabilizer of A of order 144 (round39: index 960,400); the six seeds
  are valid covers in the six round36 PSp orbits with tracked labels. Under these,
  the constructive exhaustion of all T⊆C in the anchor PSp orbit is complete.
- **No outside-six-orbit claim.** No witness outside the six orbits was searched for
  or found; every generated mask is by construction a PSp image of a known seed.
  This result does not prove the total number of anchored-C4 completions equals
  37,296, nor by itself settle fixed-Y0 extension.
- **Decisive next computation:** block all 286 H-orbits (equivalently all 37,296 raw
  masks, or use H-orbit blocks/canonical symmetry breaking) in the exact 372-variable
  residual CNF. UNSAT would prove the exact anchored total is 37,296 and that every
  anchored completion lies in the six known orbits; any model outside these 286
  orbits would be a genuinely new seventh-orbit anchored completion.
  `all286_orbit_reps.tsv` (label, weight, stab, rep_hex, prior source) and
  `generated_raw_masks.tsv` are ready for this.

## 7. File inventory (all under scratch/known-anchor-gen-round41)

- `census.cpp`, `census.exe`, `census.log`, `generated_summary.txt`
- `generated_orbits.tsv`: 286 canonical H-orbit reps (idx,label,weight,stab,T_hits,hex)
- `generated_raw_masks.tsv`: all 37,296 raw masks with generated PSp label
- `all286_orbit_reps.tsv`: reps tagged baseline87 / stated91_extra / cpsat_round40_extra / new_beyond_stated91
- `prior104_vs_remaining182.tsv`: reps partitioned by prior tracked evidence union
- `audit.py`, `audit.json`, `audit.log`: independent validation and machine-readable summary
- `classify_walk.exe`, `classify_generated_reps.tsv`, `classify_walk.log`: tracked classifier crosscheck
- `prep_inputs.py`, `seeds.tsv`, `seeds.bin`, `lines_400x8.u16`, `inputs/` (tracked input copies)
- SHA-256 inventory is recorded in `audit.json["sha256"]` and `audit.json["input_hashes_from_tracked"]`.
