#!/usr/bin/env python3
"""impl B (Python): independent verification for the size-(q+1) cap theorems.

Tasks:
  1. q=4: brute-force ALL 2^16 subsets of AG(2,4); recompute per-size cap counts,
     per-size complete counts, u-histograms for sizes 4 and 5. Must exactly match
     impl A (Node) output.
  2. Witness family e=2..7 (q=4..128): conic C = {(t:t^2:1)} u {(0:1:0)} with
     nucleus N=(1:0:0); line at infinity l_inf = {X = Y + bZ} with Tr(b)=1
     (external to C, avoiding N). S = image of C in AG = PG \\ l_inf under the
     basis (X'=Y, Y'=Z, Z'=X+Y+bZ), affine coords (X'/Z', Y'/Z').
     Verify: |S|=q+1, cap, u(S)=0, incomplete, nucleus image unattacked, and
     every affine line through the nucleus image meets S exactly once.
  3. Sample check at q=16/32: randomized-greedy arcs of size exactly q+1
     (bitmask incremental, restarts, fixed seeds); verify u=0 and incompleteness.

GF(2^e): log/exp tables from a primitive element; division via inverse table.
Moduli (repo convention): e=2: x^2+x+1, e=3: x^3+x+1, e=4: x^4+x+1,
e=5: x^5+x^2+1, e=6: x^6+x+1, e=7: x^7+x+1.
"""
import json
import random

MODS = {2: 0x7, 3: 0xB, 4: 0x13, 5: 0x25, 6: 0x43, 7: 0x83}


def build_gf(e):
    q = 1 << e
    mod = MODS[e]

    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & q:
                a ^= mod
        return r

    for g in range(2, q):
        x, order = 1, 0
        while True:
            x = mul(x, g)
            order += 1
            if x == 1:
                break
        if order == q - 1:
            break
    assert order == q - 1
    exp = [0] * (2 * q)
    log = [0] * q
    x = 1
    for i in range(q - 1):
        exp[i] = x
        log[x] = i
        x = mul(x, g)
    for i in range(q - 1, 2 * q):
        exp[i] = exp[i - (q - 1)]

    def fm(a, b):
        return 0 if (a == 0 or b == 0) else exp[log[a] + log[b]]

    def tr(a):
        r = 0
        x = a
        for _ in range(e):
            r ^= x & 1
            x = fm(x, x)
        return r

    inv = [0] * q
    for a in range(1, q):
        inv[a] = exp[(q - 1) - log[a]] if a != 1 else 1
    inv[1] = 1
    return q, fm, tr, inv, mul


def affine_lines(q, fm, inv):
    """AG(2,q) lines: id = y*q+x. Returns (lines list, lid dict (p,d)->idx)."""
    lines = []
    lid = {}
    for d in range(q):
        for c in range(q):
            pts = [(fm(d, x) ^ c) * q + x for x in range(q)]
            for p in pts:
                lid[(p, d)] = len(lines)
            lines.append(pts)
    for c in range(q):
        pts = [y * q + c for y in range(q)]
        for p in pts:
            lid[(p, q)] = len(lines)
        lines.append(pts)
    return lines, lid


def pair_dir(a, b, q, fm, inv):
    if a % q == b % q:
        return q
    xa, ya = a % q, a // q
    xb, yb = b % q, b // q
    return fm(ya ^ yb, inv[xa ^ xb])


def analyze(Sset, q, fm, inv, lines, lid):
    """Sset: set of point ids. Returns (cap, u, complete, attacked_mask_int)."""
    pts = list(Sset)
    n = len(pts)
    dir_hit = [False] * (q + 1)
    secant_lines = set()
    ok = True
    N = q * q
    full = (1 << N) - 1
    attacked = 0
    linemask = [0] * len(lines)  # rebuild per call (small)
    for idx, pts_l in enumerate(lines):
        m = 0
        for p in pts_l:
            m |= 1 << p
        linemask[idx] = m
    for i in range(n):
        for j in range(i + 1, n):
            a, b = pts[i], pts[j]
            d = pair_dir(a, b, q, fm, inv)
            li = lid[(a, d)]
            if li in secant_lines:
                ok = False  # line already has 2 S-points -> 3 collinear
            secant_lines.add(li)
            dir_hit[d] = True
            attacked |= linemask[li]
    cap = ok
    D = sum(1 for d in range(q + 1) if dir_hit[d])
    u = (q + 1) - D
    complete = cap and (attacked | ((lambda: 0)())) | 0
    sMask = 0
    for p in pts:
        sMask |= 1 << p
    complete = cap and ((attacked | sMask) == full)
    return cap, u, complete


def task_q4_brute():
    q, fm, tr, inv, mul = build_gf(2)
    lines, lid = affine_lines(q, fm, inv)
    N = q * q
    size_count = [0] * (N + 1)
    size_complete = [0] * (N + 1)
    u_hist = {4: [0] * (q + 2), 5: [0] * (q + 2)}
    joint = {4: {}, 5: {}}
    for mask in range(1 << N):
        S = {i for i in range(N) if (mask >> i) & 1}
        k = len(S)
        if k == 0:
            size_count[0] += 1
            continue
        if k < 3:
            size_count[k] += 1
            continue
        cap, u, comp = analyze(S, q, fm, inv, lines, lid)
        if not cap:
            continue
        size_count[k] += 1
        if comp:
            size_complete[k] += 1
        if k in (4, 5):
            u_hist[k][u] += 1
            key = (u, comp)
            joint[k][key] = joint[k].get(key, 0) + 1
    return {
        "task": "q4_brute_2pow16",
        "total_caps_incl_empty": sum(size_count),
        "size_count": size_count,
        "size_complete": size_complete,
        "u_hist_4": u_hist[4],
        "u_hist_5": u_hist[5],
        "joint_4": {f"u{u}_{'comp' if c else 'incomp'}": v for (u, c), v in joint[4].items()},
        "joint_5": {f"u{u}_{'comp' if c else 'incomp'}": v for (u, c), v in joint[5].items()},
    }


def task_witness(e):
    q, fm, tr, inv, mul = build_gf(e)
    beta = next(b for b in range(1, q) if tr(b) == 1)
    C = [(t, fm(t, t), 1) for t in range(q)] + [(0, 1, 0)]
    N = (1, 0, 0)

    def to_ag(P):
        X, Y, Z = P
        zp = X ^ Y ^ fm(beta, Z)
        assert zp != 0, "point on l_inf"
        a = fm(Y, inv[zp])
        b = fm(Z, inv[zp])
        return b * q + a

    S = [to_ag(P) for P in C]
    assert len(set(S)) == q + 1
    Sset = set(S)
    Nid = to_ag(N)
    assert Nid not in Sset
    lines, lid = affine_lines(q, fm, inv)
    cap, u, comp = analyze(Sset, q, fm, inv, lines, lid)
    # nucleus: every affine line through Nid meets S exactly once
    once = all(sum(1 for p in lines[lid[(Nid, d)]] if p in Sset) == 1 for d in range(q + 1))
    # Nid unattacked: on no secant of S  <=> not in attacked mask
    # recompute attacked mask only
    ptsl = list(Sset)
    attacked = 0
    linemask = {}
    for i in range(len(ptsl)):
        for j in range(i + 1, len(ptsl)):
            a, b = ptsl[i], ptsl[j]
            d = pair_dir(a, b, q, fm, inv)
            li = lid[(a, d)]
            if li not in linemask:
                m = 0
                for p in lines[li]:
                    m |= 1 << p
                linemask[li] = m
            attacked |= linemask[li]
    unattacked = not ((attacked >> Nid) & 1)
    return {
        "e": e, "q": q, "beta": beta, "size": len(Sset), "cap": cap, "u": u,
        "complete": comp, "nucleus_unattacked": unattacked,
        "nucleus_once_per_line": once,
        "S_ids": sorted(Sset), "nucleus_id": Nid,
    }


def task_sample(e, target, restarts, seed, want):
    q, fm, tr, inv, mul = build_gf(e)
    lines, lid = affine_lines(q, fm, inv)
    linemask = []
    for pts_l in lines:
        m = 0
        for p in pts_l:
            m |= 1 << p
        linemask.append(m)
    N = q * q
    rng = random.Random(seed)
    found = []
    tries = 0
    for r in range(restarts):
        tries += 1
        S = []
        attacked = 0
        order = list(range(N))
        rng.shuffle(order)
        for p in order:
            if (attacked >> p) & 1:
                continue
            for s in S:
                attacked |= linemask[lid[(p, pair_dir(p, s, q, fm, inv))]]
            S.append(p)
            if len(S) == target:
                break
        if len(S) == target:
            cap, u, comp = analyze(set(S), q, fm, inv, lines, lid)
            found.append({"restart": r, "u": u, "complete": comp, "cap": cap})
            if len(found) >= want:
                break
    return {
        "task": "sample_greedy_arcs", "e": e, "q": q, "target_size": target,
        "restarts_used": tries, "n_samples": len(found),
        "all_cap": all(f["cap"] for f in found),
        "u_values": sorted(set(f["u"] for f in found)),
        "any_complete": any(f["complete"] for f in found),
        "seed": seed,
    }


def main():
    out = {}
    out["q4"] = task_q4_brute()
    out["witnesses"] = [task_witness(e) for e in range(2, 8)]
    out["sample_q16"] = task_sample(4, 17, 20000, 2, 60)
    out["sample_q32"] = task_sample(5, 33, 60000, 3, 10)
    print(json.dumps(out))


if __name__ == "__main__":
    main()
