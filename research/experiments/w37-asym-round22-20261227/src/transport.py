#!/usr/bin/env python3
"""Transport/stabilizer tools for round19 CEGAR.

If a random symplectic-transvection walk D -> ... -> K lands in the tracked
known1428 set (all B_pseudo-fixed covers), the recorded path product
g = T_{r1}^{-1} ... T_{rk}^{-1} maps K to D, hence
h = g B_pseudo g^{-1} stabilizes D.  Every step is a literal line permutation
from the same ordered 2400-transvection table whose SHA256 matches round18.
"""
from __future__ import annotations
import json, random, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE / "src"))
import common  # noqa: E402
import wplane  # noqa: E402

B = np.array([[0, 0, 6, 0], [0, 0, 0, 6], [1, 0, 0, 0], [0, 1, 0, 0]], dtype=np.int64)
PERMS = np.fromfile(HERE / "out" / "transvections.bin", dtype="<u2").reshape(2400, 400).astype(np.int32)
MATS = np.load(HERE / "out" / "transvection_mats.npy").astype(np.int64)
KNOWN = set(common.load_pools()["1428"])
_INV7 = [0, 1, 4, 5, 2, 3, 6]
# geometry pieces for line permutation from a matrix
_GEO = wplane.build(7)
_PTS = _GEO["pts"]
_LINES = [tuple(sorted(L)) for L in _GEO["iso_lines"]]
_PIDX = {tuple(p): i for i, p in enumerate(_PTS)}
_PAIR = {}
for _li, _L in enumerate(_LINES):
    for _a in range(len(_L)):
        for _b in range(_a + 1, len(_L)):
            _x, _y = _L[_a], _L[_b]
            _PAIR[(min(_x, _y), max(_x, _y))] = _li


def canon(v):
    v = [int(x) % 7 for x in v]
    for x in v:
        if x:
            ip = _INV7[x]
            return tuple((y * ip) % 7 for y in v)
    raise ValueError("zero")


def line_perm_from_matrix(M):
    M = np.asarray(M, dtype=np.int64) % 7
    pmap = []
    for p in _PTS:
        u = canon(M @ np.asarray(p, dtype=np.int64))
        pmap.append(_PIDX[u])
    out = []
    for L in _LINES:
        a, b = pmap[L[0]], pmap[L[1]]
        out.append(_PAIR[(min(a, b), max(a, b))])
    assert len(set(out)) == 400
    return out


def mask_to_lines(m):
    return [l for l in range(400) if (m >> l) & 1]


def lines_to_mask(ls):
    m = 0
    for l in ls:
        m |= 1 << int(l)
    return m


def apply_perm_to_mask(hp, m):
    out = 0
    x = m
    while x:
        b = x & -x
        l = b.bit_length() - 1
        out |= 1 << hp[l]
        x ^= b
    return out


def walk_transport(D, max_steps=3000000, seed=1, known=KNOWN, collect_path=True):
    """Random walk from mask D until a mask in known is hit. Returns dict."""
    t0 = time.time()
    cur = mask_to_lines(D)
    assert len(cur) == 100
    rng = random.Random(seed)
    path = []
    hit = 0
    perms = PERMS
    knownset = known
    for step in range(1, max_steps + 1):
        r = rng.randrange(2400)
        if collect_path:
            path.append(r)
        row = perms[r]
        cur = [int(row[x]) for x in cur]
        mm = 0
        for x in cur:
            mm |= 1 << x
        if mm in knownset:
            hit = step
            break
    return dict(hit_step=hit, max_steps=max_steps, seed=seed, path=path, terminal_mask=mm,
                walk_elapsed=round(time.time() - t0, 3))


def stabilizer_from_path(path, D, strict=True):
    """g = prod T_r^{-1}, ginv = prod T_r (reverse order); h = g B ginv."""
    t0 = time.time()
    g = np.eye(4, dtype=np.int64)
    ginv = np.eye(4, dtype=np.int64)
    M = MATS
    for r in path:
        r = int(r)
        rinv = (r // 6) * 6 + (5 - (r % 6))
        g = (g @ M[rinv]) % 7
        ginv = (M[r] @ ginv) % 7
    assert np.array_equal((g @ ginv) % 7, np.eye(4, dtype=np.int64))
    h = (g @ B @ ginv) % 7
    hh = (h @ h) % 7
    ident = np.eye(4, dtype=np.int64)
    involution = np.array_equal(hh, ident) or np.array_equal(hh, (6 * ident) % 7)
    hp = line_perm_from_matrix(h)
    # verify line permutation squared identity and D invariance
    sq_ok = all(hp[hp[l]] == l for l in range(400))
    stabilizes = apply_perm_to_mask(hp, D) == D
    fixed = sum(1 for l in range(400) if hp[l] == l)
    out = dict(success=bool(stabilizes and sq_ok and involution), h_matrix=h.tolist(),
               h_perm=hp, line_fixed=fixed, line_pairs=(400 - fixed) // 2,
               involution=bool(involution), stabilizes=bool(stabilizes), sq_ok=bool(sq_ok),
               accum_elapsed=round(time.time() - t0, 3))
    if strict:
        assert out["success"], {k: out[k] for k in ("involution", "stabilizes", "sq_ok", "line_fixed")}
    return out


def transport_for_mask(D, max_steps=3000000, seed=1):
    w = walk_transport(D, max_steps=max_steps, seed=seed)
    if not w["hit_step"]:
        return dict(hit_step=0, max_steps=max_steps, seed=seed, walk_elapsed=w["walk_elapsed"],
                    success=False, reason="walk_no_hit")
    st = stabilizer_from_path(w["path"], D, strict=False)
    st.update(hit_step=w["hit_step"], max_steps=max_steps, seed=seed,
              walk_elapsed=w["walk_elapsed"])
    return st


if __name__ == "__main__":
    # self-test on a tracked round18 model
    p = ROOT / "research/experiments/w37-asym-sat-round18-20261226/results.jsonl"
    rs = [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
    D = int(rs[0]["hex"], 16)
    t = time.time()
    st = transport_for_mask(D, max_steps=3000000, seed=1234567)
    print("hit", st.get("hit_step"), "success", st.get("success"), "fixed", st.get("line_fixed"), "elapsed", round(time.time() - t, 2))
    if st.get("success"):
        print("h_matrix", st["h_matrix"])
        print("lhs ok", apply_perm_to_mask(st["h_perm"], D) == D)
