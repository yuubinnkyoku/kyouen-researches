"""Spectral data of G = Ap^T Ap = 8I + B (B = line intersection graph).

For the 300 free lines, G has rank 225 and kernel dim 75.  Recorded spectrum:
0 (x75), 14 (x125), 48 (x1), 8 (x1), plus multiplicity-1/2 eigenvalues.
A feasible 0/1 x satisfies Ap x = 2*1, i.e. x = (1/3)*1 + v, v in ker(G).
No spectral obstruction to 0/1 x is obtained: x is orthogonal to the 125-dim
eigenvalue-14 eigenspace, but this is implied by Ap x = 2*1 over Q.
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"]); q = fix["q"]
geo = wplane.build(q); nl = len(geo["iso_lines"])
free = [i for i in range(nl) if i not in fixed]
n = geo["n"]; F = len(free)
Ap = np.zeros((n, F))
for k, L in enumerate(free):
    for p in geo["iso_lines"][L]:
        Ap[p, k] = 1.0
G = Ap.T @ Ap
w = np.linalg.eigvalsh(G)
vals, counts = np.unique(np.round(w, 6), return_counts=True)
spec = {str(float(v)): int(c) for v, c in zip(vals, counts)}
rec = {
    "matrix": "G = Ap^T Ap = 8I + B (B line intersection graph)",
    "shape": [F, F],
    "rank": int(np.linalg.matrix_rank(G)),
    "kernel_dim": int((np.abs(w) < 1e-6).sum()),
    "distinct_eigenvalue_multiplicities": spec,
    "key_eigenspaces": {"0": int((np.abs(w) < 1e-6).sum()),
                        "14": int((np.abs(w - 14) < 1e-6).sum()),
                        "48": int((np.abs(w - 48) < 1e-6).sum())},
    "feasibility": "x in {0,1}^300 feasible iff Ap x = 2*1 iff x = (1/3)1 + v, v in ker(G)",
    "spectral_obstruction": "none extracted: x orthogonal to the 125-dim eigenvalue-14 eigenspace is implied by Ap x = 2*1 over Q",
}
json.dump(rec, open(os.path.join(HERE, "output", "spectral_analysis.json"), "w"), indent=1)
print("rank", rec["rank"], "kernel", rec["kernel_dim"],
      "key", rec["key_eigenspaces"], flush=True)
