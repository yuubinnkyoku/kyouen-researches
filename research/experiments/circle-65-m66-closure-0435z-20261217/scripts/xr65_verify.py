#!/usr/bin/env python3
"""xr65_verify.py — independent Python second-vantage verifier for the
n=65 campaign (m=66 on board 65). No code shared with the JS engine; the
math is the published framework's, the number systems and algorithms are
independent (exact int/Fraction arithmetic, sort-based suffix bounds,
Fraction circumcircle cyclicity audit).

Modes:
  census N      X0 (case-set equality vs engine records) + X1 sample
                (first N cases + whales idx 153/421) against the census table.
  closure CAP   X2: independent complement-side DFS for every case whose
                census e <= CAP; exact leaves/closed/cyclic match against the
                engine records. Resumable via xr65-closure-all.log.
"""
import json, math, os, sys, bisect
from fractions import Fraction

# ---------------- independent domain / constants ----------------
def _gcd(a, b):
    while b: a, b = b, a % b
    return a

def flo12(l2):
    return math.isqrt(l2 * 10 ** 24)  # floor(sqrt(l2) * 10^12), exact

DOM = []
for a in range(-14, 15):
    for b in range(-14, 15):
        if a == 0 and b == 0: continue
        if _gcd(abs(a), abs(b)) != 1: continue
        l2 = a * a + b * b
        if l2 <= 109:
            DOM.append((a, b, l2))
DOM.sort(key=lambda v: (v[2], v[0], v[1]))
assert len(DOM) == 216, len(DOM)
assert sum(v[0] for v in DOM) == 0 and sum(v[1] for v in DOM) == 0

# full-plane primitive table for the prefix minima P(m)
PRIM_ALL = []
for a in range(-14, 15):
    for b in range(-14, 15):
        if a == 0 and b == 0: continue
        if _gcd(abs(a), abs(b)) == 1:
            PRIM_ALL.append((a, b, a * a + b * b))
PRIM_ALL.sort(key=lambda v: (v[2], v[0], v[1]))
PLO = [0]
for v in PRIM_ALL:
    PLO.append(PLO[-1] + flo12(v[2]))
assert PLO[65] == 244377301020121, PLO[65]
assert PLO[66] == 250208252914966, PLO[66]
assert PLO[67] == 256039204809811, PLO[67]

def bound_k(k, board):
    return (4 * (board - 1) * 408 - 239 * k) * 10 ** 12 // 408

B65 = {k: bound_k(k, 65) for k in (2, 3, 4)}
assert B65[2] == 254828431372549 and B65[3] == 254242647058823 and B65[4] == 253656862745098

# ---------------- independent t-structures / cases ----------------
def t_structures(window, dom):
    cnt = {}
    for v in dom:
        cnt[v[2]] = cnt.get(v[2], 0) + 1
    l2s = sorted(cnt)
    seen = set()
    items = []
    used = {}
    def rec(idx, remaining, has):
        if has:
            seen.add(tuple(sorted(items)))
        for i in range(idx, len(l2s)):
            l2 = l2s[i]
            for c in range(1, 33):
                f = math.isqrt(c * c * l2 * 10 ** 24)
                if f > remaining: break
                if used.get(l2, 0) + 1 > cnt[l2]: continue
                used[l2] = used.get(l2, 0) + 1
                items.append((c, l2))
                rec(i, remaining - f, True)
                items.pop()
                used[l2] = used.get(l2, 0) - 1
    rec(0, window, False)
    return sorted(seen, key=lambda st: (sum(math.isqrt(c * c * l2 * 10 ** 24) for c, l2 in st),
                                        "|".join(f"{c}:{l2}" for c, l2 in st)))

def cases_for(dom, k, structures):
    out = []
    def vecs_by_l2(l2):
        return [i for i, v in enumerate(dom) if v[2] == l2]
    for st in structures:
        if len(st) == 0:
            out.append((k, []))
            continue
        pools = [vecs_by_l2(l2) for (c, l2) in st]
        used = set()
        cur = []
        def rec(d, prev_vi):
            if d == len(st):
                out.append((k, [[st[j][0], dom[cur[j]][0], dom[cur[j]][1]] for j in range(len(st))]))
                return
            same = d > 0 and st[d] == st[d - 1]
            start = prev_vi + 1 if same else 0
            for vi in range(start, len(pools[d])):
                idx = pools[d][vi]
                key = (dom[idx][0], dom[idx][1])
                if key in used: continue
                used.add(key); cur.append(idx)
                rec(d + 1, vi)
                cur.pop(); used.discard(key)
        rec(0, -1)
    return out

def campaign65():
    cases = []
    for k in (4, 3, 2):
        w = B65[k] - PLO[66]
        sts = t_structures(w, DOM)
        def label(st):
            return "|".join(f"{c}:{l2}" for c, l2 in st)
        def cost_of(st):
            return sum(math.isqrt(c * c * l2 * 10 ** 24) for c, l2 in st)
        ordered = [()] + sorted(sts, key=lambda st: (cost_of(st), label(st)))
        cs = cases_for(DOM, k, ordered)
        cases.extend(cs)
    return cases

CASES = campaign65()
assert len(CASES) == 1009, len(CASES)
assert sum(1 for k, _ in CASES if k == 4) == 153
assert sum(1 for k, _ in CASES if k == 3) == 268
assert sum(1 for k, _ in CASES if k == 2) == 588

# ---------------- X1: independent census count ----------------
def xr2_count_indep(extras, k):
    pinned = {(a, b) for (c, a, b) in extras}
    free = [v for v in DOM if (v[0], v[1]) not in pinned]
    extra_flo = 0
    for (c, a, b) in extras:
        l2 = a * a + b * b
        extra_flo += flo12(l2) + math.isqrt(c * c * l2 * 10 ** 24)
    eff = B65[k] - extra_flo
    need = 66 - len(extras)
    cls = {}
    for v in free:
        cls[v[2]] = cls.get(v[2], 0) + 1
    l2s = sorted(cls)
    fl = [flo12(l2) for l2 in l2s]
    mult = [cls[l2] for l2 in l2s]
    L = len(l2s)
    # suffix-min cost by direct sorting of the per-vector cost multiset
    # (mincost[i][c] = sum of the c smallest costs among classes i..)
    pres = [None] * (L + 1)
    pres[L] = [0]
    ms = []
    for i in range(L - 1, -1, -1):
        for _ in range(mult[i]):
            bisect.insort(ms, fl[i])
        pre = [0]
        t = 0
        for x in ms:
            t += x; pre.append(t)
        pres[i] = pre
    INF = math.inf
    def mincost(i, c):
        pre = pres[i]
        return pre[c] if c < len(pre) else INF
    total = 0
    def rec(i, rem, s):
        nonlocal total
        if rem == 0:
            total += 1
            return
        if i >= L: return
        if s + mincost(i, rem) > eff: return
        mx = min(mult[i], rem)
        for n in range(0, mx + 1):
            ns = s + n * fl[i]
            if ns + mincost(i + 1, rem - n) > eff: continue
            if n == 0:
                rec(i + 1, rem, ns)
            else:
                p = math.comb(mult[i], n)
                before = total
                rec(i + 1, rem - n, ns)
                total = before + (total - before) * p
    rec(0, need, 0)
    return total

# ---------------- X2: independent closure DFS ----------------
def _angle_key(v):
    a, b = v[0], v[1]
    h = 0 if (b > 0 or (b == 0 and a > 0)) else 1
    return (h, math.atan2(b, a) % (2 * math.pi))

def cyclic_int(vx, vy, n):
    """own exact integer cocircularity (moment form, independently derived)."""
    x0, y0 = vx[0], vy[0]
    j1 = -1
    for j in range(1, n):
        if vx[j] != x0 or vy[j] != y0: j1 = j; break
    if j1 == -1: return False
    x1, y1 = vx[j1] - x0, vy[j1] - y0
    q1 = x1 * x1 + y1 * y1
    j2 = -1
    for j in range(j1 + 1, n):
        rx, ry = vx[j] - x0, vy[j] - y0
        if x1 * ry - y1 * rx != 0: j2 = j; break
    if j2 == -1: return False
    x2, y2 = vx[j2] - x0, vy[j2] - y0
    q2 = x2 * x2 + y2 * y2
    M0 = y1 * q2 - q1 * y2
    M1 = x1 * q2 - q1 * x2
    M2 = x1 * y2 - y1 * x2
    for j in range(n):
        if j == 0 or j == j1 or j == j2: continue
        x, y = vx[j] - x0, vy[j] - y0
        if -x * M0 + y * M1 - (x * x + y * y) * M2 != 0:
            return False
    return True

def cyclic_frac(vx, vy, n):
    """exact Fraction circumcircle (third number system)."""
    v0 = (Fraction(vx[0]), Fraction(vy[0]))
    pts = [(Fraction(vx[j]), Fraction(vy[j])) for j in range(n)]
    j1 = -1
    for j in range(1, n):
        if pts[j] != v0: j1 = j; break
    if j1 == -1: return False
    x1, y1 = pts[j1][0] - v0[0], pts[j1][1] - v0[1]
    j2 = -1
    for j in range(j1 + 1, n):
        rx, ry = pts[j][0] - v0[0], pts[j][1] - v0[1]
        if x1 * ry - y1 * rx != 0: j2 = j; break
    if j2 == -1: return False
    x2, y2 = pts[j2][0] - v0[0], pts[j2][1] - v0[1]
    q1, q2 = x1 * x1 + y1 * y1, x2 * x2 + y2 * y2
    d = 2 * (x1 * y2 - y1 * x2)
    cx = (q1 * y2 - q2 * y1) / d
    cy = (x1 * q2 - x2 * q1) / d
    r2 = (v0[0] - cx) ** 2 + (v0[1] - cy) ** 2
    for j in range(n):
        if j == 0 or j == j1 or j == j2: continue
        if (pts[j][0] - cx) ** 2 + (pts[j][1] - cy) ** 2 != r2:
            return False
    return True

ANG = sorted(DOM, key=_angle_key)

def closure_indep(extras, k, prefix=None, frac_audit=0, want_samples=0):
    """Complement-side exclude-set DFS. Same math as the engine, independently
    coded: sort-based suffix bounds, own vertex construction, own cyclicity.
    frac_audit: run the Fraction circumcircle on the first N closed sets and
    require agreement with the integer check. want_samples: keep N closed
    vertex lists (for external audits)."""
    pinned = {}
    extra_flo = 0
    exX = exY = 0
    for (c, a, b) in extras:
        l2 = a * a + b * b
        pinned[(a, b)] = c
        extra_flo += flo12(l2) + math.isqrt(c * c * l2 * 10 ** 24)
        exX += (c + 1) * a
        exY += (c + 1) * b
    eff = B65[k] - extra_flo
    free = [v for v in DOM if (v[0], v[1]) not in pinned]
    nF = len(free)
    need = 66 - len(extras)
    nE = nF - need
    assert nE >= 0
    order = sorted(free, key=lambda v: (-flo12(v[2]), -v[0], -v[1]))
    fl = [flo12(v[2]) for v in order]
    fvx = [v[0] for v in order]
    fvy = [v[1] for v in order]
    TOTflo = sum(fl)
    TX = sum(fvx) + exX
    TY = sum(fvy) + exY
    threshold = TOTflo - eff
    # sort-based suffix tables (exact optima of the relaxed selection problem)
    SM = [[0] * (nE + 1) for _ in range(nF + 1)]
    mnX = [[0] * (nE + 1) for _ in range(nF + 1)]
    mxX = [[0] * (nE + 1) for _ in range(nF + 1)]
    mnY = [[0] * (nE + 1) for _ in range(nF + 1)]
    mxY = [[0] * (nE + 1) for _ in range(nF + 1)]
    msf, msx, msy = [], [], []
    for i in range(nF - 1, -1, -1):
        bisect.insort(msf, fl[i]); bisect.insort(msx, fvx[i]); bisect.insort(msy, fvy[i])
        def psums(arr):
            asc = [0]; t = 0
            for x in arr: t += x; asc.append(t)
            desc = [0]; t = 0
            for x in reversed(arr): t += x; desc.append(t)
            return asc, desc
        aS, dS = psums(msf)
        aX, dX = psums(msx)
        aY, dY = psums(msy)
        for c in range(nE + 1):
            SM[i][c] = dS[c] if c < len(dS) else -math.inf
            mnX[i][c] = aX[c] if c < len(aX) else math.inf
            mxX[i][c] = dX[c] if c < len(dX) else -math.inf
            mnY[i][c] = aY[c] if c < len(aY) else math.inf
            mxY[i][c] = dY[c] if c < len(dY) else -math.inf
    leaves = closed = cyc = nodes = 0
    frac_checked = frac_agree = 0
    samples = []
    excl = [set()]
    def do_closed():
        vx = []; vy = []
        x = y = 0
        for v in ANG:
            key = (v[0], v[1])
            if key in pinned:
                c = pinned[key]
                x += (c + 1) * v[0]; y += (c + 1) * v[1]
            elif key in excl[0]:
                continue
            else:
                x += v[0]; y += v[1]
            vx.append(x); vy.append(y)
        assert x == 0 and y == 0 and len(vx) == 66, (x, y, len(vx))
        return vx, vy
    def dfs(i, cnt, s, sx_, sy_):
        nonlocal leaves, closed, cyc, nodes, frac_checked, frac_agree
        nodes += 1
        if cnt == nE:
            leaves += 1
            if sx_ == TX and sy_ == TY:
                closed += 1
                vx, vy = do_closed()
                ci = cyclic_int(vx, vy, len(vx))
                if ci: cyc += 1
                if frac_audit and frac_checked < frac_audit:
                    cf = cyclic_frac(vx, vy, len(vx))
                    frac_checked += 1
                    if cf == ci: frac_agree += 1
                if want_samples and len(samples) < want_samples:
                    samples.append((vx, vy))
            return
        if i >= nF: return
        rem = nE - cnt
        if s + SM[i][rem] < threshold: return
        if sx_ + mnX[i][rem] > TX or sx_ + mxX[i][rem] < TX: return
        if sy_ + mnY[i][rem] > TY or sy_ + mxY[i][rem] < TY: return
        key = (fvx[i], fvy[i])
        excl[0].add(key)
        dfs(i + 1, cnt + 1, s + fl[i], sx_ + fvx[i], sy_ + fvy[i])
        excl[0].discard(key)
        dfs(i + 1, cnt, s, sx_, sy_)
    pfx = prefix or []
    pi = pc = ps = px_ = py_ = 0
    for d in pfx:
        if d:
            excl[0].add((fvx[pi], fvy[pi]))
            pc += 1; ps += fl[pi]; px_ += fvx[pi]; py_ += fvy[pi]
        pi += 1
    dfs(pi, pc, ps, px_, py_)
    return {"leaves": leaves, "closed": closed, "cyclic": cyc, "nodes": nodes,
            "frac_checked": frac_checked, "frac_agree": frac_agree, "samples": samples}

# ---------------- engine records ----------------
def load_records():
    recs = {}
    for line in open("run66on65.jsonl"):
        if line.strip():
            r = json.loads(line); recs[r["idx"]] = r
    cens = {}
    for line in open("census66on65-compact.jsonl"):
        if line.strip():
            r = json.loads(line); cens[r["i"]] = int(r["e"])
    return recs, cens

# ---------------- CLI ----------------
def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "census"
    recs, cens = load_records()
    if mode == "census":
        N = int(sys.argv[2]) if len(sys.argv) > 2 else 25
        eng = {(r["k"], tuple(map(tuple, r["extras"]))) for r in recs.values()}
        mine = {(k, tuple(map(tuple, e))) for k, e in CASES}
        print("X0 case-set equality:", "PASS" if eng == mine else "FAIL", len(mine))
        assert eng == mine
        idxs = list(range(min(N, 1009))) + [153, 421]
        ok = 0; bad = []
        for i in idxs:
            k, ex = CASES[i]
            t = xr2_count_indep(ex, k)
            if t == cens[i]: ok += 1
            else: bad.append((i, t, cens[i]))
        print(f"X1 census sample: {ok}/{len(idxs)} exact; bad={bad[:5]}")
        assert not bad
    elif mode == "closure":
        CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
        LOG = "xr65-closure-all.log"
        done = set()
        if os.path.exists(LOG):
            for line in open(LOG):
                if line.strip():
                    done.add(int(line.split()[0].split("=")[1]))
        out = open(LOG, "a")
        nOK = nBad = 0
        for i in range(1009):
            if cens[i] > CAP or i in done: continue
            k, ex = CASES[i]
            st = closure_indep(ex, k, frac_audit=3)
            r = recs[i]
            okk = (st["leaves"] == r["leaves"] and st["closed"] == r["closed"]
                   and st["cyclic"] == r["cyclic"] and st["frac_agree"] == st["frac_checked"])
            out.write(f"idx={i} leaves={st['leaves']} closed={st['closed']} cyclic={st['cyclic']} match={'PASS' if okk else 'FAIL'}\n")
            out.flush()
            if okk: nOK += 1
            else:
                nBad += 1
                print("MISMATCH", i, st, r)
        out.close()
        print(f"X2 closure (e<={CAP}): {nOK} PASS / {nBad} FAIL this run; log={LOG}")
    else:
        print(__doc__)

if __name__ == "__main__":
    main()
