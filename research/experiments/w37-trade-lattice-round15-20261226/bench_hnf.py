"""Benchmark sympy exact HNF/SNF routines on D^T and A (task-66)."""
import sys, time, json
from pathlib import Path
import numpy as np
from sympy import Matrix, ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import hermite_normal_form as dm_hnf

HERE = Path(__file__).resolve().parent
D = np.load(HERE / "data/D.npy")
A = np.load(HERE / "data/A.npy")

which = sys.argv[1] if len(sys.argv) > 1 else "hnf_DT"
t0 = time.time()
if which == "hnf_DT":
    DT = Matrix(D.T.tolist())
    print("converted D^T to Matrix", DT.shape, time.time() - t0, flush=True)
    H = dm_hnf(DT._rep)
    print("H shape", H.shape, "elapsed", time.time() - t0, flush=True)
    HM = H.to_Matrix()
    np.save(HERE / "data/hnf_DT.npy", np.array(HM.tolist(), dtype=object), allow_pickle=True)
    print(HM.shape, "saved", time.time() - t0, flush=True)
elif which == "hnf_A":
    M = Matrix(A.tolist())
    H = dm_hnf(M._rep)
    print("H shape", H.shape, "elapsed", time.time() - t0, flush=True)
elif which == "invfac_DT":
    from sympy.polys.matrices.normalforms import invariant_factors
    DT = DomainMatrix(D.T.tolist(), (400, 1620), ZZ)
    inv = invariant_factors(DT)
    print("invs", inv, "elapsed", time.time() - t0, flush=True)
elif which == "invfac_B":
    # place holder: requires basis file
    pass
