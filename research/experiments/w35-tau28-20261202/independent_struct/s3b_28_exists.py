import json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from pathlib import Path
HERE = Path('.').resolve()
BOARD = HERE.parent.parent / "w35-close-k1-tau-20261201" / "independent_tau" / "board.txt"
txt = BOARD.read_text(encoding="utf-8").split(); nums = list(map(int, txt[2:]))
V, B = 156, 156
LINES = [tuple(sorted(nums[6*i:6*i+6])) for i in range(B)]
A = np.zeros((B, V))
for li, L in enumerate(LINES):
    for p in L: A[li, p] = 1
cons = [LinearConstraint(A, lb=np.ones(B), ub=np.full(B,3.0)),
        LinearConstraint(np.ones((1,V)), lb=[28.0], ub=[28.0])]
t0=time.time()
r = milp(c=np.zeros(V), constraints=cons, integrality=np.ones(V), bounds=Bounds(0,1),
         options={"time_limit": 300.0, "disp": False})
row = {"status": int(r.status), "message": str(r.message), "seconds": round(time.time()-t0,2)}
if r.x is not None and r.status == 0:
    C = [i for i in range(V) if r.x[i] > 0.5]
    k = [len(set(C)&set(L)) for L in LINES]
    row.update({"witness": C, "size": len(C), "max_k": max(k), "min_k": min(k),
                "E": sum(x*(x-1)//2 for x in k)})
json.dump(row, open('ilp_28_exists.json','w'), indent=1)
print(json.dumps(row)[:600])
