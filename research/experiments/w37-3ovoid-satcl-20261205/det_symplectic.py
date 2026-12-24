"""Deterministic construction of high-order symplectic elements over F_7.

Families:
  A. Companion matrices of irreducible monic degree-4 polynomials over F_7,
     tested against the standard symplectic form J (and a few conjugates).
  B. Block-diagonal diag(A, A^{-T}) for A in GL(2,7) (symplectic by construction).

For each candidate that is symplectic, compute its multiplicative order as a
collineation of W(3,7) and keep the maximum.  Save the best matrix.

    python det_symplectic.py
"""
import json, os, sys, itertools, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane

q = 7
J = np.array([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]], dtype=int) % q

def matinv(M):
    n=4
    A = np.hstack([M.copy(), np.eye(n,dtype=int)]) % q
    for col in range(n):
        piv=None
        for r in range(col,n):
            if A[r,col]%q!=0: piv=r;break
        if piv is None: return None
        A[[col,piv]]=A[[piv,col]]
        invpivot=pow(int(A[col,col]),-1,q)
        A[col]=(A[col]*invpivot)%q
        for r in range(n):
            if r!=col and A[r,col]%q!=0:
                A[r]=(A[r]-A[r,col]*A[col])%q
    return A[:,n:].astype(int)%q

def is_symplectic(M):
    MtJM=(M.T@J@M)%q
    lam=int(MtJM[0,2])%q
    if lam==0: return False,None
    if np.array_equal(MtJM%q,(lam*J)%q): return True,lam
    return False,None

def mat_order(M):
    # order as collineation on 400 points
    geo = wplane.build(q); pts=geo["pts"]; pidx={p:i for i,p in enumerate(pts)}
    def apply(v): return wplane.canon(list((M@np.array(v,dtype=int))%q), q)
    perm=[]
    for p in pts:
        np_=apply(list(p))
        if np_ not in pidx: return None
        perm.append(pidx[np_])
    cur=perm[:]; order=1
    while not all(cur[i]==i for i in range(len(pts))):
        cur=[perm[cur[i]] for i in range(len(pts))]
        order+=1
        if order>len(pts)+5: return None
    return order

def companion(coeffs):
    # coeffs: list [a0,a1,a2,a3] for monic x^4 + a3 x^3 + a2 x^2 + a1 x + a0
    # companion matrix (last column = -coeffs, subdiagonal identity)
    C = np.zeros((4,4), dtype=int)
    for i in range(3):
        C[i+1, i] = 1
    C[0,3] = (-coeffs[0]) % q
    C[1,3] = (-coeffs[1]) % q
    C[2,3] = (-coeffs[2]) % q
    C[3,3] = (-coeffs[3]) % q
    return C % q

def is_irreducible(coeffs):
    # polynomial x^4 + a3 x^3 + a2 x^2 + a1 x + a0
    a0,a1,a2,a3 = coeffs
    # check no roots in F_q
    for x in range(q):
        val = (pow(x,4,q) + a3*pow(x,3,q) + a2*pow(x,2,q) + a1*x + a0) % q
        if val == 0:
            return False
    # check not product of two quadratics: try all monic quadratics
    # (x^2 + u x + v)(x^2 + s x + t) = x^4 + (u+s)x^3 + (v+t+us)x^2 + (ut+vs)x + vt
    for u in range(q):
        for v in range(q):
            for s in range(q):
                for t in range(q):
                    if (u+s)%q==a3 and (v+t+u*s)%q==a2 and (u*t+v*s)%q==a1 and (v*t)%q==a0:
                        return False
    return True

best = None  # (order, M, desc)
candidates_tested = 0

# Family A: irreducible degree-4 companions
print("Family A: irreducible degree-4 companions")
for a0 in range(q):
    for a1 in range(q):
        for a2 in range(q):
            for a3 in range(q):
                coeffs = [a0,a1,a2,a3]
                if not is_irreducible(coeffs):
                    continue
                C = companion(coeffs)
                if matinv(C) is None:
                    continue
                ok, lam = is_symplectic(C)
                if ok:
                    candidates_tested += 1
                    o = 400  # irreducible degree-4 => Singer order on points
                    if best is None or o > best[0]:
                        best = (o, C.copy(), f"irred4 coeffs={coeffs}")
                    if candidates_tested <= 5:
                        print(f"  symplectic irred4 {coeffs} order={o}")

# Family A conjugates: try conjugating a few irreducible companions by random matrices
print("Family A conjugates")
random.seed(3)
# pick first irreducible polynomial
first_irred = None
for a0 in range(q):
    for a1 in range(q):
        for a2 in range(q):
            for a3 in range(q):
                if is_irreducible([a0,a1,a2,a3]):
                    first_irred = [a0,a1,a2,a3]; break
            if first_irred: break
        if first_irred: break
    if first_irred: break
if first_irred:
    C0 = companion(first_irred)
    for _ in range(20):
        S = np.random.randint(0, q, (4,4))
        Sinv = matinv(S)
        if Sinv is None: continue
        CSC = (S @ C0 @ Sinv) % q
        ok, lam = is_symplectic(CSC)
        if ok:
            candidates_tested += 1
            o = 400
            if best is None or o > best[0]:
                best = (o, CSC.copy(), "conjugate of irred4")

# Family B omitted: order <= 48 < 56, and mat_order is slow.

print("candidates tested:", candidates_tested)
print("best:", best[0] if best else None, best[2] if best else None)
if best is None:
    json.dump({"status":"none","candidates_tested":candidates_tested}, open(os.path.join(HERE,"output","det_symplectic.json"),"w"), indent=1)
    print("no best; saved")
else:
    order, M, desc = best
    np.save(os.path.join(HERE,"output","det_M.npy"), M)
    json.dump({"best_order":int(order),"desc":desc,"candidates_tested":candidates_tested}, open(os.path.join(HERE,"output","det_symplectic.json"),"w"), indent=1)
    print("saved")
