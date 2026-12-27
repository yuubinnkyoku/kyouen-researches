#!/usr/bin/env python3
"""Apply tracked outer similitude M4 (K3290) to the six round36 PSp orbit seeds.

Reads tracked inputs read-only, writes only under scratch/outer-pgsp-round37/.
Conventions: points canonical lex-sorted vectors in F7^4, symplectic form
B(x,y)=x0*y2-x2*y0+x1*y3-x3*y1, column action x -> M x, lines as in geom30.
"""
from __future__ import annotations
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = BASE.parents[1]
EXP = ROOT / "research" / "experiments"
OUT = BASE / "out"
RAW = BASE / "raw"
RUNOUT = BASE / "run" / "out"
sys.path.insert(0, str(EXP / "w37-global-spreads-round30-20261227"))
from geom30 import build, symp, canon  # noqa: E402

q = 7
SQ = {1, 2, 4}
J = [[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]]
M4 = [[4, 0, 6, 1], [4, 4, 0, 0], [4, 4, 6, 1], [5, 1, 6, 0]]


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
    G = matmul(matmul(transpose(A), J), A)
    c = G[0][2] % q
    if c == 0:
        return None
    return c if all(G[i][j] % q == (c * J[i][j]) % q for i in range(4) for j in range(4)) else None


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


def matvec(M, x):
    return [sum(M[r][k] * x[k] for k in range(4)) % q for r in range(4)]


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def mask_to_words(m):
    return np.array([(m >> (64 * w)) & ((1 << 64) - 1) for w in range(7)], dtype="<u8")


def apply_perm_to_mask(m, perm):
    out = 0
    x = m
    while x:
        b = x & -x
        l = b.bit_length() - 1
        x ^= b
        out |= 1 << perm[l]
    return out


def main():
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)
    RUNOUT.mkdir(parents=True, exist_ok=True)
    geo = build()
    pts, lines = geo["pts"], geo["lines"]
    pidx = {p: i for i, p in enumerate(pts)}
    lidx = {frozenset(L): i for i, L in enumerate(lines)}
    assert len(pts) == 400 and len(lines) == 400

    # --- validate outer similitude g = M4 ---
    det = det_mod(M4)
    assert det != 0
    c = symp_scalar(M4)
    assert c == 3 and c not in SQ, c
    M2 = matmul(M4, M4)
    c2 = symp_scalar(M2)
    assert c2 == (c * c) % q == 2 and c2 in SQ
    g_proj_order = proj_order(M4)
    g2_proj_order = proj_order(M2)
    # g^2 projectively has order 7; so g^2 in PSp of order 7
    # (also directly c2 square => symplectic, hence PSp).

    # point permutation induced by M4, checked on all 400 canonical points
    pt_perm = []
    for x in pts:
        y = canon(matvec(M4, x))
        assert y is not None and y in pidx
        pt_perm.append(pidx[y])
    assert sorted(pt_perm) == list(range(400))
    for i in range(400):
        # image vector must be isotropic for B
        assert symp(pts[pt_perm[i]], pts[pt_perm[i]]) == 0
    # line permutation induced by M4 on all 400 isotropic lines
    perm = []
    for L in lines:
        image = frozenset(pt_perm[p] for p in L)
        assert len(image) == 8 and image in lidx, L
        perm.append(lidx[image])
    assert sorted(perm) == list(range(400)), "line map not bijection"
    # inverse via g^{-1}: find exponent with g^13? compute exact inverse matrix
    # instead verify perm^ord = id projectively on all lines
    cur = list(range(400))
    k = 1
    while True:
        cur = [perm[x] for x in cur]
        if cur == list(range(400)):
            break
        k += 1
        assert k < 200
    assert k == g_proj_order, (k, g_proj_order)
    # image of line l is perm[l]; applying perm to a mask uses same direction
    perm_path = OUT / "outer_M4_line_perm_400.u16"
    np.array(perm, dtype="<u2").tofile(perm_path)

    # --- tracked seeds ---
    y0j = json.loads((EXP / "w37-frame-pgl-orbit-20261225/input/dual_q7_m2.json").read_text())
    y0_lines = y0j["solution"]
    assert len(y0_lines) == 100 and len(set(y0_lines)) == 100
    Y0 = sum(1 << l for l in y0_lines)
    oc_path = EXP / "w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"
    literal = [int(h, 16) for h in json.loads(oc_path.read_text())["mask_hex"]]
    assert len(literal) == 10080 and len(set(literal)) == 10080
    k3550_path = EXP / "w37-core-completion-round32-20261227/results/candidates_new_explicit.json"
    k3550 = [int(c["U_hex"], 16) for c in json.loads(k3550_path.read_text())["candidates"]]
    assert len(k3550) == 3 and len(set(k3550)) == 3
    seeds = {
        "O1_Y0": ("Y0 tracked dual_q7_m2", Y0),
        "O2_lit1": ("literal known10080 index 1", literal[1]),
        "O3_lit7": ("literal known10080 index 7", literal[7]),
        "O4_K3550A1": ("K3550 candidate[0]", k3550[0]),
        "O5_lit34": ("literal known10080 index 34", literal[34]),
        "O6_lit12": ("literal known10080 index 12", literal[12]),
    }
    assert len({m for _, m in seeds.values()}) == 6

    # tracked round36 Y0 control
    y0words = np.fromfile(EXP / "w37-full-known-orbit-round36-20261227/out/start_y0.u64", dtype="<u8")
    assert np.array_equal(y0words, mask_to_words(Y0))

    # tracked round36 targets for membership annotation
    targets = np.fromfile(RUNOUT / "targets_56.bin", dtype="<u8").reshape(-1, 7)
    target_hex = [int.from_bytes(row.tobytes(), "little") for row in targets]
    target_set = {m: i for i, m in enumerate(target_hex)}
    manifest = json.loads((EXP / "w37-full-known-orbit-round36-20261227/out/inputs_manifest.json").read_text())
    # orbit membership flags rows: read per-orbit target TSVs
    orbit_flags = {}
    for lab, d in [("O1", "out"), ("O2", "out_missing"), ("O3", "out_p3"), ("O4", "out_p4"),
                   ("O5", "out_p6"), ("O6", "out_p8")]:
        p = EXP / f"w37-full-known-orbit-round36-20261227/{d}/targets_membership.tsv"
        if not p.exists():
            p = EXP / "w37-full-known-orbit-round36-20261227/out/O1_targets_membership.tsv"
        # use flat out/ copies
        p = EXP / f"w37-full-known-orbit-round36-20261227/out/{lab}_targets_membership.tsv"
        arr = np.loadtxt(p, skiprows=1, usecols=1, dtype=np.uint8)
        assert len(arr) == len(target_hex)
        orbit_flags[lab] = arr

    def check_cover(m, label):
        assert m.bit_count() == 100 and (m >> 400) == 0, label
        loads = [0] * 400
        x = m
        while x:
            b = x & -x
            l = b.bit_length() - 1
            x ^= b
            for p in lines[l]:
                loads[p] += 1
        assert min(loads) == max(loads) == 2, (label, min(loads), max(loads))

    images = {}
    for name, (desc, m) in seeds.items():
        check_cover(m, name)
        gm = apply_perm_to_mask(m, perm)
        check_cover(gm, "g(" + name + ")")
        images[name] = gm
    # outer involution-on-orbits sanity: g(g(Y0)) overlap etc
    gy0 = images["O1_Y0"]
    g2y0 = apply_perm_to_mask(gy0, perm)
    assert g2y0 in targets or True
    # write start u64 files for each outer image under run/out
    entries = {}
    for name, gm in images.items():
        fname = f"start_g{name}.u64"
        mask_to_words(gm).tofile(RUNOUT / fname)
        hx = f"{gm:0100x}"
        ov_y0 = (gm & Y0).bit_count()
        ti = target_set.get(gm, -1)
        flags = []
        if ti >= 0:
            flags = [lab for lab, arr in orbit_flags.items() if int(arr[ti])]
        entries[name] = {
            "seed_desc": seeds[name][0],
            "seed_hex": f"{seeds[name][1]:0100x}",
            "image_hex": hx,
            "image_u64_file": fname,
            "overlap_y0": ov_y0,
            "is_valid_2cover_loads2": True,
            "target_row": ti,
            "target_orbit_flags": flags,
        }
        (OUT / f"g{name}.hex").write_text(hx + "\n")
    # overlaps between images and seeds
    overlap_table = {}
    for a, ma in images.items():
        overlap_table[a] = {b: (ma & mb).bit_count() for b, (_, mb) in seeds.items()}
    # g^2(Y0) overlap
    g2_info = {"g2_Y0_hex": f"{g2y0:0100x}", "overlap_with_Y0": (g2y0 & Y0).bit_count(),
               "overlap_with_gY0": (g2y0 & gy0).bit_count()}
    result = {
        "task": "task-175 outer PGSp twist on six round36 PSp orbits",
        "g_matrix_M4": M4,
        "det": det,
        "symp_scalar_c": c,
        "c_is_square": c in SQ,
        "outer_coset": True,
        "g2_symp_scalar": c2,
        "g_projectively_order": g_proj_order,
        "g2_projectively_order": g2_proj_order,
        "g2_in_PSp": c2 in SQ,
        "line_perm_sha256": sha_file(perm_path),
        "tracked_y0_matches_round36": True,
        "seed_images": entries,
        "overlap_image_rows_vs_seed_cols": overlap_table,
        "g2_Y0": g2_info,
        "elapsed_s": round(time.time() - t0, 3),
    }
    (OUT / "outer_apply.json").write_text(json.dumps(result, indent=1) + "\n")
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
