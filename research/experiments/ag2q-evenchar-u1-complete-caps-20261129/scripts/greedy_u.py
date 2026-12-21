import json, random, sys
def gf(e, modulus):
    q = 1 << e
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a & q: a ^= modulus
        return r
    return q, mul
def run(e, modulus, restarts, seed):
    q, mul = gf(e, modulus)
    pts = [(x, y) for x in range(q) for y in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    # direction d in 0..q : d<q slope d, d=q vertical
    # line id: for direction d, line through (x0,0) representative; use dict key (d, b) where line = {(x, mul(d,x)^b)} ; vertical: (q, x)
    def lines_of(p):
        x, y = p
        out = []
        for d in range(q):
            b = y ^ mul(d, x)
            out.append((d, b))
        out.append((q, x))
        return out
    rng = random.Random(seed)
    N = q*q
    u_hist = {}
    size_hist = {}
    for _ in range(restarts):
        cnt = {}
        S = []
        inS = [False]*N
        order = list(range(N)); rng.shuffle(order)
        # greedy pass, then repeat until maximal
        changed = True
        while changed:
            changed = False
            for i in order:
                if inS[i]: continue
                p = pts[i]
                ls = lines_of(p)
                if any(cnt.get(l, 0) >= 2 for l in ls): continue
                inS[i] = True; S.append(i)
                for l in ls: cnt[l] = cnt.get(l, 0) + 1
                changed = True
        m = len(S)
        # u: directions with no secant
        u = 0
        for d in range(q+1):
            # any line of direction d with cnt>=2?
            found = False
            for (dd, b), c in cnt.items():
                if dd == d and c >= 2: found = True; break
            if not found: u += 1
        u_hist[u] = u_hist.get(u, 0) + 1
        size_hist.setdefault(m, {}).setdefault(u, 0)
        size_hist[m][u] += 1
    return {"e": e, "q": q, "restarts": restarts, "seed": seed, "u_hist": u_hist,
            "size_u": {str(k): v for k, v in sorted(size_hist.items())}}
res = []
for (e, mod, restarts, seed) in [(4, 0x13, 20000, 42), (5, 0x25, 4000, 43)]:
    r = run(e, mod, restarts, seed)
    res.append(r); print(json.dumps(r))
json.dump(res, open("out_greedy_u.json", "w"), indent=1)
