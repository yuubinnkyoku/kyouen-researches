#!/usr/bin/env python3
"""Round25 / task-115: independent audit of Aut_geom(Y0), its orbits, and
the action on defect sets / tracked E16, E24 seeds.

Reads only tracked inputs (frame_data.txt, tracked_hints.json) and the fresh
histogram reproduction gsp_hist_repro.txt.small produced by the tracked
gsp_orbit_hist.c compiled/run into this scratch directory.

Writes stab_results.json.  Pure Python (no project imports).
"""
import json, sys, time
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FRAME = ROOT / "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt"
SMALL = HERE / "gsp_hist_repro.txt.small"
TRACKED_HINTS = ROOT / "research/experiments/w37-y0-global-round23-20261227/tracked_hints.json"
q = 7
J = [[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]]
SQUARES = {1, 2, 4}


def norm_point(v, q=7):
    """Normalize nonzero vector: first nonzero coordinate -> 1 (frame convention)."""
    v = [x % q for x in v]
    for x in v:
        if x:
            inv = pow(x, -1, q)
            return tuple(y * inv % q for y in v)
    raise ValueError("zero vector")


def matmul(A, B, q=7):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % q for j in range(4)] for i in range(4)]


def transpose(A):
    return [[A[j][i] for j in range(4)] for i in range(4)]


def proj_key(A, q=7):
    A = [[x % q for x in row] for row in A]
    for r in A:
        for x in r:
            if x:
                inv = pow(x, -1, q)
                return tuple(tuple(y * inv % q for y in row) for row in A)
    raise ValueError("zero matrix")


def matvec(A, v, q=7):
    return tuple(sum(A[r][k] * v[k] for k in range(4)) % q for r in range(4))


def compose(p, r):
    """permutation product p o r: i -> p[r[i]]."""
    return tuple(p[r[i]] for i in range(len(r)))


def perm_order(p):
    ident = tuple(range(len(p)))
    cur = tuple(p)
    k = 1
    while cur != ident:
        cur = compose(p, cur)
        k += 1
    return k


def powers(p):
    ident = tuple(range(len(p)))
    cur = ident
    out = []
    while True:
        out.append(cur)
        cur = compose(p, cur)
        if cur == ident:
            break
    return out


def orbit_partition(perms, n):
    seen = set()
    orbits = []
    for a in range(n):
        if a in seen:
            continue
        orb = sorted({p[a] for p in perms})
        seen.update(orb)
        orbits.append(orb)
    return orbits


def main():
    t0 = time.time()
    raw = FRAME.read_text().splitlines()
    assert list(map(int, raw[0].split())) == [400, 400, 100]
    pts = [tuple(map(int, raw[1 + i].split())) for i in range(400)]
    assert len(set(pts)) == 400
    assert all(norm_point(p) == p for p in pts), "point normalization assumption"
    pidx = {p: i for i, p in enumerate(pts)}
    lines = [tuple(map(int, raw[401 + i].split())) for i in range(400)]
    assert all(len(L) == 8 and len(set(L)) == 8 for L in lines)
    lineset = {frozenset(L): i for i, L in enumerate(lines)}
    assert len(lineset) == 400
    y0 = sorted(set(map(int, raw[801].split())))
    assert len(y0) == 100
    y0set = set(y0)
    free = [i for i in range(400) if i not in y0set]
    assert len(free) == 300
    loc = {L: i for i, L in enumerate(free)}
    inc_all = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L:
            inc_all[p].append(li)
    assert all(len(a) == 8 for a in inc_all)
    # mandatory tracked consistency: Y0 is a 2-cover
    yload = [0] * 400
    for li in y0:
        for p in lines[li]:
            yload[p] += 1
    assert set(yload) == {2}

    # parse freshly reproduced small histogram file
    mats = []
    for line in SMALL.read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        nums = list(map(int, line.split()))
        assert len(nums) == 2 + 16
        if nums[0] != 100:
            continue
        vals = nums[2:]
        mats.append([[vals[4 * a + b] % q for b in range(4)] for a in range(4)])
    assert len(mats) == 16, len(mats)

    # check matrices, build actions
    def det7(A):
        M = [[x % 7 for x in row] for row in A]
        det = 1
        for c in range(4):
            piv = next((r for r in range(c, 4) if M[r][c] % 7), None)
            if piv is None:
                return 0
            if piv != c:
                M[c], M[piv] = M[piv], M[c]
                det = -det
            det = det * M[c][c] % 7
            inv = pow(M[c][c], -1, 7)
            for r in range(c + 1, 4):
                f = M[r][c] * inv % 7
                if f:
                    for k in range(c, 4):
                        M[r][k] = (M[r][k] - f * M[c][k]) % 7
        return det % 7

    ident = tuple(range(400))
    point_perms = []
    line_perms = []
    free_perms = []
    y0_perms = []
    info_mat = []
    for mi, M in enumerate(mats):
        d = det7(M)
        assert d != 0, ("singular", mi)
        # direct geometric action: projective points then isotropic lines
        pp = []
        for p in pts:
            img = pidx.get(norm_point(matvec(M, p)))
            assert img is not None, ("point not mapped into frame", mi, p)
            pp.append(img)
        assert len(set(pp)) == 400
        lp = []
        for L in lines:
            imgL = frozenset(pp[p] for p in L)
            li = lineset.get(imgL)
            assert li is not None, ("line not mapped to isotropic line", mi)
            lp.append(li)
        assert len(set(lp)) == 400
        assert frozenset(lp[L] for L in y0) == frozenset(y0), ("not Y0 stabilizer", mi)
        # GSp condition M^T J M = c J
        G = matmul(matmul(transpose(M), J), M)
        c = G[0][2] % 7
        assert c != 0
        assert all(G[i][j] % 7 == c * J[i][j] % 7 for i in range(4) for j in range(4)), ("not GSp", mi)
        fp = tuple(loc[lp[L]] for L in free)
        assert sorted(fp) == list(range(300))
        yp = tuple(lp[L] for L in y0)  # positions within sorted y0
        assert sorted(yp) == y0
        point_perms.append(tuple(pp))
        line_perms.append(tuple(lp))
        free_perms.append(fp)
        y0_perms.append(yp)
        info_mat.append({"idx": mi, "proj_key": proj_key(M), "matrix": M, "c": c,
                         "in_PSp": c in SQUARES, "det": d,
                         "order": perm_order(tuple(pp))})

    # distinct projective matrices, closure in matrix projective space
    keys = [proj_key(M) for M in mats]
    assert len(set(keys)) == 16
    kset = set(keys)
    for A in mats:
        for B in mats:
            assert proj_key(matmul(A, B)) in kset
    # closure of permutations (points, all lines, free lines)
    P = set(point_perms); Lset = set(line_perms); Fset = set(free_perms)
    assert len(P) == len(Lset) == len(Fset) == 16
    assert ident in P
    for a in point_perms:
        for b in point_perms:
            assert compose(a, b) in P
    for a in line_perms:
        for b in line_perms:
            assert compose(a, b) in Lset
    for a in free_perms:
        for b in free_perms:
            assert compose(a, b) in Fset
    # identity index per action
    eid_pt = [i for i, p in enumerate(point_perms) if p == ident]
    assert len(eid_pt) == 1
    eid_line = [i for i, p in enumerate(line_perms) if p == tuple(range(400))]
    assert eid_line == eid_pt
    eid_free = [i for i, p in enumerate(free_perms) if p == tuple(range(300))]
    assert eid_free == eid_pt
    eid = eid_pt[0]

    # element orders in each faithful action; should agree
    orders_pt = [perm_order(p) for p in point_perms]
    orders_line = [perm_order(p) for p in line_perms]
    orders_free = [perm_order(p) for p in free_perms]
    assert orders_pt == orders_line == orders_free, (orders_pt, orders_line, orders_free)
    order_hist = Counter(orders_pt)

    # abstract structure: find r order8 and s involution with s r s = r^-1
    ident_free = tuple(range(300))
    r_idx = next(i for i, o in enumerate(orders_free) if o == 8)
    r = free_perms[r_idx]
    rinv = tuple(powers(r)[7])  # r^-1 = r^7
    found_struct = None
    for sidx in range(16):
        if orders_free[sidx] != 2:
            continue
        s = free_perms[sidx]
        conj = compose(compose(s, r), s)
        if conj == rinv:
            gen = {ident_free}
            frontier = [ident_free]
            gens = [r, s]
            # BFS closure computing words with r, s
            while frontier:
                nxt = []
                for w in frontier:
                    for g in gens:
                        wg = compose(g, w)
                        if wg not in gen:
                            gen.add(wg)
                            nxt.append(wg)
                frontier = nxt
            if len(gen) == 16:
                found_struct = {"r_idx": r_idx, "s_idx": sidx,
                                "r_order": 8, "s_order": 2,
                                "srs_equals_r_inv": True,
                                "r_power_orders": [perm_order(p) for p in powers(r)],
                                "generated_closure_size": len(gen),
                                "presentation": "D16 = <r,s | r^8=s^2=1, s r s = r^-1>"}
                break
    assert found_struct is not None

    # orbits on points and lines
    pt_orbits = orbit_partition(point_perms, 400)
    line_orbits = orbit_partition(line_perms, 400)
    free_orbits = orbit_partition(free_perms, 300)
    y0_orbits = []
    seen = set()
    for li in y0:
        if li in seen:
            continue
        orb = sorted({lp[li] for lp in line_perms})
        seen.update(orb)
        y0_orbits.append(orb)
    assert len(pt_orbits) == 25 and all(len(o) == 16 for o in pt_orbits)
    assert Counter(len(o) for o in free_orbits) == {16: 16, 8: 5, 4: 1}
    assert sum(len(o) for o in y0_orbits) == 100

    # orbit labels
    pt_oid = {p: i for i, o in enumerate(pt_orbits) for p in o}
    line_oid = {L: i for i, o in enumerate(line_orbits) for L in o}
    free_oid = {L: i for i, o in enumerate(free_orbits) for L in o}

    def line_stab(L):
        """stabilizer of the individual line L under H on all 400 lines."""
        return [hi for hi in range(16) if line_perms[hi][L] == L]

    # detail for special lines
    special_lines = {}
    for L in [103, 117, 137, 302, 146, 0, 7, 329]:
        orb = next(o for o in line_orbits if L in o)
        stab = line_stab(L)
        iny0 = L in y0set
        entry = {"line_orig": L, "in_Y0": iny0,
                 "which_set": ("Y0" if iny0 else "free") + f"[local {loc[L] if not iny0 else '-'}]",
                 "orbit_id_all_lines": line_oid[L],
                 "orbit_size": len(orb), "orbit_members": orb,
                 "stab_order": len(stab), "stab_H_indices": stab,
                 "stab_element_orders": sorted(Counter(orders_pt[i] for i in stab).items())}
        if not iny0:
            entry["orbit_id_free"] = free_oid[L]
        special_lines[str(L)] = entry

    # orbit of Y0 lines 103 and 117 individually under H
    orbit103 = next(o for o in line_orbits if 103 in o)
    orbit117 = next(o for o in line_orbits if 117 in o)

    # defect point set D = points of original Y0 lines 103 and 117
    D = sorted(set(lines[103]) | set(lines[117]))
    assert len(D) == 16, len(D)  # the two Y0 lines are skew
    Dset = set(D)
    D_invariant = all({p[x] for x in Dset} == Dset for p in point_perms)
    D_orbs_global = sorted({pt_oid[p] for p in D})
    D_orbits_pts = []
    seenD = set()
    for a in D:
        if a in seenD:
            continue
        od = sorted({p[a] for p in point_perms})
        seenD.update(od)
        D_orbits_pts.append(od)
    assert sorted(x for o in D_orbits_pts for x in o) == D
    # load orientations on D for E16 masks computed later

    # ---------- masks ----------
    hints = json.loads(TRACKED_HINTS.read_text())

    def hex_to_orig(h):
        assert len(h) == 100
        v = int(h, 16)
        chosen = [i for i in range(400) if (v >> i) & 1]
        assert len(chosen) == 100
        return chosen

    def orig_to_hex(chosen):
        v = 0
        for L in chosen:
            v |= 1 << L
        return format(v, "0100x")

    def eval_orig(chosen):
        assert len(set(chosen)) == 100
        load = [0] * 400
        for L in chosen:
            for p in lines[L]:
                load[p] += 1
        E = sum((x - 2) ** 2 for x in load)
        I = sum(x * (x - 1) // 2 for x in load)
        return {"load": load, "E": E, "I": I, "hist": dict(sorted(Counter(load).items())),
                "low": [p for p in range(400) if load[p] == 1],
                "high": [p for p in range(400) if load[p] == 3],
                "other": [p for p in range(400) if load[p] not in (1, 2, 3)]}

    def image_mask(chosen, hi):
        lp = line_perms[hi]
        return sorted(lp[L] for L in chosen)

    # E16 seeds: orbits, stabilizers, action on D
    e16_hex = list(hints["e16"])
    assert len(e16_hex) == 4
    e16_recs = []
    for h in e16_hex:
        ch = hex_to_orig(h)
        assert not (set(ch) & y0set)
        r = eval_orig(ch)
        assert r["E"] == 16 and r["I"] == 408 and r["hist"] == {1: 8, 2: 384, 3: 8}
        assert orig_to_hex(ch) == h
        rec = {k: v for k, v in r.items() if k != "load"}
        rec["hex"] = h
        rec["chosen_orig"] = ch
        rec["low_in_D"] = set(r["low"]) <= Dset
        rec["high_in_D"] = set(r["high"]) <= Dset
        rec["low_equals_line103_points"] = sorted(r["low"]) == sorted(lines[103])
        rec["low_equals_line117_points"] = sorted(r["low"]) == sorted(lines[117])
        rec["low_high_union_equals_D"] = sorted(r["low"] + r["high"]) == D
        rec["D_loads"] = {str(p): r["load"][p] for p in D}
        # orientation: which Y0 line carries low points
        rec["low_orientation"] = ("103_low" if rec["low_equals_line103_points"] else
                                  "117_low" if rec["low_equals_line117_points"] else "other")
        e16_recs.append(rec)
    e16_tracked_by_hex = {rec["hex"]: i for i, rec in enumerate(e16_recs)}
    all_e16 = {}
    # all H-images of each E16 seed (energy is H-invariant, so every image is E16)
    for i, rec in enumerate(e16_recs):
        ch = rec["chosen_orig"]
        imgs = []
        for hi in range(16):
            im = image_mask(ch, hi)
            hh = orig_to_hex(im)
            if hh not in all_e16:
                rr = eval_orig(im)
                assert rr["E"] == 16 and rr["I"] == 408 and rr["hist"] == {1: 8, 2: 384, 3: 8}, (i, hi, rr["hist"], rr["E"])
                all_e16[hh] = {"hex": hh, "E": rr["E"], "I": rr["I"],
                               "hist": {str(k): v for k, v in rr["hist"].items()},
                               "low": rr["low"], "high": rr["high"], "chosen_orig": im,
                               "tracked_idx": e16_tracked_by_hex.get(hh),
                               "low_in_D": set(rr["low"]) <= Dset,
                               "high_in_D": set(rr["high"]) <= Dset,
                               "low_points_line103": sorted(rr["low"]) == sorted(lines[103]),
                               "low_points_line117": sorted(rr["low"]) == sorted(lines[117])}
            imgs.append(hh)
        orb = sorted(set(imgs))
        stab = [hi for hi in range(16) if imgs[hi] == rec["hex"]]
        rec["image_hex_per_H_element"] = imgs
        rec["orbit_hexes"] = orb
        rec["orbit_size"] = len(orb)
        rec["stab_order"] = len(stab)
        rec["stab_H_indices"] = stab
        rec["stab_element_orders"] = sorted(Counter(orders_pt[hi] for hi in stab).items())
        rec["stab_moved_point_counts"] = [sum(1 for p in range(400) if point_perms[hi][p] != p) for hi in stab]
    # partition of the four tracked seeds under H (orbits are sets of hexes)
    e16_orbits = []
    orbkeys = set()
    for i in range(4):
        key = frozenset(e16_recs[i]["orbit_hexes"])
        if key in orbkeys:
            continue
        orbkeys.add(key)
        e16_orbits.append(sorted(key))
    e16_orbit_sizes = sorted(len(o) for o in e16_orbits)
    e16_new = [all_e16[h] for h in sorted(all_e16) if h not in e16_tracked_by_hex]
    # how H acts on D load pattern for the seeds
    e16_D_actions = []
    line103pts, line117pts = sorted(lines[103]), sorted(lines[117])
    for i, rec in enumerate(e16_recs):
        low = set(rec["low"]); high = set(rec["high"])
        rows = []
        for hi in range(16):
            imlow = sorted(point_perms[hi][p] for p in low)
            imhigh = sorted(point_perms[hi][p] for p in high)
            rows.append({"hi": hi, "element_order": orders_pt[hi],
                         "image_low": imlow, "image_high": imhigh,
                         "image_low_in_D": set(imlow) <= Dset,
                         "image_high_in_D": set(imhigh) <= Dset,
                         "image_low_is_line103_points": imlow == line103pts,
                         "image_low_is_line117_points": imlow == line117pts,
                         "image_hex": rec["image_hex_per_H_element"][hi],
                         "stabilizes_seed": rec["image_hex_per_H_element"][hi] == rec["hex"]})
        e16_D_actions.append({"seed_idx": i, "orientation": rec["low_orientation"], "rows": rows})

    # E24 tracked seeds
    e24_hex = list(hints["e24"])
    assert len(e24_hex) == 3
    e24_out = []
    all_e24_images = {}
    new_e24 = []
    for i, h in enumerate(e24_hex):
        ch = hex_to_orig(h)
        assert not (set(ch) & y0set)
        r = eval_orig(ch)
        assert r["hist"] == {1: 12, 2: 376, 3: 12} and r["E"] == 24, r["hist"]
        assert orig_to_hex(ch) == h
        imgs = []
        for hi in range(16):
            im = image_mask(ch, hi)
            imghex = orig_to_hex(im)
            rr = eval_orig(im)
            assert rr["E"] == 24 and rr["hist"] == {1: 12, 2: 376, 3: 12}
            imgs.append(imghex)
            if imghex not in all_e24_images:
                all_e24_images[imghex] = {"hex": imghex, "E": rr["E"], "I": rr["I"],
                                           "hist": {str(k): v for k, v in rr["hist"].items()},
                                           "low": rr["low"], "high": rr["high"],
                                           "low_in_D": set(rr["low"]) <= Dset,
                                           "high_in_D": set(rr["high"]) <= Dset}
        orb = sorted(set(imgs))
        stab = [hi for hi in range(16) if imgs[hi] == h]
        e24_out.append({"seed_idx": i, "hex": h, "E": r["E"], "hist": {str(k): v for k, v in r["hist"].items()},
                        "low": r["low"], "high": r["high"],
                        "low_in_D": set(r["low"]) <= Dset, "high_in_D": set(r["high"]) <= Dset,
                        "orbit_size": len(orb), "orbit_hexes": orb,
                        "stab_order": len(stab),
                        "stab_element_orders": sorted(Counter(orders_pt[hi] for hi in stab).items())})
    tracked_e24_set = set(e24_hex)
    new_e24 = [all_e24_images[h] for h in sorted(all_e24_images) if h not in tracked_e24_set]
    # also: are any E16 seeds fixed by all H (invariant)?  none expected
    e16_invariant = [i for i, rec in enumerate(e16_recs) if rec["stab_order"] == 16]

    # point-orbit table: which Y0 lines cover it?  Each point lies on 2 Y0 lines.
    # For each point orbit, record the multiset/stabilizer incidence to Y0 line orbits.
    pt_orbit_table = []
    for oi, orb in enumerate(pt_orbits):
        # count Y0 lines through orbit points, grouped by line orbit id
        cnt = Counter()
        for p in orb:
            for L in inc_all[p]:
                if L in y0set:
                    cnt[line_oid[L]] += 1
        pt_orbit_table.append({"orbit_id": oi, "size": len(orb), "members": orb,
                               "Y0_line_orbit_ids": sorted(cnt.items())})
    # line orbit table
    line_orbit_table = []
    for oi, orb in enumerate(line_orbits):
        line_orbit_table.append({"orbit_id": oi, "size": len(orb), "members": orb,
                                 "kind": "Y0" if orb[0] in y0set else "free",
                                 "orbit_stabilizer_free_action_order": 16 // len(orb),
                                 "representative_line_stabilizer_order": len(line_stab(orb[0])),
                                 "image_of_member0_under_H": [line_perms[hi][orb[0]] for hi in range(16)]})

    # random sanity checks of group action: composition of perms corresponds to matrices
    import random
    rng = random.Random(115)
    for _ in range(200):
        a, b = rng.randrange(16), rng.randrange(16)
        c = compose(point_perms[a], point_perms[b])
        k = proj_key(matmul(mats[a], mats[b]))
        j = next(idx for idx in range(16) if keys[idx] == k)
        assert point_perms[j] == c
        assert line_perms[j] == compose(line_perms[a], line_perms[b])
        assert free_perms[j] == compose(free_perms[a], free_perms[b])

    out = {
        "task": "task-115", "round": 25,
        "inputs": {"frame_data": str(FRAME.relative_to(ROOT)), "small_hist": "scratch/y0-orbits-round25/gsp_hist_repro.txt.small"},
        "geometry": {"points": 400, "all_lines": 400, "y0": 100, "free": 300,
                     "y0_loads_hist": {str(k): v for k, v in Counter(yload).items()},
                     "each_point_on_8_lines": True, "each_point_on_2_Y0_lines": True},
        "group": {
            "order": 16,
            "exhaustive_PGSp_order": 276595200,
            "overlap100_matrix_count_in_exhaustive_hist": 16,
            "full_stab_order_from_orbit_stabilizer": 276595200 // 16,
            "orbit_size_of_Y0_under_PGSp": 276595200 // 16,
            "all_16_in_PSp": all(m["in_PSp"] for m in info_mat),
            "multiplier_c_counts": dict(sorted(Counter(m["c"] for m in info_mat).items())),
            "projective_order_hist": {str(k): v for k, v in sorted(order_hist.items())},
            "abstract_structure_D16": found_struct,
            "matrices": info_mat,
            "point_perms": point_perms,
            "line_perms_all400": line_perms,
            "free_perms": free_perms,
            "identity_index": eid,
        },
        "point_orbits": {"count": len(pt_orbits), "size_hist": {str(k): v for k, v in sorted(Counter(len(o) for o in pt_orbits).items())},
                         "all_size16_semiregular": True, "orbits": pt_orbit_table},
        "line_orbits_all400": {"count": len(line_orbits), "size_hist": {str(k): v for k, v in sorted(Counter(len(o) for o in line_orbits).items())},
                               "orbits": line_orbit_table},
        "Y0_line_orbits": {"count": len(y0_orbits), "size_hist": {str(k): v for k, v in sorted(Counter(len(o) for o in y0_orbits).items())},
                           "orbits": y0_orbits},
        "free_line_orbits": {"count": len(free_orbits), "size_hist": {str(k): v for k, v in sorted(Counter(len(o) for o in free_orbits).items())},
                             "orbits": free_orbits},
        "special_lines": special_lines,
        "lines_103_117": {"orbit103_is_orbit117": orbit103 == orbit117,
                          "orbit103_size": len(orbit103), "orbit117_size": len(orbit117),
                          "orbit103_members": orbit103, "orbit117_members": orbit117},
        "defect_D": {"definition": "16 points on orig Y0 lines 103 and117",
                     "D": D, "size": len(D), "H_invariant": D_invariant,
                     "point_orbit_ids_touched": D_orbs_global,
                     "orbit_sizes_on_D": sorted(len(o) for o in D_orbits_pts),
                     "orbits_on_D": D_orbits_pts,
                     "low_points_line103": sorted(lines[103]), "low_points_line117": sorted(lines[117])},
        "E16": {"tracked_count": 4, "seeds": e16_recs, "orbits_under_H": e16_orbits,
                "orbit_size_hist": {str(k): v for k, v in sorted(Counter(e16_orbit_sizes).items())},
                "any_H_invariant": e16_invariant,
                "distinct_H_images_total": len(all_e16),
                "new_E16_images_outside_tracked4_count": len(e16_new),
                "new_E16_images_outside_tracked4": e16_new,
                "all_images": all_e16,
                "D_actions": e16_D_actions},
        "E24": {"tracked_count": 3, "seeds": e24_out,
                "distinct_H_images_total": len(all_e24_images),
                "tracked_three_in_one_orbit": len(set(tuple(x["orbit_hexes"]) for x in e24_out)) == 1,
                "new_E24_images_outside_tracked3_count": len(new_e24),
                "new_E24_images_outside_tracked3": new_e24},
        "elapsed_s": round(time.time() - t0, 3),
    }
    (HERE / "stab_results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print("stab analysis OK elapsed %.2fs" % (time.time() - t0))
    print("group order", 16, "orders", dict(sorted(order_hist.items())), "D16:", found_struct["presentation"], "r_idx", found_struct["r_idx"], "s_idx", found_struct["s_idx"])
    print("point orbits", len(pt_orbits), Counter(len(o) for o in pt_orbits))
    print("all-line orbits", len(line_orbits), dict(sorted(Counter(len(o) for o in line_orbits).items())))
    print("Y0 line orbits", len(y0_orbits), dict(sorted(Counter(len(o) for o in y0_orbits).items())), y0_orbits)
    print("free orbits", len(free_orbits), dict(sorted(Counter(len(o) for o in free_orbits).items())))
    for L in [103, 117, 137, 302]:
        e = special_lines[str(L)]
        print("line", L, "inY0", e["in_Y0"], "orbit_id", e["orbit_id_all_lines"], "size", e["orbit_size"], "stab", e["stab_order"], e["stab_element_orders"])
    print("103/117 same orbit:", orbit103 == orbit117, "orbit size", len(orbit103), "members", orbit103)
    print("D invariant:", D_invariant, "orbits on D sizes", sorted(len(o) for o in D_orbits_pts), "orbit ids", D_orbs_global)
    print("E16 tracked4 orbits:", [len(o) for o in e16_orbits], "orbit size hist", dict(sorted(Counter(e16_orbit_sizes).items())), "distinct H images", len(all_e16), "new outside tracked4", len(e16_new))
    for rec in e16_recs:
        print("  E16 tracked", e16_tracked_by_hex[rec["hex"]], rec["low_orientation"], "orbit_size", rec["orbit_size"], "stab", rec["stab_order"], rec["stab_element_orders"], "stab idx", rec["stab_H_indices"])
    for h in sorted(all_e16):
        a = all_e16[h]
        print("   image tracked_idx", a["tracked_idx"], "low_in_D", a["low_in_D"], "high_in_D", a["high_in_D"], "low103", a["low_points_line103"], "low117", a["low_points_line117"], "low", a["low"][:3], "hex", h[:16] + "...")
    print("E16 D actions summary: for each seed/element, image low in D count", [sum(1 for r in x["rows"] if r["image_low_in_D"]) for x in e16_D_actions])
    print("E24 images total", len(all_e24_images), "new outside tracked3", len(new_e24))
    for x in e24_out:
        print("  E24", x["seed_idx"], "orbit size", x["orbit_size"], "stab", x["stab_order"], x["stab_element_orders"], "low_in_D", x["low_in_D"], "high_in_D", x["high_in_D"])
    print("files: stab_results.json", (HERE / "stab_results.json").stat().st_size, "bytes")


if __name__ == "__main__":
    main()
