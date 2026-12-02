"""W(3,q) board + the Heisenberg translation model about a point omicron,
plus the structural checks reported in PROOF7.md.

Self-contained (no imports from the rest of the repo).
"""
import itertools
import json
import random
import sys
from math import comb


def norm(v, q):
    for x in v:
        if x % q:
            iv = pow(x, q - 2, q)
            return tuple((y * iv) % q for y in v)
    return None


def board(q):
    pts = sorted({norm(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)

    def B(u, v):
        return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % q

    lineset = {}
    for i in range(n):
        u = pts[i]
        for j in range(i + 1, n):
            v = pts[j]
            sp = set()
            for a in range(q):
                for b in range(q):
                    if a or b:
                        sp.add(idx[norm(tuple((a * u[k] + b * v[k]) % q for k in range(4)), q)])
            lineset.setdefault(frozenset(sp), (i, j))
    lines = [sorted(s) for s in lineset]
    basis = [lineset[frozenset(s)] for s in lines]
    iso = [B(pts[a], pts[b]) == 0 for (a, b) in basis]
    masks = []
    for L in lines:
        m = 0
        for p in L:
            m |= 1 << p
        masks.append(m)
    iso_idx = [i for i, f in enumerate(iso) if f]
    non_idx = [i for i, f in enumerate(iso) if not f]
    inc = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            inc[p].append(li)
    planes = [frozenset(k for k in range(n) if B(p, pts[k]) == 0) for p in pts]
    return dict(q=q, pts=pts, n=n, B=B, lines=lines, masks=masks, iso=iso,
                iso_idx=iso_idx, non_idx=non_idx, inc=inc, planes=planes, idx=idx)


class Chart:
    def __init__(self, brd):
        q, pts, B = brd["q"], brd["pts"], brd["B"]
        self.q = q
        self.brd = brd
        self.omicron = pts.index((1,) + (0,) * 3)
        self.ptidx = [i for i in range(brd["n"]) if B(pts[i], pts[self.omicron]) != 0]
        self.of, self.co = {}, {}
        for i in self.ptidx:
            p = pts[i]
            inv = pow(p[2], q - 2, q)
            c = tuple((x * inv) % q for x in p)
            self.of[(c[0], c[1], c[3])] = i
            self.co[i] = (c[0], c[1], c[3])
        # group law: (a,b,c)(a',b',c') = (a+a'+s(cb'-bc'), b+b', c+c')
        probe = list(self.of)[:3]
        self.s = None
        for cand in (+1, -1):
            good = True
            for u in probe:
                for v in probe:
                    uv = self.mul(self.inv(u, cand), v, cand)
                    if uv[0] != B(pts[self.of[u]], pts[self.of[v]]):
                        good = False
            if good:
                self.s = cand
        assert self.s is not None
        # 8 subgroups U_d = <(0,beta,gamma)>, one per point of PG(1,q);  the line
        # through (a,b,c) in direction [beta:gamma] is the right coset (a,b,c) U_d
        self.dirs = []
        for be, ga in [(1, 0)] + [(t, 1) for t in range(q)]:
            U = frozenset({(0, (t * be) % q, (t * ga) % q) for t in range(q)})
            for h in U:
                assert self.mul(h, h) or True
            assert len(U) == q and all(self.mul(u, v) in U for u in U for v in U)
            self.dirs.append(((be, ga), U))

    def mul(self, u, v, s=None):
        q = self.q
        s = self.s if s is None else s
        return ((u[0] + v[0] + s * (u[2] * v[1] - u[1] * v[2])) % q,
                (u[1] + v[1]) % q, (u[2] + v[2]) % q)

    def inv(self, u, s=None):
        q = self.q
        return ((-u[0]) % q, (-u[1]) % q, (-u[2]) % q)

    def cosets(self, d):
        U = dict(self.dirs)[d]
        seen, out = set(), []
        for g in self.of:
            if g in seen:
                continue
            C = frozenset(self.mul(g, h) for h in U)
            seen |= C
            out.append(C)
        return out


def local_search(brd, m, rng, max_steps=300000, k_cand=24):
    q, masks, iso_idx, inc = brd["q"], brd["masks"], brd["iso_idx"], brd["inc"]
    n, size = brd["n"], m * (0)
    size = m * (q * q + 1)
    mask = 0
    for p in rng.sample(range(n), size):
        mask |= 1 << p
    inset = [(mask >> p) & 1 for p in range(n)]
    cnt = [0] * len(masks)
    for li in iso_idx:
        cnt[li] = (masks[li] & mask).bit_count()
    cost = sum((cnt[li] - m) ** 2 for li in iso_idx)
    steps = 0
    while cost > 0 and steps < max_steps:
        steps += 1
        ins = [p for p in range(n) if inset[p]]
        outs = [p for p in range(n) if not inset[p]]
        bd, bp = None, None
        for _ in range(k_cand):
            p = ins[rng.randrange(len(ins))]
            r = outs[rng.randrange(len(outs))]
            d = 0
            for li in inc[p]:
                if li not in iso_idx or (masks[li] >> r) & 1:
                    continue
                c = cnt[li]
                d += (c - 1 - m) ** 2 - (c - m) ** 2
            for li in inc[r]:
                if li not in iso_idx or (masks[li] >> p) & 1:
                    continue
                c = cnt[li]
                d += (c + 1 - m) ** 2 - (c - m) ** 2
            if bd is None or d < bd:
                bd, bp = d, (p, r)
                if d < 0:
                    break
        p, r = bp
        if bd < 0 or (bd == 0 and rng.random() < 0.6) or rng.random() < 0.02:
            for li in inc[p]:
                if li in iso_idx and not ((masks[li] >> r) & 1):
                    cnt[li] -= 1
            for li in inc[r]:
                if li in iso_idx and not ((masks[li] >> p) & 1):
                    cnt[li] += 1
            inset[p] = 0
            inset[r] = 1
            mask ^= (1 << p) | (1 << r)
            cost += bd
    return cost, mask


def nj(brd, mask, jmax):
    c = [0] * (jmax + 1)
    for li in brd["non_idx"]:
        j = (brd["masks"][li] & mask).bit_count()
        if j <= jmax:
            c[j] += 1
    return c


def load_parts(path):
    out, cur = [], []
    for line in open(path):
        line = line.strip()
        if line.startswith("#"):
            if cur:
                out.append(cur)
            cur = []
        elif line:
            cur += [int(x) for x in line.split()]
    if cur:
        out.append(cur)
    return out


def main():
    rep = {}
    rng = random.Random(20261202)

    for q in (5, 7):
        brd = board(q)
        ch = Chart(brd)
        key = f"q{q}"
        r = dict(points=brd["n"], gq_lines=len(brd["iso_idx"]),
                 noniso_lines=len(brd["non_idx"]), chart=len(ch.ptidx),
                 group_sign=ch.s, omicron=ch.omicron)
        # 1. collinearity <=> u^{-1}v has zero central coordinate
        che, bad = list(ch.of), 0
        for i in range(len(che)):
            for v in che[i + 1:]:
                if (ch.mul(ch.inv(che[i]), v)[0] == 0) != \
                   (brd["B"](brd["pts"][ch.of[che[i]]], brd["pts"][ch.of[v]]) == 0):
                    bad += 1
        r["collinearity_mismatch"] = bad
        # 2. cosets of the 8 subgroups == the chart lines
        perp = brd["planes"][ch.omicron]
        chartlines = {frozenset(brd["lines"][li]) for li in brd["iso_idx"] if ch.omicron not in brd["lines"][li]}
        allc = set()
        for d, U in ch.dirs:
            assert len(U) == q
            for C in ch.cosets(d):
                allc.add(frozenset(brd["idx"][brd["pts"][ch.of[c]]] for c in C))
        r["chart_lines"] = len(chartlines)
        r["cosets"] = len(allc)
        r["cosets_are_chart_lines"] = (allc == chartlines)
        # 3. two distinct directions: every coset pair meets in exactly 1 point
        sig = {}
        for d, _ in ch.dirs:
            cu = {c: i for i, C in enumerate(ch.cosets(d)) for c in C}
            sig[d] = cu
        ds = [d for d, _ in ch.dirs]
        meets = set()
        for i in range(len(ds)):
            for j in range(i + 1, len(ds)):
                pairs = set()
                for p in ch.of:
                    pairs.add((sig[ds[i]][p], sig[ds[j]][p]))
                meets.add(len(pairs))
        r["two_direction_distinct_cells"] = sorted(meets)
        rep[key] = r

    # ---- witnesses ------------------------------------------------------
    brd5 = board(5)
    w5 = []
    seen = set()
    for _ in range(60):
        cost, mask = local_search(brd5, 3, rng)
        if cost == 0 and mask not in seen:
            seen.add(mask)
            w5.append(mask)
        if len(w5) >= 3:
            break
    rep["q5_m3_witnesses"] = len(w5)

    q7 = board(7)
    parts = load_parts("../independent_m3_partitions/partition_2ovoids.txt")
    ch5 = Chart(brd5)
    ch7 = Chart(q7)

    # plane dichotomy:  t_pi in {1+(q+1)(m-1), (q+1)m}
    def dichotomy(brd, mask, q, m):
        want = {1 + (q + 1) * (m - 1), (q + 1) * m}
        tt = {}
        for pole in range(brd["n"]):
            tt[pole] = sum(1 for p in brd["planes"][pole] if (mask >> p) & 1)
        ok = all((tt[p] == 1 + (q + 1) * (m - 1)) == bool((mask >> p) & 1) for p in tt)
        return dict(vals=sorted(set(tt.values())), want=sorted(want), ok=ok)

    rep["q5_m3_dichotomy"] = [dichotomy(brd5, mk, 5, 3) for mk in w5]
    ok7 = []
    for P in parts[:2]:
        mask = 0
        for p in P:
            mask |= 1 << p
        d = dichotomy(q7, mask, 7, 2)
        d["is_2ovoid"] = all((q7["masks"][li] & mask).bit_count() == 2 for li in q7["iso_idx"])
        ok7.append(d)
    rep["q7_m2_dichotomy"] = ok7

    # complement duality:  n_j(S^c) = n_{q+1-j}(S)
    cd = []
    for mk in w5:
        full = (1 << brd5["n"]) - 1
        a = nj(brd5, mk, 6)
        b = nj(brd5, full ^ mk, 6)
        cd.append(dict(nj=a, nj_comp=b, dual=b == a[::-1], equal=b == a))
    for P in parts[:2]:
        mask = 0
        for p in P:
            mask |= 1 << p
        full = (1 << q7["n"]) - 1
        a = nj(q7, mask, 4)
        b = nj(q7, full ^ mask, 8)
        b8 = b[:5]
        cd.append(dict(q=7, nj=a, nj_comp_low=b8, dual=(b[::-1][:5] == a),
                       complement_ovoid=all((q7["masks"][li] & (full ^ mask)).bit_count() == 6
                                            for li in q7["iso_idx"])))
    rep["complement_duality"] = cd

    # translation-model profile:  |S cap gU_d| for the q=5 3-ovoids and (7,2)
    prof = []
    for mk in w5[:2]:
        S = {ch5.co[p] for p in range(brd5["n"]) if (mk >> p) & 1 and p in ch5.co}
        e = dict(q=5, m=3, omicron_in_S=bool((mk >> ch5.omicron) & 1), chart_hits=len(S))
        e["per_direction"] = []
        for d, U in ch5.dirs:
            hist = {}
            for C in ch5.cosets(d):
                k = len(C & S)
                hist[k] = hist.get(k, 0) + 1
            e["per_direction"].append({str(k): v for k, v in sorted(hist.items())})
        prof.append(e)
    rep["translation_profile"] = prof

    # (7,3) forced plane sum and the order-4 relation
    N, q = 150, 7
    ssum = {k: N * comb(17, k) + ((q+1)*(q*q+1) - N) * comb(24, k) for k in range(1, 6)}
    rep["q7_m3_forced"] = dict(
        N=N, planes=sum(1 for _ in range(q ** 3 + q ** 2 + q + 1)),
        plane_pairs=ssum, C_N_4=comb(N, 4),
        K4_bound=(comb(N, 4) - ssum[4]) // q,
        D_minus=comb(N, 4) - ssum[4])
    print(json.dumps(rep, indent=1, default=str))


if __name__ == "__main__":
    main()

