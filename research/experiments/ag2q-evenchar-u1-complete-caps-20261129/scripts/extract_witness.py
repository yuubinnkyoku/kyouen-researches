import json, random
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
def greedy_maximal(e, modulus, seed, want_u, want_size=None, tries=200000):
    q, mul = gf(e, modulus)
    pts = [(x, y) for x in range(q) for y in range(q)]
    N = q*q
    def lines_of(p):
        x, y = p
        return [(d, y ^ mul(d, x)) for d in range(q)] + [(q, x)]
    rng = random.Random(seed)
    for t in range(tries):
        cnt = {}; inS = [False]*N; S = []
        order = list(range(N)); rng.shuffle(order)
        changed = True
        while changed:
            changed = False
            for i in order:
                if inS[i]: continue
                ls = lines_of(pts[i])
                if any(cnt.get(l, 0) >= 2 for l in ls): continue
                inS[i] = True; S.append(i)
                for l in ls: cnt[l] = cnt.get(l, 0) + 1
                changed = True
        # u
        usec = set(d for (d, b), c in cnt.items() if c >= 2)
        u = (q+1) - len(usec)
        if u == want_u and (want_size is None or len(S) == want_size):
            return sorted([pts[i] for i in S]), len(S), t
    return None, None, tries
out = {}
for (e, mod, seed, wu, ws, tag) in [(4, 0x13, 42, 1, 10, "q16_u1_size10"), (4, 0x13, 7, 1, None, "q16_u1_any"), (5, 0x25, 43, 1, 16, "q32_u1_size16")]:
    S, m, t = greedy_maximal(e, mod, seed, wu, ws)
    out[tag] = {"e": e, "modulus": hex(mod), "seed": seed, "size": m, "u": wu, "tries": t, "S": S}
    print(tag, "size", m, "tries", t)
json.dump(out, open("witnesses_u1.json", "w"), indent=1)
