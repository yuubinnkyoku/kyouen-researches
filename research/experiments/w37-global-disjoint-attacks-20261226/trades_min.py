"""Find minimum size a of a trade d=+A-R (A,R disjoint line sets, |A|=|R|=a, A d=0).
i.e. every point lies on equally many lines of A and R."""
import sys, time, json
import geom
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

d = geom.data()
lines = d['lines']; lset = d['lset']
Amat = d['A']
plines = d['plines']


def rv(l): return l + 1
def av(l): return 400 + l + 1


def unary_ge(lits, top):
    """Exact sequential counter: s[i][k] <=> at least k of first i lits true.
    Returns (clauses, out_vars[1..n]), new top."""
    n = len(lits)
    s = [[None] * (n + 1) for _ in range(n + 1)]  # s[i][k], i 1..n, k 1..i
    clauses = []
    for i in range(1, n + 1):
        for k in range(1, i + 1):
            top += 1
            s[i][k] = top
    for i in range(1, n + 1):
        x = lits[i - 1]
        for k in range(1, i + 1):
            v = s[i][k]
            # forward: carry
            if i >= 2 and k <= i - 1:
                clauses.append([-s[i - 1][k], v])
            # forward: new element
            if k == 1:
                clauses.append([-x, v])
            else:
                clauses.append([-s[i - 1][k - 1], -x, v])
            # backward C: s -> prev_carry OR x
            if k <= i - 1:
                clauses.append([-v, s[i - 1][k], x])
            else:
                clauses.append([-v, x])
            # backward D: s -> prev_carry OR prev_kminus1
            if k == 1:
                pass
            elif k == i:
                clauses.append([-v, s[i - 1][k - 1]])
            else:
                clauses.append([-v, s[i - 1][k], s[i - 1][k - 1]])
    return clauses, s[n][1:], top


def build(a):
    cnf = CNF()
    vp = IDPool(start_from=801)
    for l in range(400):
        cnf.append([-rv(l), -av(l)])
    cr = CardEnc.equals(lits=[rv(l) for l in range(400)], bound=a, vpool=vp, encoding=EncType.totalizer)
    ca = CardEnc.equals(lits=[av(l) for l in range(400)], bound=a, vpool=vp, encoding=EncType.totalizer)
    cnf.extend(clauses=cr.clauses)
    cnf.extend(clauses=ca.clauses)
    top = vp.top
    for p in range(400):
        clr, orr, top = unary_ge([rv(l) for l in plines[p]], top)
        cla, ora, top = unary_ge([av(l) for l in plines[p]], top)
        cnf.extend(clauses=clr)
        cnf.extend(clauses=cla)
        for k in range(8):
            cnf.append([-orr[k], ora[k]])
            cnf.append([-ora[k], orr[k]])
    vp.top = max(vp.top, top)
    return cnf, vp


if __name__ == '__main__':
    res = {}
    amax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    for a in range(3, amax + 1):
        t0 = time.time()
        cnf, vp = build(a)
        tb = time.time() - t0
        with Solver(name='cadical195', bootstrap_with=cnf.clauses) as s:
            t = time.time()
            ok = s.solve()
            ts = time.time() - t
            rec = dict(a=a, sat=bool(ok), build_s=round(tb, 2), solve_s=round(ts, 2), nv=vp.top, nc=len(cnf.clauses))
            if ok:
                m = s.get_model()
                ms = set(v for v in m if v > 0)
                R = [l for l in range(400) if rv(l) in ms]
                A = [l for l in range(400) if av(l) in ms]
                ld = [0] * 400
                for l in R:
                    for p in lines[l]: ld[p] -= 1
                for l in A:
                    for p in lines[l]: ld[p] += 1
                rec['R'] = R; rec['A'] = A
                rec['valid'] = all(x == 0 for x in ld) and len(R) == a and len(A) == a and not (set(R) & set(A))
            res[a] = rec
            print(json.dumps(rec), flush=True)
            if ok:
                break
    json.dump(res, open('trades_min_results.json', 'w'), indent=1)
