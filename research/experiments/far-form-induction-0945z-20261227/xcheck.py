#!/usr/bin/env python3
# Independent cross-check for far-form-induction-0945z (third implementation).
# From-scratch Python raw recursion of the residual game H(R;X;z), kappa=1:
#   H(0;X;z)=0; H(R;{};z)=0 (empty-fiber, engine convention);
#   moves (each spends 1 from R):
#     A: token x>=2 -> x-1        child H(R-1; X[x->x-1]; z)
#     B: token 1  -> remove       child H(R-1; X\{1}; z+1)
#     C: z>=1     -> z-1, XOR 1   child value 1 ^ H(R-1; X; z-1)
#   H = mex(child values).
# Checks (subset of the JS F/R/R15 batteries, independently recomputed):
#   X1: far-form claims (i)-(vi) for all has-1 families with sum s<=9 (complete),
#       plus the unconditional (vii)/(viii).
#   X2: reduction-step child values for s<=9 (subset of the R battery).
#   X3: all-ones auxiliary laws for t<=12.
# Fail-closed; deterministic; writes output/xcheck.txt.
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)

def mex(s):
    g = 0
    while g in s:
        g += 1
    return g

@lru_cache(maxsize=None)
def H(R, X, z):
    # X: tuple sorted descending
    if R == 0 or len(X) == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = list(X[:i]) + [x - 1] + list(X[i + 1:])
            Y.sort(reverse=True)
            opts.add(H(R - 1, tuple(Y), z))
        else:
            Y = list(X[:i]) + list(X[i + 1:])
            Y.sort(reverse=True)
            opts.add(H(R - 1, tuple(Y), z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    return mex(opts)

def fams_has1(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            if len(cur) >= 2 and 1 in cur:
                out.append(tuple(sorted(cur, reverse=True)))
            return
        for p in range(min(rem, mx), 0, -1):
            cur.append(p)
            rec(rem - p, p, cur)
            cur.pop()
    rec(s, s, [])
    return out

def is_all_ones(X):
    return all(x == 1 for x in X)

def main():
    lines = []
    log = lambda *a: lines.append(' '.join(str(x) for x in a))
    total = 0
    bad = 0
    def chk(cond, tag):
        nonlocal total, bad
        total += 1
        if not cond:
            bad += 1
            log('BAD', tag)

    # ---- X1: far-form claims, complete for s<=9 ----
    for s in range(4, 10):
        for X in fams_has1(s):
            ao = is_all_ones(X)
            if s % 2 == 0:
                # (i) sigma(u)=0 for u>=s (non-all-ones only)
                if not ao:
                    for u in range(s, s + 6):
                        chk(H(u, X, s - 2) == 0, ('i', s, X, u))
                # (ii) tau(R)!=1 for R>=s-1 (non-all-ones only)
                if not ao:
                    for R in range(s - 1, s + 6):
                        chk(H(R, X, s - 3) != 1, ('ii', s, X, R))
                # (iii) rho(u)=0 for u>=s+1 (non-all-ones only)
                if not ao:
                    for u in range(s + 1, s + 6):
                        chk(H(u, X, s - 1) == 0, ('iii', s, X, u))
            else:
                # (iv) sigma(u)=1 for u>=s+1 (non-all-ones only)
                if not ao:
                    for u in range(s + 1, s + 6):
                        chk(H(u, X, s - 2) == 1, ('iv', s, X, u))
                # (v) tau(u)!=0 for u>=s (non-all-ones only)
                if not ao:
                    for u in range(s, s + 6):
                        chk(H(u, X, s - 3) != 0, ('v', s, X, u))
                # (vi) rho(u)=1 for u>=s+2 (non-all-ones only)
                if not ao:
                    for u in range(s + 2, s + 6):
                        chk(H(u, X, s - 1) == 1, ('vi', s, X, u))
                # (vii) unconditional rho(s+1)=1 (all has-1, incl all-ones)
                chk(H(s + 1, X, s - 1) == 1, ('vii', s, X))
                # (viii) unconditional sigma(s)!=0 (all has-1, incl all-ones)
                chk(H(s, X, s - 2) != 0, ('viii', s, X))

    # ---- X2: reduction-step child values, s<=9 (mirror of the JS R battery) ----
    def achilds(X):
        out, seen = [], set()
        for i, a in enumerate(X):
            if a < 2 or a in seen:
                continue
            seen.add(a)
            Y = list(X[:i]) + [a - 1] + list(X[i + 1:])
            Y.sort(reverse=True)
            out.append(tuple(Y))
        return out
    def bchild(X):
        i = X.index(1)
        Y = list(X[:i]) + list(X[i + 1:])
        Y.sort(reverse=True)
        return tuple(Y)
    for s in range(4, 10):
        t = s - 1
        for X in fams_has1(s):
            n = len(X)
            cap = min(2 * s + n - 2, s + 14)
            AO = is_all_ones(X)
            is2_1k = (not AO) and sum(1 for x in X if x > 1) == 1 and (2 in X)
            # R12/R13: vii/viii lemma children (s odd, ALL has-1)
            if s % 2 == 1:
                chk(H(s - 1, bchild(X), s - 1) == 0, ('R13-sigB0', s, X))
                for Y in achilds(X):
                    chk(H(s, Y, s - 1) == 2, ('R12-A2', s, X, Y))
                chk(H(s, bchild(X), s) == 0, ('R12-B0', s, X))
                chk((1 ^ H(s, X, s - 2)) != 1, ('R12-C!=1', s, X))
                chk(H(s + 1, X, s - 1) == 1, ('R12-rho(s+1)=1', s, X))
            if AO:
                continue
            if s % 2 == 0:
                # PE(s) [= claim (i), sigma row z=s-2]: A!=0, B!=0
                for u in range(s, cap + 1):
                    for Y in achilds(X):
                        chk(H(u - 1, Y, s - 2) != 0, ('R1-PE-A!=0', s, X, Y, u))
                    chk(H(u - 1, bchild(X), s - 1) != 0, ('R2-PE-B!=0', s, X, u))
                # BE(s) [= claim (ii), tau row z=s-3] boundary children
                for Y in achilds(X):
                    chk(H(s - 2, Y, s - 3) == 1, ('R4-BE(s-1)A=1', s, X, Y))
                chk(H(s - 1, bchild(X), s - 2) == 1, ('R5-BE(s)B=1', s, X))
                for R in range(s + 1, cap + 1):
                    for Y in achilds(X):
                        if is_all_ones(Y):
                            if R == s + 1:
                                chk(H(R - 1, Y, s - 3) == 0, ('R7-A0', s, X, Y))
                            else:
                                chk(H(R - 1, Y, s - 3) == 1, ('R8-A1', s, X, Y))
                        else:
                            chk(H(R - 1, Y, s - 3) == 1, ('R6-A1', s, X, Y))
                    if is2_1k and R == s + 1:
                        chk(H(s, bchild(X), s - 2) == 1, ('R7-B1', s, X))
                # R14: uniform formula rho(u)=mex{1,1^sigma(u-1)}, u>=s+1
                for u in range(s + 1, cap + 1):
                    opts = {1, 1 ^ H(u - 1, X, s - 2)}
                    g = 0
                    while g in opts:
                        g += 1
                    chk(H(u, X, s - 1) == g, ('R14-uniform', s, X, u))
                    for Y in achilds(X):
                        chk(H(u - 1, Y, s - 1) == 1, ('R14-A=1', s, X, Y, u))
                    chk(H(u - 1, bchild(X), s) == 1, ('R14-B=1', s, X, u))
            else:
                # PO(s) [= claim (iv), sigma row z=s-2]: A==0 (non-AO), B in {0,2}
                for u in range(s + 1, cap + 1):
                    zero_in = False
                    for Y in achilds(X):
                        a = H(u - 1, Y, s - 2)
                        if a == 0:
                            zero_in = True
                        if not is_all_ones(Y):
                            chk(a == 0, ('R9-A=0', s, X, Y, u))
                    bb = H(u - 1, bchild(X), s - 1)
                    chk(bb in (0, 2), ('R10-B in {0,2}', s, X, u))
                    if is2_1k and u == s + 2:
                        chk(bb == 0, ('R9-B=0', s, X))
                    if is2_1k:
                        chk(zero_in or bb == 0, ('R9-0inS', s, X, u))
                    else:
                        chk(zero_in, ('R9-0inS', s, X, u))
                # BO(s) [= claim (v), tau row z=s-3]: A==0 (non-AO), B sub-case
                for u in range(s, cap + 1):
                    zero_in = False
                    for Y in achilds(X):
                        a = H(u - 1, Y, s - 3)
                        if a == 0:
                            zero_in = True
                        if not is_all_ones(Y):
                            chk(a == 0, ('R11-A=0', s, X, Y, u))
                    if is2_1k and u == s + 3:
                        chk(H(u - 1, bchild(X), s - 2) == 0, ('R11-B=0', s, X))
                    if is2_1k:
                        chk(zero_in or H(u - 1, bchild(X), s - 2) == 0, ('R11-0inS', s, X, u))
                    else:
                        chk(zero_in, ('R11-0inS', s, X, u))

    # ---- X2b: claim (vi) children (s odd 5..9, non-AO) + all-ones z=sum + s=3 base ----
    for s in range(5, 10, 2):
        for X in fams_has1(s):
            if is_all_ones(X):
                continue
            cap = min(2 * s + len(X) - 2, s + 14)
            for u in range(s + 2, cap + 1):
                for Y in achilds(X):
                    chk(H(u - 1, Y, s - 1) == 0, ('X2b-vi-A', s, X, Y, u))
                chk(H(u - 1, bchild(X), s) == 0, ('X2b-vi-B', s, X, u))
                chk((1 ^ H(u - 1, X, s - 2)) == 0, ('X2b-vi-C', s, X, u))
    # all-ones z=sum row law: H(w;1^t;t) = 0 (t even) / 1 (t odd) for w>=t+2, t<=12
    for t in range(2, 13):
        X = tuple([1] * t)
        for w in range(t + 2, min(2 * t + 4, t + 12)):
            chk(H(w, X, t) == (0 if t % 2 == 0 else 1), ('X2b-zsum', t, w))
    # s=3 base layer (non-AO X=(2,1) claims; vii/viii all has-1)
    for X in fams_has1(3):
        if not is_all_ones(X):
            for u in range(4, 9):
                chk(H(u, X, 1) == 1, ('B3-iv', X, u))
            for u in range(3, 9):
                chk(H(u, X, 0) != 0, ('B3-v', X, u))
            for u in range(5, 9):
                chk(H(u, X, 2) == 1, ('B3-vi', X, u))
            for u in range(4, 9):
                chk(H(u - 1, (1, 1), 1) == 0, ('B3-PO-A', u))
                chk(H(u - 1, (2,), 2) != 1, ('B3-PO-B', u))
                chk((1 ^ H(u - 1, X, 0)) != 1, ('B3-PO-C', u))
            for u in range(3, 9):
                chk(H(u - 1, (1, 1), 0) == 0, ('B3-BO-A', u))
        chk(H(4, X, 2) == 1, ('B3-vii', X))
        chk(H(3, X, 1) != 0, ('B3-viii', X))
        for Y in achilds(X):
            chk(H(3, Y, 2) == 2, ('B3-vii-A', X, Y))
        chk(H(3, bchild(X), 3) == 0, ('B3-vii-B', X))
        chk(H(2, bchild(X), 2) == 0, ('B3-viii-B', X))
    # PE(4) A-child boundary: all has-1 sum-3 Y at z=2: 1 at v=3,4; v>=5: 1 except AO Y at v=5 -> 2
    for Y in fams_has1(3):
        chk(H(3, Y, 2) == 1, ('B3-PE-A-u4', Y))
        chk(H(4, Y, 2) == 1, ('B3-PE-A-u5', Y))
        for v in range(5, 9):
            chk(H(v, Y, 2) == (2 if (is_all_ones(Y) and v == 5) else 1), ('B3-PE-A-far', Y, v))
    # BE(4) AO sub-case: A=(1,1,1) sigma z=1: 0 at v=4, 1 for v>=5; B=rho_Z(4)=1
    chk(H(4, (1, 1, 1), 1) == 0, ('B3-BE4-AO-dev',))
    for v in range(5, 9):
        chk(H(v, (1, 1, 1), 1) == 1, ('B3-BE4-AO-body', v))
    chk(H(4, (2, 1), 2) == 1, ('B3-BE4-AO-B',))

    # ---- X3: all-ones auxiliary laws, t<=12 ----
    for t in range(2, 13):
        X = tuple([1] * t)
        if t % 2 == 1:
            chk(H(t + 2, X, t - 1) == 2, ('X3-PE-dev', t))
            for v in range(t, min(2 * t + 4, t + 10)):
                if v != t + 2:
                    chk(H(v, X, t - 1) == 1, ('X3-PE-body', t, v))
            chk(H(t + 1, X, t - 2) == 0, ('X3-BE-dev', t))
            for v in range(t + 2, min(2 * t + 4, t + 10)):
                chk(H(v, X, t - 2) == 1, ('X3-BE-body', t, v))
        elif t >= 4:
            for v in range(t + 1, min(2 * t + 4, t + 10)):
                chk(H(v, X, t - 1) == 0, ('X3-PO-body', t, v))
            for v in range(t, min(2 * t + 4, t + 10)):
                chk(H(v, X, t - 2) == (2 if v == t + 3 else 0), ('X3-BO', t, v))

    log('XCHECK total %d bad %d' % (total, bad))
    verdict = 'PASS' if bad == 0 else 'FAIL'
    log('XCHECK ' + verdict)
    print('\n'.join(lines))
    with open('output/xcheck.txt', 'w') as f:
        f.write('\n'.join(lines) + '\n')
    sys.exit(0 if bad == 0 else 1)

if __name__ == '__main__':
    main()
