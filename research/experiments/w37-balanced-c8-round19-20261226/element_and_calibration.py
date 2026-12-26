#!/usr/bin/env python3
"""Round19: find explicit Sp(4,7) element t with projective order 8 acting
point-semiregularly (50 orbits of size 8), hence line cycle type 1^2 2^3 8^49.
Save matrix + point/line orbits; calibrate known 10080 covers against the 49
long line orbits.
"""
import json, random, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "output"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-other-sym-round14-20261226"))
import symlib  # noqa

rng = random.Random(20261226)
t0 = time.time()
geo = symlib.Geo()
print("geo built", round(time.time() - t0, 2), flush=True)

J = symlib.J
INV7 = symlib.INV7


def rand_transvection(rng):
    # random nonzero vector v, random nonzero t: T(x)=x+t<x,v>v via matrix I+t v (Jv)^T? symlib
    # build as in orbit_search: jv=[v2,v3,-v0,-v1], M[i,j]=delta+t*v_i*jv_j
    while True:
        v = [rng.randrange(7) for _ in range(4)]
        if any(v):
            break
    t = rng.randrange(1, 7)
    jv = [v[2], v[3], (-v[0]) % 7, (-v[1]) % 7]
    M = np.eye(4, dtype=int)
    for i in range(4):
        for j in range(4):
            M[i, j] = (M[i, j] + t * v[i] * jv[j]) % 7
    assert np.all((M.T @ J @ M) % 7 == J)
    return M


def cycles(perm):
    seen = [False] * len(perm)
    out = []
    for i in range(len(perm)):
        if not seen[i]:
            o = []
            x = i
            while not seen[x]:
                seen[x] = True
                o.append(x)
                x = perm[x]
            out.append(sorted(o))
    out.sort(key=lambda o: o[0])
    return out


def try_element(seed, max_steps=40):
    r = random.Random(seed)
    while True:
        M = np.eye(4, dtype=int)
        steps = r.randrange(6, 25)
        for _ in range(steps):
            M = (M @ rand_transvection(r)) % 7
        try:
            k, sc = symlib.matrix_order_projectively(M)
        except ValueError:
            continue
        if k != 8:
            continue
        perm, pmap = symlib.apply_matrix(geo, M)
        porbs = cycles(pmap)
        if not all(len(o) == 8 for o in porbs):
            continue
        lorbs = cycles(perm)
        lt = Counter(len(o) for o in lorbs)
        return M, k, sc, pmap, porbs, perm, lorbs, lt, steps


elements = []
seed = 1
while len(elements) < 5 and seed < 20000:
    M, k, sc, pmap, porbs, perm, lorbs, lt, steps = try_element(seed)
    # require point semiregular 8 and line type 1^2 2^3 8^49
    if lt == Counter({8: 49, 2: 3, 1: 2}):
        elements.append(dict(seed=seed, steps=steps, M=M.tolist(), proj_order=k, scalar=sc,
                             point_cycles=sorted(Counter(len(o) for o in porbs).items()),
                             line_cycles=sorted(lt.items())))
        print("found element seed", seed, "steps", steps, "proj order", k, "line type", dict(lt),
              "elapsed", round(time.time() - t0, 2), flush=True)
    seed += 1

t = np.array(elements[0]["M"], dtype=int)
perm = cycles(symlib.apply_matrix(geo, t)[0])
pmap = symlib.apply_matrix(geo, t)[1]
porbs = cycles(pmap)
lorbs = perm
assert all(len(o) == 8 for o in porbs)
assert Counter(len(o) for o in lorbs) == Counter({8: 49, 2: 3, 1: 2})
long_orbs = [o for o in lorbs if len(o) == 8]
short_orbs = [o for o in lorbs if len(o) < 8]
assert len(long_orbs) == 49 and len(short_orbs) == 5
short_lines = sorted([l for o in short_orbs for l in o])
assert len(short_lines) == 8
print("line long orbits", len(long_orbs), "short orbits", [(len(o), o) for o in short_orbs], flush=True)

# calibration: known 10080 covers from tracked orbit_closure.json
oc_path = ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"
oc = json.loads(oc_path.read_text())
print("orbit_closure type", type(oc).__name__, (list(oc.keys()) if isinstance(oc, dict) else len(oc)), flush=True)

def masks_from_obj(obj):
    """Robustly extract 400-line masks from known artifact."""
    out = []
    def add(x):
        if isinstance(x, int):
            out.append(x)
        elif isinstance(x, str):
            s = x.strip()
            if s.startswith("0x"):
                out.append(int(s, 16))
            elif len(s) in (100, 800) and all(c in "0123456789abcdefABCDEF" for c in s):
                out.append(int(s, 16))
            else:
                try:
                    out.append(int(s))
                except Exception:
                    pass
    def walk(x):
        if isinstance(x, dict):
            # prefer mask-like keys
            for k in ("mask", "mask_int", "lines_mask", "hex", "mask_hex", "cover_mask", "bits"):
                if k in x:
                    add(x[k])
                    return
            # else maybe dict of mask->value
            if all(isinstance(k, str) and (k.startswith("0x") or (len(k) >= 80 and all(c in "0123456789abcdef" for c in k))) for k in x):
                for k in x: add(k)
        elif isinstance(x, list):
            if len(x) == 400 and all(isinstance(v, int) and v in (0, 1) for v in x):
                out.append(sum(1 << i for i, v in enumerate(x) if v))
                return
            if len(x) == 100 and all(isinstance(v, int) for v in x):
                out.append(sum(1 << v for v in x))
                return
            for y in x:
                walk(y)
        elif isinstance(x, str) or isinstance(x, int):
            add(x)
    walk(obj)
    return out


assert isinstance(oc, dict) and "mask_hex" in oc and "new_mask_hex" in oc
all10080 = [int(s, 16) for s in oc["mask_hex"]]
new_beyond_old1428 = [int(s, 16) for s in oc["new_mask_hex"]]
assert len(all10080) == 10080 and len(set(all10080)) == 10080 and all(m.bit_count() == 100 for m in all10080)
assert len(new_beyond_old1428) == 8652 and all(m.bit_count() == 100 for m in new_beyond_old1428)
assert set(new_beyond_old1428) <= set(all10080)
old1428_masks = sorted(set(all10080) - set(new_beyond_old1428))
assert len(old1428_masks) == 1428
raw_masks = all10080
masks = sorted(set(all10080))
print("known10080 masks parsed", len(all10080), "distinct", len(masks), "old1428", len(old1428_masks), flush=True)
(OUT / "known1428_masks.txt").write_text("\n".join(f"{m:0100x}" for m in old1428_masks) + "\n")

# per long-orbit weights for known covers
long_masks = []
for o in long_orbs:
    long_masks.append(sum(1 << l for l in o))
balanced = []
weight_hist = Counter()
for m in masks:
    ws = tuple((m & lm).bit_count() for lm in long_masks)
    weight_hist[tuple(sorted(Counter(ws).items()))] += 1
    if all(w == 2 for w in ws):
        balanced.append(m)
# short part weights too
short_masks = [sum(1 << l for l in o) for o in short_orbs]
bal_info = []
for m in masks:
    ls = tuple((m & sm).bit_count() for sm in short_masks)
    if all((m & lm).bit_count() == 2 for lm in long_masks):
        bal_info.append({"mask_hex": hex(m), "short_weights": ls})
print("calibration known covers:", len(masks), "balanced(all 49 weights=2):", len(balanced), flush=True)
print("weight-multiset histogram:", dict(weight_hist.most_common(10)), flush=True)

# also min/max count of orbits with weight != 2
dev_hist = Counter()
for m in masks:
    ws = [(m & lm).bit_count() for lm in long_masks]
    dev_hist[sum(1 for w in ws if w != 2)] += 1
print("num-long-orbits-with-weight!=2 histogram:", dict(sorted(dev_hist.items())), flush=True)

result = dict(
    t_matrix=t.tolist(), projective_order=elements[0]["proj_order"], scalar=elements[0]["scalar"],
    sp4_7_check=bool(np.all((t.T @ J @ t) % 7 == J)),
    point_centres=geo.pts,
    point_orbit_sizes=dict(sorted(Counter(len(o) for o in porbs).items())),
    point_orbits=porbs,
    line_orbit_sizes=dict(sorted(Counter(len(o) for o in lorbs).items())),
    long_orbit_count=len(long_orbs), short_orbits=short_orbs, short_lines=short_lines,
    line_orbits_all=lorbs,
    elements_found=elements,
    known_cover_count=len(masks),
    balanced_among_known=len(balanced),
    known_orbit_weight_histogram={str(k): v for k, v in weight_hist.items()},
    known_dev_orbits_histogram={str(k): v for k, v in sorted(dev_hist.items())},
    balanced_short_info=bal_info,
)
(OUT / "element_and_calibration.json").write_text(json.dumps(result, indent=1) + "\n")
np.save(OUT / "t_matrix.npy", t)
# plain masks for reuse (binary text? compact gz)
import gzip
with gzip.open(OUT / "known_orbit_masks.txt.gz", "wt") as f:
    for m in masks:
        f.write(f"{m:0100x}\n")
print("saved", OUT / "element_and_calibration.json", "elapsed", round(time.time() - t0, 2), flush=True)
