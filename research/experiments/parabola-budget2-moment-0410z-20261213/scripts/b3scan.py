"""Budget-3 moment scan (0410z). General budget-b lemma (this session,
paper derivation mirroring K2226/K2234):
  saturated k-set T on board(n), budget b = C(k,3)-(2n+1-k) >= 0
  => exists integers S = sum(T), u_1..u_b (excess 3-subset sums) with
     (i)   sum(u_i) = k(k-3)/2 * S
     (ii)  |u_i| <= 3n-3
     (iii) Q*D = 2*W3 - 2*(k-2)*S^2 + 2*sum(u_i^2),  D = k^2-5k+8,
           Q = sum(t^2) integer in [Qmin(k,n,S), Qmax(k,n,S)], Q = S (mod 2)
  |S| <= 2b(3n-3)/(k(k-3))  (from (i)+(ii): |sum u_i| <= b(3n-3)).
Budget-3 boards: k != 1 mod 4, n = n_b(k)-1  (budgets 1,3,5,... at
n_b, n_b-1, n_b-2, ...). Scan: for each S >= 0 (sign symmetry), each u_1,
the condition on u_2 is the quadratic congruence
  (2*u_2 - f)^2 = f^2 - 2*(u_1^2 + f^2 + Xc)   (mod 2M),  M = D/2,
  f = e - u_1,  e = k(k-3)/2*S,  Xc = W3 - (k-2)*S^2
solved by a precomputed square-class map mod 2M (no per-call solver).
Usage: b3scan.py KLO KHI [LOGFILE]
"""
import sys
from math import comb
from b2_core import qmin_qmax

def D(k): return k*k - 5*k + 8

def n_b(k): return (comb(k,3) + k - 1)//2   # boundary board (b=0 or 1)

def scan_board(k, verbose=False):
    assert k % 4 != 1 and k >= 6
    n = n_b(k) - 1
    assert comb(k,3) - (2*n+1-k) == 3
    d = D(k); M = d//2; mod = 2*M
    W3 = n*(n+1)*(2*n+1)//3
    U = 3*n - 3                      # |u_i| bound
    Smax = (6*(3*n-3))//(k*(k-3))
    # precompute square classes mod 2M
    sqmap = {}
    for x in range(mod):
        sqmap.setdefault(x*x % mod, []).append(x)
    witnesses = []
    for S in range(0, Smax+1):
        e = S*k*(k-3)//2
        Xc = W3 - (k-2)*S*S
        try:
            Qmin, Qmax = qmin_qmax(k, n, S)
        except RuntimeError:
            continue
        for u1 in range(-U, U+1):
            f = e - u1
            rhs = (-2*u1*u1 - f*f - 2*Xc) % mod
            roots = sqmap.get(rhs)
            if not roots:
                continue
            for r in roots:
                if r % 2 != f % 2:
                    continue
                # x = r + j*mod, x in [-2U-f, 2U-f]
                jlo = -((-2*U - f - r)//mod) if (2*U + f + r) % mod else (-2*U - f - r)//mod
                # simpler: compute j range directly
                xmin, xmax = -2*U - f, 2*U - f
                jlo = (xmin - r + mod - 1)//mod if xmin > r else (xmin - r)//mod
                jhi = (xmax - r)//mod
                for j in range(jlo, jhi+1):
                    x = r + j*mod
                    u2 = (x + f)//2
                    u3 = f - u2
                    if abs(u3) > U:
                        continue
                    su2 = u1*u1 + u2*u2 + u3*u3
                    num = Xc + su2
                    if num % M != 0:
                        continue
                    Q = num // M
                    if Q < Qmin or Q > Qmax:
                        continue
                    if Q % 2 != S % 2:
                        continue
                    witnesses.append((S, u1, u2, u3, Q))
                    if verbose:
                        print(f"  witness S={S} u=({u1},{u2},{u3}) Q={Q}")
                    return ("SURVIVE", n, witnesses)
    return ("KILL", n, None)

if __name__ == "__main__":
    klo, khi = int(sys.argv[1]), int(sys.argv[2])
    log = sys.argv[3] if len(sys.argv) > 3 else None
    out = open(log, "a") if log else sys.stdout
    kills = []; surv = []
    for k in range(klo, khi+1):
        if k % 4 == 1 or k < 6:
            continue
        v, n, w = scan_board(k)
        line = f"k={k} n={n} {v} {w[:2] if w else ''}"
        print(line, flush=True); out.write(line+"\n"); out.flush()
        (surv if v == "SURVIVE" else kills).append(k)
    line = f"FINAL range=({klo},{khi}] kills={len(kills)} killed={kills} survivors={surv}"
    print(line); out.write(line+"\n")
