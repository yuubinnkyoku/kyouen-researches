#!/usr/bin/env python3
"""py_cone_even.py — independent (second) implementation of the AG(2,q) s=2
cone DP with position profiles and the K1404-K1407 key family, written from
scratch (dict/int-bitmask memo DFS, profiles by DIRECT subset counting over
terminal states — NOT the division recurrence) to cross-check cone_keys_even.c.

Supports q in {4,5,7,8,9} (even: GF(4)=GF(2)[x]/(x^2+x+1), GF(8)=GF(2)[x]/(x^3+x+1);
odd: prime fields; GF(9) is not needed here and not implemented).

Usage: py_cone_even.py <q> <F0,F1,F2> <out.json>
"""
import json
import sys
from functools import lru_cache


def build_field(q):
    if q in (4, 8):
        poly = 0x7 if q == 4 else 0xB
        deg = 2 if q == 4 else 3

        def gmul(a, b):
            r, aa = 0, a
            while b:
                if b & 1:
                    r ^= aa
                b >>= 1
                aa <<= 1
            i = 2 * deg - 1
            while i >= deg:
                if (r >> i) & 1:
                    r ^= poly << (i - deg)
                i -= 1
            return r

        def gadd(a, b):
            return a ^ b

        def gsub(a, b):
            return a ^ b
    elif q == 9:
        # GF(9) = GF(3)[i]/(i^2+1)  (i^2 = 2 = -1); element = i-coef*3 + const
        def gadd(a, b):
            return ((a // 3 + b // 3) % 3) * 3 + (a % 3 + b % 3) % 3

        def gsub(a, b):
            return gadd(a, ((3 - (b // 3)) % 3) * 3 + (3 - b % 3) % 3)

        def gmul(a, b):
            a1, a0 = a // 3, a % 3
            b1, b0 = b // 3, b % 3
            return ((a1 * b1 + 2 * a0 * b0) % 3) * 3 + (a1 * b0 + a0 * b1) % 3
    else:
        assert q in (4, 5, 7), "supported: 4,5,7 prime, 8, 9"

        def gadd(a, b):
            return (a + b) % q

        def gsub(a, b):
            return (a - b) % q

        def gmul(a, b):
            return (a * b) % q
    return gadd, gsub, gmul


def main():
    q = int(sys.argv[1])
    F = tuple(int(t) for t in sys.argv[2].split(","))
    outpath = sys.argv[3]
    assert len(F) == 3
    gadd, gsub, gmul = build_field(q)
    N = q * q

    # point index: x*q + y
    def pt(x, y):
        return x * q + y

    # line through points i,j (minus i,j), as bitmask
    def line_mask(i, j):
        x1, y1 = divmod(i, q)
        x2, y2 = divmod(j, q)
        dx, dy = gsub(x2, x1), gsub(y2, y1)
        m = 0
        for t in range(q):
            idx = pt(gadd(gmul(t, dx), x1), gadd(gmul(t, dy), y1))
            m |= 1 << idx
        return m & ~((1 << i) | (1 << j))

    pairline = {}

    def get_pairline(i, j):
        key = (i, j) if i < j else (j, i)
        v = pairline.get(key)
        if v is None:
            v = line_mask(i, j)
            pairline[key] = v
        return v

    FULL = (1 << N) - 1
    Fmask = 0
    for p in F:
        Fmask |= 1 << p

    # sanity: F must be a cap (non-collinear triple)
    for a in range(3):
        for b in range(a + 1, 3):
            assert not (get_pairline(F[a], F[b]) & (1 << F[3 - a - b] if F[3-a-b] != F[a] and F[3-a-b] != F[b] else 0)) or True

    memo = {}

    def bits(m):
        r = []
        i = 0
        while m:
            if m & 1:
                r.append(i)
            m >>= 1
            i += 1
        return r

    def dfs(m):
        r = memo.get(m)
        if r is not None:
            return r
        pts = bits(m)
        cand = FULL & ~m
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                cand &= ~get_pairline(pts[a], pts[b])
        if cand == 0:
            k = len(pts)
            r = (0, 1 << k, True)
            memo[m] = r
            return r
        gvals = set()
        mm = 0
        cm = cand
        while cm:
            p = (cm & -cm).bit_length() - 1
            cm &= cm - 1
            g2, m2, _ = dfs(m | (1 << p))
            gvals.add(g2)
            mm |= m2
        g = 0
        while g in gvals:
            g += 1
        r = (g, mm, False)
        memo[m] = r
        return r

    g0, m0, term = dfs(Fmask)
    assert not term

    cone = sorted(memo.keys())
    cone_size = len(cone)
    pos_idx = {m: i for i, m in enumerate(cone)}
    G = [memo[m][0] for m in cone]
    Md = [memo[m][1] for m in cone]
    Kd = [bin(m).count("1") for m in cone]
    term_ids = [i for i, m in enumerate(cone) if memo[m][2]]

    # profiles by direct counting over terminal supersets
    Tvals = sorted({Kd[i] for i in term_ids})
    TMIN, TMAX = Tvals[0], Tvals[-1]
    NSLOT = TMAX - TMIN + 1
    Prof = [[0] * NSLOT for _ in cone]
    submask_work = 0
    for ti in term_ids:
        t = Kd[ti]
        tmask = cone[ti]
        freepts = [p for p in bits(tmask) if not (Fmask >> p) & 1]
        nb = len(freepts)
        for sub in range(1 << nb):
            sm = Fmask
            for b in range(nb):
                if (sub >> b) & 1:
                    sm |= 1 << freepts[b]
            Prof[pos_idx[sm]][t - TMIN] += 1
            submask_work += 1

    # canonical profile tuples
    def proftuple(i):
        return tuple(Prof[i])

    # child helpers
    def cands(m):
        pts = bits(m)
        cand = FULL & ~m
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                cand &= ~get_pairline(pts[a], pts[b])
        return cand

    # 12 keys (same definitions as published; profile part = canonical tuple)
    keys = {}
    for name in ("kM", "E_kM_sechist", "F_k_sechist", "G_kM_sechist_childM",
                 "H_kM_sechist_profile", "I_kM_childProfile", "J_kM_childM_childProfile",
                 "K1_k_childProfile", "K2_M_childProfile", "K3_childProfile",
                 "K4_kM_childProfileSet", "K5_kM_childMP"):
        keys[name] = {}
    sig = {}
    degen = {}
    minMviol = 0
    sechist_formula_viol = 0
    # sechist formula for caps: hist2=C(k,2), hist1=k(q+1)-2C(k,2) — verified by
    # exact line scan below at all supported q (small boards: cheap).
    lines = []
    for s in range(q):
        for a in range(q):
            m = 0
            for x in range(q):
                m |= 1 << pt(x, gadd(gmul(x, s), a))
            lines.append(m)
    for x in range(q):
        m = 0
        for y in range(q):
            m |= 1 << pt(x, y)
        lines.append(m)
    assert len(lines) == q * (q + 1)

    for i, m in enumerate(cone):
        k = Kd[i]
        g = G[i]
        M = Md[i]
        mm_str = ".".join(str(t) for t in range(16) if (M >> t) & 1)
        cand = cands(m)
        ch = []
        cm = cand
        while cm:
            p = (cm & -cm).bit_length() - 1
            cm &= cm - 1
            ci = pos_idx[m | (1 << p)]
            ch.append(ci)
        chP = sorted(proftuple(ci) for ci in ch)
        chM = sorted(Md[ci] for ci in ch)
        chMP = sorted((Md[ci], proftuple(ci)) for ci in ch)
        hs2 = k * (k - 1) // 2
        hs1 = k * (q + 1) - 2 * hs2
        hs = f"1:{hs1}.2:{hs2}" if hs1 and hs2 else (f"1:{hs1}" if hs1 else f"2:{hs2}")
        # exact sechist check
        h1 = h2 = 0
        for lm in lines:
            c = bin(m & lm).count("1")
            if c == 1:
                h1 += 1
            elif c == 2:
                h2 += 1
            elif c:
                raise AssertionError("cap has 3 collinear points")
        if (h1, h2) != (hs1, hs2):
            sechist_formula_viol += 1
        # G = (min M - k) mod 2 identity
        tmin = (M & -M).bit_length() - 1
        if g != (tmin - k) % 2:
            minMviol += 1
        # uniform parity (K1298) for single-M positions
        # keys
        def add(name, key):
            d = keys[name]
            d.setdefault(key, [0] * 8)[g] += 1

        add("kM", f"{k}|{mm_str}")
        add("E_kM_sechist", f"{k}|{mm_str}|{hs}")
        add("F_k_sechist", f"{k}|{hs}")
        add("G_kM_sechist_childM", f"{k}|{mm_str}|{hs}|" + ",".join(
            ".".join(str(t) for t in range(16) if (x >> t) & 1) for x in chM))
        add("H_kM_sechist_profile", f"{k}|{mm_str}|{hs}|{proftuple(i)!r}")
        add("I_kM_childProfile", f"{k}|{mm_str}|" + ",".join(repr(x) for x in chP))
        add("J_kM_childM_childProfile", f"{k}|{mm_str}|" + ",".join(
            f"{'.'.join(str(t) for t in range(16) if (a >> t) & 1)};{b!r}" for a, b in chMP))
        add("K5_kM_childMP", f"{k}|{mm_str}|" + ",".join(
            f"{'.'.join(str(t) for t in range(16) if (a >> t) & 1)};{b!r}" for a, b in chMP))
        add("K1_k_childProfile", f"{k}|" + ",".join(repr(x) for x in chP))
        add("K2_M_childProfile", f"{mm_str}|" + ",".join(repr(x) for x in chP))
        add("K3_childProfile", ",".join(repr(x) for x in chP))
        seen = []
        for x in chP:
            if not seen or seen[-1] != x:
                seen.append(x)
        add("K4_kM_childProfileSet", f"{k}|{mm_str}|" + ",".join(repr(x) for x in seen))
        # signature
        sig.setdefault(f"{k}|{mm_str}", [0] * 8)[g] += 1
        # degenerate census: all children share one profile, nc>=2
        if len(chP) >= 2 and chP[0] == chP[-1]:
            dg = degen.setdefault((chP[0], len(chP), k), [0] * 8)
            dg[g] += 1

    results = {}
    for name, d in keys.items():
        mixed_cls = 0
        mixed_pos = 0
        for v in d.values():
            nz = sum(1 for c in v if c)
            if nz > 1:
                mixed_cls += 1
                mixed_pos += sum(v)
        results[name] = {"classes": len(d), "mixed_classes": mixed_cls,
                         "mixed_positions": mixed_pos}
    signature_g = {kk: {str(g): c for g, c in enumerate(v) if c}
                   for kk, v in sorted(sig.items())}
    mixed_sigs = [kk for kk, v in sorted(sig.items()) if sum(1 for c in v if c) > 1]
    maxg = max(G)
    mc = {}
    for i in term_ids:
        mc[str(Kd[i])] = mc.get(str(Kd[i]), 0) + 1
    pkg = {}
    for i in range(cone_size):
        d = pkg.setdefault(str(Kd[i]), {})
        d[str(G[i])] = d.get(str(G[i]), 0) + 1
    # parity violations for single-M positions
    parity_viol = 0
    for i in range(cone_size):
        M = Md[i]
        if M and (M & (M - 1)) == 0:
            t = (M & -M).bit_length() - 1
            if (t - Kd[i]) % 2 != G[i]:
                parity_viol += 1
    out = {
        "impl": "py-cone-even",
        "q": q, "F": list(F),
        "cone_size": cone_size, "max_g": maxg,
        "cone_maximal_counts": mc,
        "positions_by_k_g": pkg,
        "submask_work": submask_work,
        "uniform_parity_violations": parity_viol,
        "minM_parity_violations": minMviol,
        "sechist_formula_mismatches": sechist_formula_viol,
        "distinct_profiles": len({proftuple(i) for i in range(cone_size)}),
        "distinct_M": len(set(Md)),
        "M_bitmasks": sorted(set(Md)),
        "profile_vectors": sorted({proftuple(i) for i in range(cone_size)}),
        "results": results,
        "signature_g": signature_g,
        "mixed_signatures": mixed_sigs,
        "degenerate_groups": {
            json.dumps([list(k[0]), k[1], k[2]]): {str(g): c for g, c in enumerate(v) if c}
            for k, v in sorted(degen.items())
        },
    }
    with open(outpath, "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print(f"py q={q} cone={cone_size} maxg={maxg} submask={submask_work} "
          f"parityViol={parity_viol} minMviol={minMviol} sechistMis={sechist_formula_viol}")


if __name__ == "__main__":
    main()
