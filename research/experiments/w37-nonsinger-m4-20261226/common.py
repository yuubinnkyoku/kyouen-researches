"""Shared geometry / cover utilities for w37-nonsinger-m4-20261226.

All work is done in ONE fixed indexing: the wplane indexing of
research/experiments/w37-3ovoid-plane-20261205/wplane.py (form J0).
The 12 Singer-invariant covers stored by w37-singer-m4-split-20261225 are in
census indexing; they are transported here explicitly with the isometry T of
output/index_map.json, both on line indices and on explicit line point sets.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import sys
from collections import Counter

EXP = pathlib.Path(__file__).resolve().parent
REPO = EXP.parents[2]
WPLANE_DIR = REPO / "research" / "experiments" / "w37-3ovoid-plane-20261205"
SINGER_OUT = REPO / "research" / "experiments" / "w37-singer-m4-split-20261225" / "output"
SATCL_OUT = REPO / "research" / "experiments" / "w37-3ovoid-satcl-20261205" / "output"
OUT = EXP / "output"


def _load_wplane():
    path = WPLANE_DIR / "wplane.py"
    spec = importlib.util.spec_from_file_location("wplane_fixed", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_wp = None


def geometry():
    global _wp
    if _wp is None:
        _wp = _load_wplane()
    return _wp


_cache = {}


def build():
    """Build the fixed wplane geometry for q=7 (cached per process)."""
    if "G" not in _cache:
        G = geometry().build(7)
        G["line_sets"] = [frozenset(L) for L in G["iso_lines"]]
        G["pt_to_lines"] = [tuple(v) for v in G["lines_through"]]
        _cache["G"] = G
    return _cache["G"]


def load_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cover_hash(lines):
    """Stable hash of a set of line indices: sha256 of the 400-bit mask (LE)."""
    mask = 0
    for L in lines:
        mask |= 1 << int(L)
    return "sha256:" + hashlib.sha256(mask.to_bytes(50, "little")).hexdigest()


def cover_mask(lines):
    mask = 0
    for L in lines:
        mask |= 1 << int(L)
    return mask


def loads(G, lines):
    """Point load vector for a set of line indices."""
    load = [0] * G["n"]
    for L in lines:
        for p in G["iso_lines"][L]:
            load[p] += 1
    return load


def verify_lines_load(G, lines, expected_m, expected_size=None):
    """Return (ok, info) where info has exact counts and load histogram."""
    lines = list(lines)
    info = {"size": len(lines), "distinct": len(set(lines))}
    ok = len(lines) == len(set(lines))
    ok = ok and all(isinstance(L, int) and 0 <= L < 400 for L in lines)
    if expected_size is not None:
        ok = ok and len(lines) == expected_size
    load = loads(G, lines)
    hist = dict(sorted(Counter(load).items()))
    info["load_hist"] = hist
    info["all_points_loaded"] = len(load) == 400
    ok = ok and hist == {expected_m: 400}
    info["ok"] = bool(ok)
    return ok, info


def load_known_2covers(G):
    """Y0 (K2903), seed1, seed2 in wplane indexing, each checked {2:400}."""
    out = {}
    y0 = load_json(SATCL_OUT / "dual_q7_m2.json")["solution"]
    out["Y0"] = sorted(int(x) for x in y0)
    for name, fn in [("seed1", "q7_m2_seed1.json"), ("seed2", "q7_m2_seed2.json")]:
        out[name] = sorted(int(x) for x in load_json(SATCL_OUT / fn)["solution"])
    for name, lines in out.items():
        ok, info = verify_lines_load(G, lines, 2, 100)
        assert ok, (name, info)
    return out


def _matmul7(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) % 7 for j in range(n)] for i in range(n)]


def _matvec7(A, v):
    return tuple(sum(A[i][k] * v[k] for k in range(4)) % 7 for i in range(4))


def _canon7(v):
    for c in v:
        if c:
            inv = pow(c, -1, 7)
            return tuple((x * inv) % 7 for x in v)
    raise ValueError("zero vector")


def _matpow7(A, e):
    n = len(A)
    R = [[int(i == j) for j in range(n)] for i in range(n)]
    B = [row[:] for row in A]
    while e:
        if e & 1:
            R = _matmul7(R, B)
        B = _matmul7(B, B)
        e >>= 1
    return R


def _inverse_perm(p):
    inv = [0] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return inv


def load_singer(G):
    """Load census->wplane mapping for the 12 covers and the Singer generator.

    Returns dict with: covers (list of dicts id/orbits/lines wplane), g_perm_wplane
    (permutation of 400 wplane lines induced by g in class 1), point_perm.
    """
    if "singer" in _cache:
        return _cache["singer"]
    inv = load_json(SINGER_OUT / "invariant_m4_covers.json")
    imap = load_json(SINGER_OUT / "index_map.json")
    c2w_line = imap["census_to_wplane_line"]
    c2w_pt = imap["census_to_wplane_point"]
    assert sorted(c2w_line) == list(range(400))
    assert sorted(c2w_pt) == list(range(400))
    T = imap["T_census_to_wplane"]  # y = T x ; census coords x -> wplane coords y
    # explicit line-set check: census stored line point sets (census point
    # indices) transported point-by-point with census_to_wplane_point must equal
    # the wplane line at census_to_wplane_line[c].
    census_lines = inv["lines"]
    assert len(census_lines) == 400
    for c in range(400):
        w = c2w_line[c]
        mapped_pts = tuple(sorted(c2w_pt[p] for p in census_lines[c]))
        assert mapped_pts == G["iso_lines"][w], ("line map mismatch", c, w)
    # census point coordinates: T maps the stored representative to wplane canonical
    wpts = G["pts"]
    for c in range(400):
        assert _canon7(_matvec7(T, inv["points_lex"][c])) == tuple(wpts[c2w_pt[c]]), ("point map mismatch", c)

    covers = []
    for cov in inv["covers"]:
        lines = sorted(c2w_line[c] for c in cov["lines"])
        ok, info = verify_lines_load(G, lines, 4, 200)
        assert ok, (cov["id"], info)
        covers.append({
            "id": cov["id"],
            "lines": lines,
            "orbits": list(cov["orbits"]),
            "complement": cov.get("complement"),
        })
    assert len(covers) == 12 and len({tuple(c["lines"]) for c in covers}) == 12

    # Singer generator: g_census (class 1), transported to wplane: T g T^{-1}
    # invert T mod 7 by Gauss-Jordan
    aug = [T[i][:] + [int(i == j) for j in range(4)] for i in range(4)]
    for col in range(4):
        piv = next(r for r in range(col, 4) if aug[r][col] % 7)
        aug[col], aug[piv] = aug[piv], aug[col]
        invp = pow(aug[col][col], -1, 7)
        aug[col] = [(x * invp) % 7 for x in aug[col]]
        for r in range(4):
            if r != col and aug[r][col]:
                f = aug[r][col]
                aug[r] = [(aug[r][j] - f * aug[col][j]) % 7 for j in range(8)]
    Tinv = [row[4:] for row in aug]
    g_census = inv["per_class"]["1"]["g"]
    g_w = _matmul7(_matmul7(T, g_census), Tinv)
    # verify T g_w T^{-1} = g_census and order 25 projectively
    assert _matmul7(_matmul7(Tinv, g_w), T) == [[x % 7 for x in row] for row in g_census]
    g25 = _matpow7(g_w, 25)
    assert all(g25[i][j] % 7 == int(i == j) for i in range(4) for j in range(4)), "g^25 != I"
    for e in range(1, 25):
        ge = _matpow7(g_w, e)
        for c in range(1, 7):
            if all(ge[i][j] % 7 == (c * int(i == j)) % 7 for i in range(4) for j in range(4)):
                raise AssertionError(("projective order <25", e, c))

    pts = G["pts"]
    pt_idx = {p: i for i, p in enumerate(pts)}
    pt_perm = []
    for p in pts:
        qv = _canon7(_matvec7(g_w, p))
        pt_perm.append(pt_idx[qv])
    assert sorted(pt_perm) == list(range(400))
    # induced line permutation
    line_by_set = {frozenset(L): i for i, L in enumerate(G["iso_lines"])}
    g_line = []
    for L in G["iso_lines"]:
        img = frozenset(pt_perm[p] for p in L)
        g_line.append(line_by_set[img])
    assert sorted(g_line) == list(range(400))

    # orbits of g on lines, transported census line_orbits and compared as sets
    def orbits(perm):
        seen = set()
        res = []
        for i in range(len(perm)):
            if i in seen:
                continue
            orb = []
            j = i
            while j not in seen:
                seen.add(j)
                orb.append(j)
                j = perm[j]
            res.append(sorted(orb))
        return res

    line_orbs_w = orbits(g_line)
    census_orbs_w = sorted(sorted(c2w_line[c] for c in orb) for orb in inv["line_orbits"])
    assert sorted(line_orbs_w) == census_orbs_w, "S line orbits mismatch"
    assert len(census_orbs_w) == 16 and all(len(o) == 25 for o in census_orbs_w)
    pt_orbs_w = orbits(pt_perm)
    census_pt_orbs_w = sorted(sorted(c2w_pt[c] for c in orb) for orb in inv["point_orbits"])
    assert sorted(pt_orbs_w) == census_pt_orbs_w
    # each cover is a union of S line-orbits; |C cap g C| = 200
    orb_sets = [set(o) for o in census_orbs_w]
    order = sorted(range(16), key=lambda k: census_orbs_w[k])
    for cov in covers:
        cs = set(cov["lines"])
        assert all((o <= cs) or not (o & cs) for o in orb_sets), ("cover not orbit union", cov["id"])
        assert abs(len(cs & {g_line[x] for x in cs}) - 200) == 0
        cov["orbit_ids_w"] = sorted(k for k, o in enumerate(orb_sets) if o <= cs)

    # overlap multiset with g^e C (sanity: all 200 for invariant)
    res = {
        "covers": covers,
        "line_orbits": census_orbs_w,
        "point_orbits": census_pt_orbs_w,
        "g_line_perm": g_line,
        "g_point_perm": pt_perm,
        "g_w": g_w,
        "T_census_to_wplane": T,
        "orbit_sets": orb_sets,
    }
    _cache["singer"] = res
    return res


def fmt_hist(h):
    return "{" + ",".join(f"{k}:{v}" for k, v in sorted(h.items())) + "}"


if __name__ == "__main__":
    import time

    t0 = time.time()
    G = build()
    print(f"wplane geometry: {G['n']} points, {len(G['iso_lines'])} isotropic lines, build {time.time()-t0:.2f}s")
    known = load_known_2covers(G)
    for k, v in known.items():
        print(k, len(v), cover_hash(v))
    S = load_singer(G)
    for cov in S["covers"]:
        ov = [len(set(cov["lines"]) & set(known[k])) for k in ["Y0", "seed1", "seed2"]]
        ovset = [len(set(cov["lines"]) & set(c2)) for c2 in [S["covers"][(int(cov["id"][1:]) + 6) % 12]["lines"]]]
        print(cov["id"], "orbits_w", cov["orbit_ids_w"], cov["lines"][:8], "...", cover_hash(cov["lines"]), "|Y0,seed1,seed2|", ov)
    print("Singer order 25; line orbits 16x25; covers verified")
