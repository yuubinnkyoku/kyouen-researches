"""Test diagonal automorphisms diag(a,b,a^{-1},b^{-1}) of W(3,7) for a disjoint
2-cover image of Y0.  These preserve the symplectic form up to scalar 1.

    python diagonal_test.py
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
Y = fix["solution"]; q = fix["q"]
geo = wplane.build(q); n = geo["n"]; pts = geo["pts"]; idx = {p:i for i,p in enumerate(pts)}
lines = geo["iso_lines"]; Yset = set(Y)

def apply_mat(M, v):
    out = [sum(M[i][j]*v[j] for j in range(4)) % q for i in range(4)]
    return wplane.canon(out, q)

def map_line(M, L):
    newpts = []
    for p in L:
        np_ = apply_mat(M, list(pts[p]))
        if np_ is None or np_ not in idx:
            return None
        newpts.append(idx[np_])
    fs = frozenset(newpts)
    for li, L2 in enumerate(lines):
        if frozenset(L2) == fs:
            return li
    return None

units = [x for x in range(1, q) if True]
found_any = False
for a in range(1, q):
    for b in range(1, q):
        ainv = pow(a, -1, q); binv = pow(b, -1, q)
        M = [[a,0,0,0],[0,b,0,0],[0,0,ainv,0],[0,0,0,binv]]
        # map all Y lines
        mapped = []; ok = True
        for li in Y:
            nl = map_line(M, lines[li])
            if nl is None:
                ok = False; break
            mapped.append(nl)
        if not ok:
            continue
        ms = set(mapped)
        disjoint = (ms & Yset) == set()
        prof = {}
        for p in range(n):
            k = sum(1 for li in geo["lines_through"][p] if li in ms)
            prof[k] = prof.get(k,0)+1
        if disjoint or prof != {2:n}:
            print(f"a={a} b={b}: disjoint={disjoint} profile={prof}")
        if disjoint and prof == {2:n}:
            found_any = True
            json.dump({"q":q,"m":4,"method":"diagonal automorphism","a":a,"b":b,
                       "Z":sorted(ms)}, open(os.path.join(HERE,"output","diagonal_solution.json"),"w"), indent=1)
            print("SOLUTION FOUND", a, b)
print("found_any:", found_any)
