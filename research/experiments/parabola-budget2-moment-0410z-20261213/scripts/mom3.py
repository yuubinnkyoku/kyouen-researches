"""Third-moment mod-6 integrality filter (0410z).
Necessary condition for a saturated k-set T on board(n) with budget b:
  c1*S + sum(u_i^3) - 3*(k-2)*S*Q = 0 (mod 6),  c1 = 1 - (k-2)(k-7)/2
where S = sum(T), Q = sum(t^2), u_i = the b excess 3-subset sums.
Validated on real examples: T={-3,-1,1,2}@board(3) (b=1): 78 = 6*13 OK;
T={-6,-2,2,3,4}@board(6) (b=2): 48 = 6*8 OK; mirror {-4,-3,-2,2,6}: -48 OK.
"""
def c1(k): return 1 - (k-2)*(k-7)//2

def mom3_ok(k, S, Q, us):
    # us: list of excess sums (b of them)
    return (c1(k)*S + sum(u*u*u for u in us) - 3*(k-2)*S*Q) % 6 == 0

# --- validation on real examples ---
assert mom3_ok(4, -1, 15, [-2]), "b1 real k=4"
assert mom3_ok(5, 1, 69, [-4, 9]), "b2 real (5,6) set 1"
assert mom3_ok(5, -1, 69, [4, -9]), "b2 real (5,6) mirror"
# also verify the full 6*E3 identity numerically for both real examples
def E3_check(T, us, k):
    from itertools import combinations
    S = sum(T); Q = sum(t*t for t in T)
    s3 = sum(t**3 for t in T)
    lhs = sum(sum(c)**3 for c in combinations(T, 3))  # sum over 3-subsets
    cov = s3 + sum(u**3 for u in us)                  # coverage identity
    E3 = sum(__import__('math').prod(c) for c in combinations(T, 3))
    rhs = (k-2)*(k-7)//2 * s3 + 3*(k-2)*S*Q + 6*E3
    return lhs == cov == rhs
assert E3_check([-3,-1,1,2], [-2], 4)
assert E3_check([-6,-2,2,3,4], [-4,9], 5)
assert E3_check([-4,-3,-2,2,6], [4,-9], 5)
print("mom3: real-example validation PASS (b=1 k=4; b=2 k=5 both mirrors; full identity)")

# --- apply to b1: the 18 survivors ---
from math import comb
def b1_candidates(k):
    """all S in [-Smax,Smax] passing the published b1 kill rule"""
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

print("\nb1 survivors x mom3 filter:")
for k in [8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887, 22576, 25723, 25884, 34095, 2837612, 4616155]:
    cands = b1_candidates(k)
    ok = [c for c in cands if mom3_ok(k, c[0], c[1], [ (k*(k-3)//2)*c[0] ])]
    status = "SURVIVE" if ok else "KILL"
    print(f"  k={k:>8}: {len(cands)} S-cands -> mom3 {status}" + (f" (e.g. S={ok[0][0]})" if ok else ""))
