"""Test whether an automorphism of W(3,7) maps the fixed 2-cover Y0 to a
2-cover disjoint from Y0 (which would solve m=4).

Automorphisms tried: coordinate permutations preserving the symplectic form
up to scalar, and a few diagonal scalings.  For each, map every point and
every line, then check disjointness and the {2:400} profile.

    python automorphism_test.py
"""
import json, os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
Y = fix["solution"]
q = fix["q"]
geo = wplane.build(q)
n = geo["n"]
pts = geo["pts"]
idx = {p:i for i,p in enumerate(pts)}
lines = geo["iso_lines"]
lset = [set(L) for L in lines]
Yset = set(Y)

def canon_pt(v):
    return wplane.canon(v, q)

def apply_matrix(M, v):
    # M: 4x4 matrix over F_q; returns canon of M v
    out = [sum(M[i][j]*v[j] for j in range(4)) % q for i in range(4)]
    return canon_pt(out)

# candidate 4x4 matrices (mod q) preserving symplectic form up to scalar
def mat_from_perm(p):
    M = [[0]*4 for _ in range(4)]
    for i in range(4):
        M[p[i]][i] = 1
    return M

candidates = []
# identity
candidates.append(("id", [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]))
# swap the two hyperbolic pairs: (0,2) <-> (1,3)
candidates.append(("swap_pairs", [[0,1,0,0],[0,0,0,1],[1,0,0,0],[0,0,1,0]]))
# within pair swap
candidates.append(("swap_0_2", [[0,0,1,0],[0,1,0,0],[1,0,0,0],[0,0,0,1]]))
candidates.append(("swap_1_3", [[1,0,0,0],[0,0,0,1],[0,0,1,0],[0,1,0,0]]))
# full reversal
candidates.append(("reverse", [[0,0,0,1],[0,0,1,0],[0,1,0,0],[1,0,0,0]]))

def map_points(M):
    # returns dict old_pt_index -> new_pt_index or None
    m = {}
    for i,p in enumerate(pts):
        np_ = apply_matrix(M, list(p))
        if np_ is None or np_ not in idx:
            return None
        m[i] = idx[np_]
    return m

def map_line(M, L):
    # L is tuple of point indices; map each point
    m = map_points(M)
    if m is None: return None
    newpts = sorted(m[p] for p in L)
    # find line index with same point set
    fs = frozenset(newpts)
    for li, L2 in enumerate(lines):
        if frozenset(L2) == fs:
            return li
    return None

for name, M in candidates:
    pm = map_points(M)
    if pm is None:
        print(name, "point map failed"); continue
    # check it preserves lines
    ok = True
    mapped_Y = []
    for li in Y:
        nl = map_line(M, lines[li])
        if nl is None:
            ok = False; break
        mapped_Y.append(nl)
    if not ok:
        print(name, "line map failed"); continue
    mapped_set = set(mapped_Y)
    disjoint = (mapped_set & Yset) == set()
    # profile of Y0 ∪ mapped? just mapped alone should be 2-cover if automorphism
    prof = {}
    for p in range(n):
        k = sum(1 for li in geo["lines_through"][p] if li in mapped_set)
        prof[k] = prof.get(k,0)+1
    print(f"{name}: disjoint_from_Y0={disjoint}  mapped_profile={prof}  size={len(mapped_set)}")
    if disjoint and prof == {2: n}:
        # solution found
        Z = sorted(mapped_set)
        Yall = sorted(Yset | mapped_set)
        out = {"q":q, "m":4, "method":"automorphism image of Y0",
               "automorphism":name, "disjoint":True,
               "solution_Y0":Y, "solution_Z":Z, "union_size":len(Yall)}
        json.dump(out, open(os.path.join(HERE,"output","automorphism_solution.json"),"w"), indent=1)
        print("SOLUTION SAVED")
