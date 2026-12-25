"""Aggregate all saved results into results.json and independently re-verify the d4 dual."""
import json
import pathlib
import sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import load_frame_data, affine_setup, save_json
from macaulay import macaulay_matrix_dense, quad_terms_as_pairs

OUT = HERE / "out"
res = {}
for p in sorted(OUT.glob("*.json")):
    res[p.stem] = json.loads(p.read_text())

# independent verification of q=3,m=3,p=5,d=4 dual certificate (no elimination)
d4 = res["membership_q3_m3_p5_d4"]
assert d4["rank"] == 3740 and d4["target_in_span"] is False and d4["dual_verified"] is True
_, lines, _ = load_frame_data()
w33_lines = __import__("common").incidence_from_wplane(3)["iso_lines"]
st = affine_setup(w33_lines, 40, 3, 5)
terms = quad_terms_as_pairs(st)
A, index, meta = macaulay_matrix_dense(st, 4, terms=terms)
y = np.array(d4["dual"], dtype=np.int64)
assert A.shape == (3876, 5440)
resid = A.T.astype(np.int64) @ y % 5
assert np.all(resid == 0), int(np.count_nonzero(resid))
assert int(y[index[()]]) % 5 == 1, int(y[index[()]])
res["d4_dual_independent_check"] = {
    "A_T_y_mod5_all_zero": True,
    "number_of_columns_checked": int(A.shape[1]),
    "y_at_constant_monomial_mod5": int(y[index[()]]),
    "y_length": int(y.size),
    "dual_nullity_dim": int(d4["dual_dim"]),
}
save_json(HERE / "results.json", res)
print("aggregated", len(res), "entries into results.json; d4 dual independently verified against all 5440 columns")
