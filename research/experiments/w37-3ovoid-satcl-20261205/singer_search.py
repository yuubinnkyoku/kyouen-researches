"""Search for a symplectic matrix over F_7 whose induced collineation of W(3,7)
has large order (ideally 400, a Singer cycle).  On success, compute its orbit
decomposition on the 400 points and on the 400 lines, and test orbit-level
m=4 construction.

    python singer_search.py
"""
import json, os, sys, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane

q = 7
# symplectic form matrix J
J = np.array([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]], dtype=int) % q

def matmul(A, B):
    return (A @ B) % q

def matinv(M):
    M = np.array(M, dtype=int) % q
    # brute force inverse via gaussian elim
    n = 4
    A = np.hstack([M.copy(), np.eye(n, dtype=int)]) % q
    # gauss-jordan over F_q
    for col in range(n):
        # find pivot
        piv = None
        for r in range(col, n):
            if A[r, col] % q != 0:
                piv = r; break
        if piv is None:
            return None
        A[[col, piv]] = A[[piv, col]]
        invpivot = pow(int(A[col, col]), -1, q)
        A[col] = (A[col] * invpivot) % q
        for r in range(n):
            if r != col and A[r, col] % q != 0:
                A[r] = (A[r] - A[r, col]*A[col]) % q
    return A[:, n:].astype(int) % q

def is_symplectic(M):
    M = np.array(M, dtype=int) % q
    MtJM = (M.T @ J @ M) % q
    # check if MtJM == lambda * J for some lambda
    # find lambda from first nonzero entry of J
    # J[0,2]=1
    lam = int(MtJM[0, 2]) % q
    if lam == 0:
        return False, None
    if np.array_equal(MtJM % q, (lam * J) % q):
        return True, lam
    return False, None

def apply_M_to_point(M, p_vec):
    out = (M @ np.array(p_vec, dtype=int)) % q
    return wplane.canon(list(out), q)

geo = wplane.build(q)
pts = geo["pts"]; idx = {p:i for i,p in enumerate(pts)}
npts = len(pts)

random.seed(0)
found = None
trials = 0
while trials < 200000:
    trials += 1
    M = np.random.randint(0, q, (4,4))
    # ensure invertible: det != 0
    det = int(round(np.linalg.det(M))) % q
    # compute det mod q via sympy? use brute: try inverse
    Minv = matinv(M)
    if Minv is None:
        continue
    ok, lam = is_symplectic(M)
    if not ok:
        continue
    # found symplectic matrix
    found = M
    break

if found is None:
    print("No symplectic matrix found in", trials, "trials")
    json.dump({"status":"no_matrix","trials":trials}, open(os.path.join(HERE,"output","singer_search.json"),"w"), indent=1)
    sys.exit(0)

M = found
print("Found symplectic matrix after", trials, "trials")
# compute point permutation
perm = []
for p in pts:
    np_ = apply_M_to_point(M, list(p))
    if np_ not in idx:
        print("point map failed"); sys.exit(1)
    perm.append(idx[np_])

# compute order: smallest k with M^k scalar (perm^k identity)
# iterate perm
cur = list(range(npts))
order = 1
# compose
def compose(p, q_):
    return [p[q_[i]] for i in range(len(p))]
# find order of perm
seen = {}
power = list(range(npts))
for k in range(1, npts+2):
    power = compose(perm, power) if k>1 else perm[:]
    # check identity
    if all(power[i]==i for i in range(npts)):
        order = k; break
else:
    order = None
print("order of point permutation:", order)

# orbit decomposition on points
visited = [False]*npts
orbits = []
for i in range(npts):
    if visited[i]: continue
    orb = []
    j = i
    while not visited[j]:
        visited[j] = True
        orb.append(j)
        j = perm[j]
    orbits.append(orb)
print("num point orbits:", len(orbits))
print("orbit sizes:", sorted(set(len(o) for o in orbits)), "min", min(len(o) for o in orbits), "max", max(len(o) for o in orbits))

# Save
rec = {"status":"found_matrix","trials":trials,"order":order,
       "num_point_orbits":len(orbits),
       "point_orbit_sizes":sorted(len(o) for o in orbits)}
json.dump(rec, open(os.path.join(HERE,"output","singer_search.json"),"w"), indent=1)
# save matrix
np.save(os.path.join(HERE,"output","singer_M.npy"), M)
print("Saved.")
