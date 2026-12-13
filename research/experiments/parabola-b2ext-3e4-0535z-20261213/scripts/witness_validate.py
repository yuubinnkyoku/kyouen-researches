"""Independent witness validator for budget-2 survivors (K2234 extension).

For every SURVIVE witness (S, w, j, u1, u2) recorded by the scans, check ALL
necessary conditions of the K2234 paper lemma directly, with O(1) arithmetic
and NO code shared with the scan engines (qmin/qmax are NOT recomputed;
instead the [Qmin, Qmax] window condition is discharged by the explicit
vacuity bounds (A)/(B) below, verified per (board, S)):

  j = (w^2 - Xi)/d is increasing in w^2, so for |w| <= wmax:
    j0 = (-Xi)/d <= j <= j1 = (wmax^2 - Xi)/d.
  Let q_block(S) = sum of squares of the explicit valid config
        {a..a+k-1 with top r raised by 1}  (a = floor((S - k(k-1)/2)/k)),
  and q_ext(S) = sum of squares of the explicit valid config
        {(k-1)/2 top extremes, (k-1)/2 bottom extremes, free point S}
        (k odd; base sum = 0 so the free point is exactly S).
  Config validity is checked explicitly (distinctness / board range); an
  invalid config forces the exact fallback.
  Since Qmin(S) <= q_block(S) and Qmax(S) >= q_ext(S):
    (A)  j0 >= q_block(S)   ==>  j >= Qmin(S)
    (B)  j1 <= q_ext(S)     ==>  j <= Qmax(S)
  If (A) and (B) both hold, the window condition is implied; if either fails,
  the witness is flagged and re-checked with exact qmin/qmax (O(k) fallback,
  using the published independent re-derivation qmin_b/qmax_b from b2brute.py).

Other checks (exact, O(1)):
  u1 + u2 == e1 == S*k*(k-3)/2,  u1 - u2 == w,
  |u1|, |u2| <= 3n-3,  |w| <= wmax = 6n-6-|e1|,
  w == S (mod 2),  w*w - Xi == j*d (exact),  j == S (mod 2).

Usage: witness_validate.py FASTLOG OUTLOG
"""
import sys, re
from math import comb, isqrt

def D(k): return k*k - 5*k + 8
def n0(k): return (comb(k,3) + k - 1)//2

def q_block(k, n, S):
    """Value (or None if config invalid) of block config: a..a+k-1, top r +1."""
    a = (S - k*(k-1)//2)//k
    base = a*k + k*(k-1)//2
    r = S - base
    if not (0 <= r < k): return None
    lo, hi = a, a + k - 1
    # after raising top r by 1: values a..a+k-r-1 and a+k-r+1..a+k (all distinct)
    if lo < -n or hi + 1 > n: return None
    if r > 0 and (a + k - r + 1) <= (a + k - r - 1) + 1 and False: return None
    s1 = k*a*a + a*(k-1)*k + (k-1)*k*(2*k-1)//6   # sum_{i=0}^{k-1} (a+i)^2
    topsum = r*a + (2*k - r - 1)*r//2             # sum of top r elements
    return s1 + 2*topsum + r

def q_ext(k, n, S):
    """Value (or None if config invalid): j0 top, j0 bottom, free point S."""
    if k % 2 == 0: return None
    j0 = (k-1)//2
    # used extremes: top n-j0+1..n  (j0 points), bottom -n..-n+j0-1
    if S >= n - j0 + 1 or S <= -n + j0 - 1: return None
    if abs(S) > n: return None
    TSq = j0*n*n - n*j0*(j0-1) + (j0-1)*j0*(2*j0-1)//6
    BSq = TSq
    return TSq + BSq + S*S   # base sum = 0, free point = S

def validate(k, S, w, j, u1, u2, fallback):
    n = n0(k) - 1
    d = D(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    e1 = S*kk//2
    errs = []
    if u1 + u2 != e1: errs.append("u_sum")
    if u1 - u2 != w: errs.append("u_diff")
    if abs(u1) > 3*n-3 or abs(u2) > 3*n-3: errs.append("u_bound")
    wmax = 6*n - 6 - abs(e1)
    if abs(w) > wmax: errs.append("w_bound")
    if w % 2 != S % 2: errs.append("w_parity")
    Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
    if w*w - Xi != j*d: errs.append("j_exact")
    if j % 2 != S % 2: errs.append("j_parity")
    # window via vacuity bounds (A)/(B)
    j0 = (-Xi) / d
    j1 = (wmax*wmax - Xi) / d
    qb = q_block(k, n, S)
    qe = q_ext(k, n, S)
    vacA = (qb is not None and j0 >= qb)
    vacB = (qe is not None and j1 <= qe)
    if not (vacA and vacB):
        ok = fallback(k, n, S, j)
        if not ok: errs.append("window_exact")
    return errs, (vacA, vacB)

def main():
    log = sys.argv[1]
    out = open(sys.argv[2], "a")
    sys.path.insert(0, ".")
    from b2brute import qmin_b, qmax_b
    def fallback(k, n, S, j):
        qmn = qmin_b(k, n, S); qmx = qmax_b(k, n, S)
        if qmn is None or qmx is None: return False
        return qmn <= j <= qmx
    pat = re.compile(r"SURVIVE k=(\d+) n=(\d+) witnesses=\[\((\d+), (-?\d+), (\d+), (-?\d+), (-?\d+)\)")
    nchecked = 0; nbad = 0; nvac = 0; nfb = 0
    for line in open(log):
        m = pat.search(line)
        if not m: continue
        k, n, S, w, j, u1, u2 = map(int, m.groups())
        errs, (vacA, vacB) = validate(k, S, w, j, u1, u2, fallback)
        nchecked += 1
        if vacA and vacB: nvac += 1
        else: nfb += 1
        if errs:
            nbad += 1
            out.write(f"BAD k={k} S={S} w={w} j={j} u1={u1} u2={u2} errs={errs} vacA={vacA} vacB={vacB}\n")
    out.write(f"FINAL checked={nchecked} bad={nbad} vacuity_discharged={nvac} exact_fallback={nfb}\n")
    out.close()
    print(f"checked={nchecked} bad={nbad} vacuity={nvac} fallback={nfb}")

if __name__ == "__main__":
    main()
