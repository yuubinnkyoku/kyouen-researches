#!/usr/bin/env python3
# assemble nc6hyp_closed_form.json from machine outputs (arithmetic + pinned published values)
import json, sys
from math import comb
k9, k8, k7 = 12544, 4032, 16128
term1 = k9*comb(9,5); term2 = k7*comb(7,5); total = term1+term2
assert term1 == 1580544 and term2 == 338688 and total == 1919232
hyp_entries = 3198720
assert hyp_entries == 1279488+1919232
ag6 = 4158336
assert ag6 == 1279488+1919232+959616
out = {
 "q8": {
   "hyperovals": 32704,
   "conics": 32704,
   "all_regular": True,
   "single_pgl3_orbit": True,
   "orbit_size": 32704,
   "stabilizer_order": 504,
   "pgl3_8_order": 16482816,
   "conics_by_affine_k": {"7": k7, "8": k8, "9": k9},
   "nucleus_affine_by_k": {"7": k7, "8": 0, "9": k9},
   "nucleus_infinity_by_k": {"7": 0, "8": k8, "9": 0},
   "closed_form": "NC_6^hyp(8) = N_0*C(9,5) + N_2*C(7,5)  (N_i = conics by |C cap AG|)",
   "identity": {"k9": k9, "C95": 126, "term1": term1, "k7": k7, "C75": 21, "term2": term2, "total": total},
   "s_conic_unique": 1279488,
   "s_nuc_unique": 1919232,
   "s_conic_s_nuc_disjoint": True,
   "hyperoval_affine_6subsets": {"entries": hyp_entries, "unique": hyp_entries, "max_multiplicity": 1,
     "conic_class": 1279488, "nucleus_class": 1919232, "other": 0},
   "ag6_census": {"total": ag6, "conic": 1279488, "hyperoval_nuc": 1919232, "complete": 959616,
     "middle": 0, "complete_but_pg_ext": 0},
   "fully_affine_hyperovals": 12544,
   "published_value_agreement": {"k1421_k1429_hyperoval_nonconic_6caps": 1919232,
     "k1424_complete_6caps_u0": 959616, "k1421_complete_10caps": 12544,
     "k1432_nc6_8": 2878848}
 },
 "q4_contrast": {
   "hyperovals_pg24": 168, "conics": 1008, "representation_multiplicity": 6,
   "conics_by_affine_k": {"3": 480, "4": 240, "5": 288},
   "nucleus_affine_by_k": {"3": 480, "4": 0, "5": 288},
   "fully_affine_hyperovals": 48, "ag6_caps": 48, "ag6_equals_fully_affine_hyperovals": True,
   "note": "q=4: every hyperoval has 6 (conic,nucleus) representations; the naive per-conic sum 288 overcounts the 48 AG 6-caps by multiplicity 6. Uniqueness (and hence the closed form as a set count) first holds at q=8."
 },
 "general_even_q_conditional": {
   "formula": "NC_6^hyp(q) = q^3*(q-1)^2/2*C(q+1,5) + q^3*(q^2-1)/2*C(q-1,5)",
   "conditions": ["all hyperovals regular", "unique conic inside each hyperoval",
                  "unique hyperoval containment of each nucleus-type 6-cap"],
   "status": "conditions machine-verified at q=8 only; q>=16 irregular hyperovals exist, formula not claimed there"
 },
 "ag2_11_note": "AG(2,11) is odd characteristic: hyperovals do not exist; q=8 closed form has no direct 11x11 instance. Bookkeeping only."
}
json.dump(out, open(sys.argv[1], 'w'), indent=1, sort_keys=True)
print("CLAIMS OK")
