"""Fourth-moment mod-6 integrality condition (0410z), corrected.
Identity (validated on real examples):
  s4*DD4 + 4*S*(k-5)*s3 + 3*(k-2)*Q^2 + 12*E2*Q = W4 + sum(u_i^4)
  DD4 = (k^2 - 17k + 56)/2,  E2 = (S^2-Q)/2, W4 = 2*sum_{i=1}^n i^4
s4 = Q (mod 6), s3 = S (mod 6), 12*E2*Q = 0 (mod 6)  =>  mod-6 condition:
  DD4*Q + 4*S^2*(k-5) + 3*(k-2)*Q^2 = W4 + sum(u_i^4)   (mod 6)
"""
from math import comb
from itertools import combinations

def DD4(k): return (k*k - 17*k + 56)//2

def W4f(n):
    # 2 * sum_{i=1}^n i^4 = n(n+1)(2n+1)(3n^2+3n-1)/15
    return n*(n+1)*(2*n+1)*(3*n*n+3*n-1)//15

def mom4_ok(k, S, Q, us, n):
    W4 = W4f(n)
    lhs = (DD4(k)*Q + 4*S*S*(k-5) + 3*(k-2)*Q*Q) % 6
    rhs = (W4 + sum(u**4 for u in us)) % 6
    return lhs == rhs

def mom4_identity_check(T, us, k, n):
    S = sum(T); Q = sum(t*t for t in T)
    s3 = sum(t**3 for t in T); s4 = sum(t**4 for t in T)
    E2 = sum(a*b for a, b in combinations(T, 2))
    W4 = W4f(n)
    lhs = sum(sum(c)**4 for c in combinations(T, 3))
    cov = (W4 - s4) + sum(u**4 for u in us)
    idn = s4*DD4(k) + 4*S*(k-5)*s3 + 3*(k-2)*Q*Q + 12*E2*Q == W4 + sum(u**4 for u in us)
    return lhs == cov and idn

assert all(W4f(n) == 2*sum(i**4 for i in range(1, n+1)) for n in range(1, 50)), "W4 closed form"
assert mom4_identity_check([-3,-1,1,2], [-2], 4, 3), "k=4 real"
assert mom4_identity_check([-6,-2,2,3,4], [-4,9], 5, 6), "k=5 real 1"
assert mom4_identity_check([-4,-3,-2,2,6], [4,-9], 5, 6), "k=5 real 2"
print("mom4 identity: PASS on all 3 real examples")
assert mom4_ok(4, -1, 15, [-2], 3), "mom4 real k=4"
assert mom4_ok(5, 1, 69, [-4,9], 6) and mom4_ok(5, -1, 69, [4,-9], 6), "mom4 real k=5"
print("mom4 mod-6 condition: PASS on all real examples")

def b1_candidates(k):
    n = (comb(k,3) + k - 2)//2
    d = k*k - 5*k + 8
    A = (k*(k-3)//2)**2 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    Smax = 2*(3*n-3)//(k*(k-3))
    out = []
    for S in range(-Smax, Smax+1):
        num = N + 2*A*S*S
        if num % d == 0:
            Q = num // d
            if Q % 2 == S % 2:
                out.append((S, Q))
    return out

c1v = lambda k: 1 - (k-2)*(k-7)//2
def mom3_ok(k, S, Q, us):
    return (c1v(k)*S + sum(u**3 for u in us) - 3*(k-2)*S*Q) % 6 == 0

print("\nb1 survivors x mom3+mom4:")
for k in [8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887, 22576, 25723, 25884, 34095, 2837612, 4616155]:
    n = (comb(k,3) + k - 2)//2
    cands = b1_candidates(k)
    alive = []
    for (S, Q) in cands:
        u = (k*(k-3)//2)*S
        if mom3_ok(k, S, Q, [u]) and mom4_ok(k, S, Q, [u], n):
            alive.append((S, Q))
    status = "SURVIVE" if alive else "KILL"
    print(f"  k={k:>8}: {len(cands)} cands -> mom3+mom4 {status}" + (f" {alive[:2]}" if alive else ""))

# also: b2 survivors spot check with mom3+mom4 (k=17, 21, 25, 33 - the small ones)
print("\nb2 small survivors x mom3+mom4 (all witnesses):")
from b2mom3 import scan_board_mom3
from b2scan import n0
for k in [17, 21, 25, 33, 37, 41, 49]:
    v, w3, n2 = scan_board_mom3(k)
    n = n0(k)-1
    alive = [c for c in w3 if mom4_ok(k, c[0], c[2], [( (k*(k-3)//2)*c[0]+c[1])//2, ((k*(k-3)//2)*c[0]-c[1])//2], n)]
    status = "SURVIVE" if alive else "KILL"
    print(f"  k={k}: mom3-witnesses {len(w3)} -> +mom4 {status}")
