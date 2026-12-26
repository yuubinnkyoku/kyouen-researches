#!/usr/bin/env python3
"""Population recombination of round18 low-energy masks + GLS plateau masks.

Reads scratch geometry/problem.txt (audited copy of tracked residual) and
seeds_all.tsv / seeds_plateau24_shuf.tsv; writes seeds_children.tsv and
recombine_stats.json.  Child = common lines of both parents + a uniform-sized
random split of the two symmetric differences (always exactly 100 lines).
"""
import json
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_geom():
    raw = (HERE / "problem.txt").read_text().split()
    m, n = int(raw[0]), int(raw[1])
    assert (m, n) == (300, 400)
    idx = 2
    lpts = [list(map(int, raw[idx + 8 * i: idx + 8 * i + 8])) for i in range(m)]
    f2o = list(map(int, (HERE / "free_to_orig.txt").read_text().split()))
    o2f = {o: i for i, o in enumerate(f2o)}
    return lpts, f2o, o2f


def mask_to_local(h, f2o, o2f):
    v = int(h, 16)
    sel = set()
    cnt = 0
    for o in range(400):
        if (v >> o) & 1:
            cnt += 1
            if o in o2f:
                sel.add(o2f[o])
    assert cnt == 100 and len(sel) == 100
    return sel


def energy_local(sel, lpts):
    ld = [0] * 400
    for x in sel:
        for p in lpts[x]:
            ld[p] += 1
    return sum((v - 2) ** 2 for v in ld)


def local_to_hex(sel, f2o):
    nib = [0] * 100
    for x in sel:
        o = f2o[x]
        nib[o >> 2] |= 1 << (o & 3)
    return "".join("0123456789abcdef"[nib[99 - j]] for j in range(100))


def crossover(A, B, rng, mut):
    common = sorted(A & B)
    aonly = sorted(A - B)
    bonly = sorted(B - A)
    a = len(aonly)
    assert a == len(bonly)
    k = rng.randrange(0, a + 1)
    child = set(common)
    child.update(rng.sample(aonly, k))
    child.update(rng.sample(bonly, a - k))
    for _ in range(mut):
        if not child:
            break
        x = rng.choice(sorted(child))
        y = rng.randrange(0, 300)
        while y in child:
            y = rng.randrange(0, 300)
        child.remove(x)
        child.add(y)
    return child


def main():
    lpts, f2o, o2f = load_geom()
    rng = random.Random(2026122619)
    r18 = []
    for ln in (HERE / "seeds_all.tsv").read_text().splitlines()[1:]:
        f = ln.split("\t")
        e = int(f[5]); h = f[6]
        sel = mask_to_local(h, f2o, o2f)
        assert energy_local(sel, lpts) == e
        r18.append((e, sel, f"{f[0]}:{f[2]}"))
    e16 = [x for x in r18 if x[0] == 16]
    e24r18 = [x for x in r18 if x[0] == 24]
    # GLS plateau pool
    plat = []
    for ln in (HERE / "seeds_plateau24_shuf.tsv").read_text().splitlines():
        f = ln.split("\t")
        h = f[1]
        sel = mask_to_local(h, f2o, o2f)
        assert energy_local(sel, lpts) == 24
        plat.append((24, sel, f"gls:{h[:8]}"))
    print("parents: r18 E16", len(e16), "r18 E24", len(e24r18), "GLS plateau E24", len(plat))
    children = []
    kinds = []
    for i in range(240):
        kind = ("e16xe16", "e16xe24", "e24xe24")[i % 3] if i < 192 else ("mix",)  # 64 each of 3 kinds then extra e24xe24
        if kind == "mix":
            kind = "e24xe24"
        if kind == "e16xe16":
            A = rng.choice(e16); B = rng.choice(e16)
        elif kind == "e16xe24":
            A = rng.choice(e16); B = rng.choice(e24r18)
        else:
            A = rng.choice(plat)
            B = rng.choice(plat)
        mut = 0 if rng.random() < 0.7 else rng.choice([1, 2])
        child = crossover(set(A[1]), set(B[1]), rng, mut)
        e = energy_local(child, lpts)
        kinds.append((kind, mut, e))
        children.append((e, child, f"{kind}:mut{mut}:child{i}"))
    hist = Counter(e for _, _, e in kinds)
    print("child energy histogram:", dict(sorted(hist.items())))
    print("min child E:", min(hist), "below16:", sum(v for k, v in hist.items() if k < 16))
    children.sort(key=lambda x: x[0])
    with open(HERE / "seeds_children.tsv", "w") as fo:
        for e, sel, lab in children:
            fo.write(f"{e}\t{local_to_hex(sel, f2o)}\t{lab}\n")
    stats = {
        "n_children": len(children),
        "parent_pools": {"r18_E16": len(e16), "r18_E24": len(e24r18), "gls_plateau_E24": len(plat)},
        "child_E_hist": {str(k): v for k, v in sorted(hist.items())},
        "min_child_E": min(hist),
        "child_by_kind_minE": {str(kind): min(e for k, m, e in kinds if k == kind) for kind in set(k for k, m, e in kinds)},
    }
    (HERE / "recombine_stats.json").write_text(json.dumps(stats, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
