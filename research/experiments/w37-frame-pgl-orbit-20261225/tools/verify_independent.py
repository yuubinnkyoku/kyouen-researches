#!/usr/bin/env python3
"""Independent verifier for the w37 frame/PGL orbit audit.

Builds W(3,7)=Q(4,7) from coordinates over F_7 (no import of wplane, no C
search code), checks input/frame_data.txt and input/dual_q7_m2.json agree with
the fresh geometry, verifies the prior canonical-slice witness (overlap 3),
and independently checks every GSp element of overlap 2, 3, or 100 emitted by
tools/gsp_orbit_hist.c.  Also checks all histogram totals, group-order
identities, divisibility by the stabilizer order 16, and the PSp/outer split.
"""
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
q = 7
J = [[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]]
SQ = {1, 2, 4}


def canon(v):
    v = [int(c) % q for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, q)
            return tuple((x * inv) % q for x in v)
    return None


def dot(x, y):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def span(x, y):
    return frozenset(canon(tuple((s * a + t * b) % q for a, b in zip(x, y)))
                     for s in range(q) for t in range(q) if s or t)


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % q for j in range(4)]
            for i in range(4)]


def transpose(A):
    return [list(r) for r in zip(*A)]


def det_mod(A):
    M = [row[:] for row in A]
    d = 1
    for c in range(4):
        piv = next((r for r in range(c, 4) if M[r][c] % q), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d = d * M[c][c] % q
        inv = pow(M[c][c], -1, q)
        for r in range(c + 1, 4):
            f = M[r][c] * inv % q
            if f:
                M[r] = [(M[r][k] - f * M[c][k]) % q for k in range(4)]
    return d % q


def symp_scalar(A):
    """Return c in F7^* with A^T J A = c J, else None."""
    G = matmul(matmul(transpose(A), J), A)
    c = G[0][2] % q
    if c == 0:
        return None
    if all(G[i][j] % q == (c * J[i][j]) % q for i in range(4) for j in range(4)):
        return c
    return None


def proj_key(A):
    A = [[x % q for x in row] for row in A]
    for row in A:
        for x in row:
            if x:
                inv = pow(x, -1, q)
                return tuple(tuple(y * inv % q for y in r) for r in A)
    raise ValueError("zero matrix")


IDENT = proj_key([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])


def proj_order(A):
    cur = [row[:] for row in A]
    k = 1
    while proj_key(cur) != IDENT:
        cur = matmul(cur, A)
        k += 1
    return k


def matrix_order(A):
    I = [[int(i == j) for j in range(4)] for i in range(4)]
    cur = [row[:] for row in A]
    k = 1
    while cur != I:
        cur = matmul(cur, A)
        k += 1
    return k


def builds():
    pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4)} - {None})
    idx = {p: i for i, p in enumerate(pts)}
    iso = set()
    for i, x in enumerate(pts):
        for j in range(i + 1, len(pts)):
            if dot(x, pts[j]) == 0:
                iso.add(span(x, pts[j]))
    lines = sorted([tuple(sorted(idx[p] for p in L)) for L in iso], key=lambda L: list(L))
    return pts, idx, lines


PTS, IDX, LINES = builds()
PAIRLINE = {}
for _li, _L in enumerate(LINES):
    for _a in range(8):
        for _b in range(8):
            if _a != _b:
                PAIRLINE[(_L[_a], _L[_b])] = _li


def load_inputs():
    toks = (ROOT / "input/frame_data.txt").read_text().split()
    it = iter(toks)
    N, NL, NY = int(next(it)), int(next(it)), int(next(it))
    Pc = [tuple(int(next(it)) for _ in range(4)) for _ in range(N)]
    Lp = [tuple(int(next(it)) for _ in range(8)) for _ in range(NL)]
    Y = [int(next(it)) for _ in range(NY)]
    return Pc, Lp, Y


PC, LP, Y0 = load_inputs()
ISSET = set(Y0)


def eval_map(M):
    """Direct forward evaluation of M on the 100 lines of Y0."""
    imgs = []
    for li in Y0:
        u, v = LP[li][0], LP[li][1]
        xu = [sum(M[r][k] * PC[u][k] for k in range(4)) % q for r in range(4)]
        xv = [sum(M[r][k] * PC[v][k] for k in range(4)) % q for r in range(4)]
        iu, iv = IDX.get(canon(xu)), IDX.get(canon(xv))
        if iu is None or iv is None or iu == iv:
            return None, None
        im = PAIRLINE.get((iu, iv), -1)
        if im < 0:
            return None, None
        imgs.append(im)
    ov = sum(1 for im in imgs if im in ISSET)
    return imgs, ov


def two_cover(imgs):
    if len(imgs) != 100 or len(set(imgs)) != 100:
        return False
    deg = Counter(p for im in imgs for p in LINES[im])
    return all(deg[p] == 2 for p in range(400))


def shared_config(imgs, ov):
    shared = sorted(ISSET & set(imgs))
    assert len(shared) == ov
    pairs = {}
    for a_i, a in enumerate(shared):
        for b in shared[a_i + 1:]:
            pairs[(a, b)] = len(set(LINES[a]) & set(LINES[b]))
    return shared, pairs


def check_matrix(M, label):
    assert len(M) == 4 and all(len(r) == 4 for r in M), f"{label}: shape"
    assert all(0 <= x < q for r in M for x in r), f"{label}: entries not reduced"
    det = det_mod(M)
    assert det != 0, f"{label}: singular {det}"
    c = symp_scalar(M)
    cls = None if c is None else ("PSp" if c in SQ else "outer_GSp")
    imgs, ov = eval_map(M)
    assert imgs is not None, f"{label}: image has a non-isotropic line"
    assert two_cover(imgs), f"{label}: image is not a 2-cover"
    shared, pairs = shared_config(imgs, ov)
    return {
        "label": label, "M": M, "det": det, "c": c, "class": cls,
        "proj_order": proj_order(M), "matrix_order": matrix_order(M),
        "overlap": ov, "shared": shared, "pair_intersections": pairs,
        "distinct_images": len(set(imgs)), "img_key": frozenset(imgs),
        "image_deg_ok": True,
    }


def read_hist(path):
    sections = {}
    cur = None
    for line in path.read_text().splitlines():
        if line.startswith("histogram_"):
            cur = line.split(":")[0]
            sections[cur] = {}
        elif cur and line and not line.startswith("#"):
            a, b = line.split()
            sections[cur][int(a)] = int(b)
    return sections


def main():
    print("== 1. Fresh geometry from coordinates over F_7 ==")
    assert len(PTS) == 400 and len(LINES) == 400
    assert PC == PTS, "frame_data points differ from independently built points"
    assert all(tuple(sorted(L)) == tuple(LP[i]) for i, L in enumerate(LINES)), "lines differ"
    fix = json.loads((ROOT / "input/dual_q7_m2.json").read_text())
    assert fix["q"] == 7 and fix["m"] == 2 and fix["side"] == "line"
    sol = fix["solution"]
    assert len(sol) == 100 and sorted(sol) == Y0 and set(sol) == ISSET
    assert all(len(set(LP[i])) == 8 for i in range(400))
    assert all(dot(PC[LP[i][a]], PC[LP[i][b]]) == 0 for i in range(400)
               for a in range(8) for b in range(8))
    assert all(sum(p in LP[i] for i in range(400)) == 8 for p in range(400))
    assert all(sum(p in LP[i] for i in Y0) == 2 for p in range(400))
    print("PASS: 400 points, 400 isotropic lines (8 pts, point degree 8),")
    print("      Y0 = 100 lines from dual_q7_m2.json, every point on exactly 2 lines.")
    print("      frame_data.txt agrees exactly with fresh coordinate geometry.")

    print("\n== 2. Fixed frame P=(0,2,104,360), lines {0,7,16,329} in Y0 ==")
    fp = (0, 2, 104, 360)
    P = [[PC[fp[j]][i] for j in range(4)] for i in range(4)]
    assert det_mod(P) != 0
    for li, a, b in [(0, 0, 2), (7, 0, 104), (16, 2, 360), (329, 104, 360)]:
        assert li in ISSET and a in LP[li] and b in LP[li]
        assert dot(PC[a], PC[b]) == 0
        print(f"  line {li} in Y0 contains points {a},{b}: isotropic={dot(PC[a], PC[b]) == 0}")
    for i in range(4):
        for j in range(4):
            want_nz = (i, j) in [(0, 3), (1, 2), (3, 0), (2, 1)]
            assert (dot(PC[fp[i]], PC[fp[j]]) != 0) == want_nz
    print("PASS: P invertible, four frame sides are isotropic lines of Y0.")

    print("\n== 3. Prior canonical-slice best M (overlap 3) ==")
    toks = (ROOT / "logs/frame_min_overlap2_out_run1.txt").read_text().split()
    pos = toks.index("M:")
    prior_M = [[int(toks[pos + 1 + 4 * a + b]) for b in range(4)] for a in range(4)]
    r = check_matrix(prior_M, "prior_best_M")
    assert r["overlap"] == 3 and r["c"] == 1 and r["class"] == "PSp"
    assert r["proj_order"] == 4 and r["matrix_order"] == 8
    assert r["shared"] == [117, 137, 302]
    assert all(v == 0 for v in r["pair_intersections"].values())
    assert prior_M[1] == [3, 4, 6, 0]
    print("M3 =", prior_M)
    print(f"det={r['det']}, M^T J M = {r['c']} J ({r['class']}), "
          f"projective order={r['proj_order']}, matrix order={r['matrix_order']}")
    print(f"all 100 images isotropic; image is a 2-cover; overlap={r['overlap']}; "
          f"shared lines={r['shared']} (all three pairwise skew)")
    print("PASS: prior witness is genuine PSp overlap-3, but only canonical-slice minimum.")

    print("\n== 4. All overlap-2, overlap-3 and stabilizer elements from full GSp run ==")
    smallpath = ROOT / "output/gsp_orbit_histogram.txt.small"
    small = []
    for line in smallpath.read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        nums = list(map(int, line.split()))
        ov_decl, cls_decl, vals = nums[0], nums[1], nums[2:]
        assert len(vals) == 16
        M = [vals[4 * a:4 * a + 4] for a in range(4)]
        rr = check_matrix(M, f"small_ov{ov_decl}")
        assert rr["overlap"] == ov_decl
        assert rr["class"] is not None, "overlap element not in GSp"
        assert (1 if rr["class"] == "PSp" else 0) == cls_decl
        rr["decl_class"] = cls_decl
        small.append(rr)
    byov = defaultdict(list)
    for rr in small:
        byov[rr["overlap"]].append(rr)
    assert sorted(byov) == [2, 3, 4, 100]
    assert (len(byov[2]), len(byov[3]), len(byov[4]), len(byov[100])) == (32, 256, 1792, 16)
    for ov in (2, 3, 4):
        rs = byov[ov]
        if ov in (2, 3):
            assert all(rr["class"] == "PSp" for rr in rs)
        groups = defaultdict(list)
        for rr in rs:
            groups[rr["img_key"]].append(rr)
        assert len(groups) == {2: 2, 3: 16, 4: 112}[ov]
        assert all(len(v) == 16 for v in groups.values())
        cls_counts = Counter(rr["class"] for rr in rs)
        print(f"overlap {ov}: {len(rs)} GSp matrices, classes={dict(cls_counts)}, "
              f"all valid 2-covers; {len(groups)} distinct projective images, "
              f"each represented 16 times.")
        if ov == 4:
            assert cls_counts == {"PSp": 896, "outer_GSp": 896}
            intpairs = Counter(sum(1 for v in rr["pair_intersections"].values() if v) for rr in rs)
            print(f"  shared 4-line configurations by number of intersecting pairs: {dict(sorted(intpairs.items()))}")
        for gi, (key, grp) in enumerate(sorted(groups.items(), key=lambda kv: sorted(kv[0])), 1):
            rr = grp[0]
            assert all(g["shared"] == rr["shared"] for g in grp)
            allskew = all(v == 0 for v in rr["pair_intersections"].values())
            if ov in (2, 3):
                print(f"  image {gi}: shared lines={rr['shared']}, pairwise-all-skew={allskew}, "
                      f"representative M={rr['M']}, c={rr['c']}, proj_order={rr['proj_order']}, "
                      f"matrix_order={rr['matrix_order']}")
            elif gi == 1:
                print(f"  first image: shared lines={rr['shared']}, M={rr['M']}, "
                      f"c={rr['c']}, proj_order={rr['proj_order']}, matrix_order={rr['matrix_order']}")
            if ov == 2:
                assert allskew and len(rr["shared"]) == 2
        if ov == 4:
            outer_rep = next(g for g in rs if g["class"] == "outer_GSp")
            print(f"  outer overlap-4 representative: M={outer_rep['M']}, c={outer_rep['c']}, "
                  f"proj_order={outer_rep['proj_order']}, matrix_order={outer_rep['matrix_order']}, "
                  f"shared={outer_rep['shared']}")
        if ov == 3:
            assert all(all(v == 0 for v in g["pair_intersections"].values()) for g in rs)
            assert r["img_key"] in groups, "prior overlap-3 image not among full GSp overlap-3 images"
            print("  prior M3 image is one of these 16 images; all shared triples are pairwise skew.")
    print("PASS: all 32 overlap-2 witnesses independently verified; shared pairs are skew.")

    # Stabilizer H of order 16
    H = byov[100]
    assert all(rr["class"] == "PSp" for rr in H)
    assert all(rr["overlap"] == 100 for rr in H)
    hkeys = {proj_key(rr["M"]) for rr in H}
    assert len(hkeys) == 16 and IDENT in hkeys
    mats = {k: None for k in hkeys}
    for rr in H:
        mats[proj_key(rr["M"])] = rr["M"]
    for k1 in hkeys:
        for k2 in hkeys:
            prod = proj_key(matmul(mats[k1], mats[k2]))
            assert prod in hkeys, "stabilizer set not closed under multiplication"
    ident_rr = next(rr for rr in H if proj_key(rr["M"]) == IDENT)
    for k in hkeys:
        inv = proj_key(matmul(mats[k], mats[IDENT]))
        _ = inv
        cur = [row[:] for row in mats[k]]
        while proj_key(cur) != IDENT:
            cur = matmul(cur, mats[k])
        assert proj_key(cur) in hkeys
    orders = Counter(rr["proj_order"] for rr in H)
    print(f"stabilizer H = {{M in GSp: M(Y0)=Y0}}: |H|={len(H)}, all PSp, closed under multiplication;")
    print(f"  projective orders in H: {dict(sorted(orders.items()))}; "
          f"contains identity={IDENT in hkeys}")
    print("PASS: |Stab_GSp(Y0)|=16 (not 1); every stabilizer element verified to map Y0 onto itself.")

    print("\n== 5. Full GSp histogram and group-order checks ==")
    hist = read_hist(ROOT / "output/gsp_orbit_histogram.txt")
    hall = hist["histogram_all"]
    hpsp = hist["histogram_PSp"]
    hout = hist["histogram_outer_GSp"]
    sp_order = q ** 4 * (q ** 2 - 1) * (q ** 4 - 1)
    psp_order = sp_order // 2
    gsp_pgl_order = sp_order
    assert sp_order == 276_595_200 and psp_order == 138_297_600
    assert sp_order == 276_595_200
    for h in (hall, hpsp, hout):
        assert sum(h.values()) > 0
        assert sum(h.values()) % 16 == 0
        assert all(v % 16 == 0 for v in h.values())
    assert sum(hall.values()) == gsp_pgl_order == 7_683_200 * 36
    assert sum(hpsp.values()) == psp_order
    assert sum(hout.values()) == gsp_pgl_order - psp_order == psp_order
    assert all(hpsp.get(k, 0) + hout.get(k, 0) == hall.get(k, 0)
               for k in set(hall) | set(hpsp) | set(hout))
    assert min(hall) == 2 and hall.get(0, 0) == 0 and hall.get(1, 0) == 0
    assert min(hpsp) == 2 and min(hout) == 4
    assert hall[2] == 32 and hall[3] == 256 and hall[100] == 16
    assert hout.get(2, 0) == 0 and hout.get(3, 0) == 0
    tot = sum(hall.values())
    mean = sum(k * v for k, v in hall.items()) / tot
    mean_psp = sum(k * v for k, v in hpsp.items()) / sum(hpsp.values())
    mean_out = sum(k * v for k, v in hout.items()) / sum(hout.values())
    assert mean == 25.0 and mean_psp == 25.0 and mean_out == 25.0
    print(f"|GSp(4,7) image|=|Sp(4,7)|={gsp_pgl_order:,}; |PSp(4,7)|={psp_order:,}; "
          f"frames*|K|=7,683,200*36={7_683_200*36:,}")
    print(f"sum(all)={sum(hall.values()):,}; sum(PSp)={sum(hpsp.values()):,}; "
          f"sum(outer)={sum(hout.values()):,}")
    print(f"all counts divisible by 16: YES; PSp+outer partition equals all: YES")
    print(f"minimum overlap: all={min(hall)}, PSp={min(hpsp)}, outer={min(hout)}; "
          f"counts at min: all[{min(hall)}]={hall[min(hall)]}, "
          f"PSp[{min(hpsp)}]={hpsp[min(hpsp)]}, outer[{min(hout)}]={hout[min(hout)]}")
    print(f"means: all={mean}, PSp={mean_psp}, outer={mean_out} (all exactly 25)")
    print(f"overlap-100 count={hall[100]} = |Stab|; distinct GSp images=|GSp|/16="
          f"{gsp_pgl_order // 16:,}; PSp orbit={psp_order // 16:,}; outer orbit={psp_order // 16:,}")
    print("PASS: histogram totals = group orders, partition, mean 25, divisibility 16.")

    print("\nALL INDEPENDENT CHECKS PASSED")


if __name__ == "__main__":
    main()
