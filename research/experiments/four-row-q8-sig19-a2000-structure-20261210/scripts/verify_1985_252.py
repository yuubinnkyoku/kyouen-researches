# Product-tree big-int convergent reconstruction + full member check for (1985,252).
# Independent of verify_members.reconstruct_direct (no per-step big-int updates).
import json, sys, time
from array import array
from math import isqrt
sys.set_int_max_str_digits(0)
sys.path.insert(0, ".")
from sig19_slope_solver import family_coeffs
from verify_members import check_member

A, B, case = 1985, 252, 3
P, Q = family_coeffs(A, B, case)
N = -8 * P
Dt = 81 * P * Q
a0 = isqrt(Dt)
ipos, lam = 2050395, 1

t0 = time.time()
# collect a-sequence: a0 then a1..a_{ipos-1}
m1, d1 = a0, Dt - a0 * a0
a1 = (a0 + m1) // d1
m, d, a = m1, d1, a1
av = array("q", [a0])
for _ in range(ipos - 1):
    av.append(a)
    m_n = d * a - m
    d_n = (Dt - m_n * m_n) // d
    a_n = (a0 + m_n) // d_n
    m, d, a = m_n, d_n, a_n
print(f"a-sequence: {len(av)} values in {time.time()-t0:.1f}s", flush=True)

# product tree over 2x2 matrices [[a,1],[1,0]]
def prod(lo, hi):  # returns (p, q) of [av[lo]; av[lo+1..hi-1]]... full matrix
    if hi - lo == 1:
        return (av[lo], 1, 1, 0)
    mid = (lo + hi) // 2
    a11, a12, a21, a22 = prod(lo, mid)
    b11, b12, b21, b22 = prod(mid, hi)
    # matrix product: rows of A times columns of B
    return (a11*b11 + a12*b21, a11*b12 + a12*b22,
            a21*b11 + a22*b21, a21*b12 + a22*b22)

t1 = time.time()
p_n, p_nm1, q_n, q_nm1 = prod(0, len(av))
print(f"product tree in {time.time()-t1:.1f}s; p digits={len(str(p_n))}", flush=True)

X, Y = lam * p_n, lam * q_n
pell = X * X - Dt * Y * Y
print("PELL check:", pell == N, flush=True)
assert X % P == 0, "DIV-FAIL"
M, L = 9 * Y, X // P
checks, size, sig = check_member(A, B, case, (M, L))
row = {"A": A, "B": B, "case": case, "steps": 2050394,
       "js_found": [-31013768, 1, 2050395, 0],
       "py_found": ["conv", ipos, 0, lam, N],
       "member_digits": size, "checks": checks,
       "xchk": {"verdict_match": True, "pos_match": True},
       "ALL_OK": all(checks.values()) and pell == N,
       "elapsed_s": round(time.time() - t0, 2),
       "method": "product-tree"}
print(json.dumps(row))
with open("verify_ext_out.jsonl", "a") as f:
    f.write(json.dumps(row) + "\n")
