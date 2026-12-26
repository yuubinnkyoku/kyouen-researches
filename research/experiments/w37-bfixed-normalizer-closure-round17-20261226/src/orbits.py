#!/usr/bin/env python3
"""Generate the symplectic normalizer of <B> and its orbits on B-fixed
line-side 2-covers, starting from the 1428 tracked explicit covers."""
from __future__ import annotations
import json
import random
import sys
import time
from collections import Counter, deque
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
OUT = HERE / "out"
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q  # noqa: E402
from centralizer import B, J, P, commuting_space, flat, is_sp, mat, mm, rand_combo  # noqa: E402


def mulv(a, b):
    return tuple(flat(mm(mat(a), mat(b))))


def closure(gens):
    I = tuple(flat([[1 if i == j else 0 for j in range(4)] for i in range(4)]))
    allgens = list(dict.fromkeys([tuple(g) for g in gens] + [I]))
    # add inverses by repeated powers
    invs = []
    for g in allgens:
        x = g
        prev = I
        for _ in range(1, 100):
            if x == I:
                invs.append(prev)
                break
            prev = x
            x = mulv(x, g)
        else:
            raise RuntimeError("no inverse")
    allgens = list(dict.fromkeys(allgens + invs))
    seen = {I}
    dq = deque([I])
    while dq:
        x = dq.popleft()
        for g in allgens:
            y = mulv(x, g)
            if y not in seen:
                seen.add(y)
                dq.append(y)
                if len(seen) > 200000:
                    raise RuntimeError("group too large")
    return seen


def main():
    t0 = time.time()
    saved = json.loads((OUT / "centralizer_generators.json").read_text())
    found = saved["sign_plus_found"]
    rng = random.Random(777)
    gens = [tuple(v) for _s, v in found] + [tuple(B)]
    # Add further random symplectic elements until the closure contains all samples.
    comm = commuting_space(+1)
    anti = commuting_space(-1)
    extra = []
    for sign, basis in ((+1, comm), (-1, anti)):
        got = 0
        tries = 0
        while got < 24 and tries < 500000:
            tries += 1
            v = rand_combo(basis, rng)
            if is_sp(mat(v)):
                extra.append(tuple(v))
                got += 1
    print("extra samples", len(extra), "tries done t=%.1f" % (time.time() - t0), flush=True)
    # progressively enlarge generator set
    group = closure(gens)
    print("initial generated order", len(group), "t=%.1f" % (time.time() - t0), flush=True)
    changed = True
    it = 0
    while changed:
        changed = False
        for g in extra:
            if g not in group:
                gens.append(g)
                changed = True
        if changed:
            it += 1
            group = closure(gens)
            print("after adding new sample gen order", len(group), "t=%.1f" % (time.time() - t0), flush=True)
    print("final generated group order", len(group), "generators", len(gens), "all samples in group", all(g in group for g in extra), flush=True)
    # Identity, B, -I etc.
    I = tuple(flat([[1 if i == j else 0 for j in range(4)] for i in range(4)]))
    negI = tuple((-x) % P for x in I)
    Bneg = tuple((-x) % P for x in B)
    print("I in group", I in group, "-I in group", negI in group, "-B in group", Bneg in group)
    (OUT / "group.json").write_text(json.dumps(dict(
        order=len(group), generators=gens, sampled_extra=len(extra),
        sample_all_in_group=all(g in group for g in extra)), separators=(",", ":")) + "\n")

    # Geometry and line permutations of generators.
    pts, lines = Q.geometry(7)
    pos = {p: i for i, p in enumerate(pts)}
    lindex = {s: i for i, s in enumerate(lines)}
    lperms = []
    for g in gens:
        pp, lp = Q.action(list(g), pts, lines, pos, lindex, 7)
        lperms.append(lp)
        # must preserve B-fixed family, so g normalizes <B>; sanity that lp maps B-orbits to B-orbits
    print("generator line perms", len(lperms), flush=True)
    system = json.loads((OUT / "B_system.json").read_text())
    variables = system["variables"]
    # fixed line indices in quotient ordering
    fixed_lines = sorted(li for k in system["fixed_vars"] for li in variables[k])
    assert len(fixed_lines) == 8
    oldpath = ROOT / "research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log"
    bits = [ln.split()[1] for ln in oldpath.read_text(errors="replace").splitlines() if ln.startswith("sol ")]
    assert len(bits) == 1428
    seeds = []
    for b in bits:
        mask = 0
        for k, c in enumerate(b):
            if c == "1":
                for li in variables[k]:
                    mask |= 1 << li
        seeds.append(mask)
    seeds = list(dict.fromkeys(seeds))
    print("unique old seeds", len(seeds), flush=True)
    fixedmask = sum(1 << li for li in fixed_lines)
    # orbit closure under generators
    seen = set()
    orbits = []
    for seed in seeds:
        if seed in seen:
            continue
        orb = {seed}
        dq = deque([seed])
        seen.add(seed)
        while dq:
            m = dq.popleft()
            # list selected indices
            sel = []
            x = m
            while x:
                lsb = x & -x
                sel.append(lsb.bit_length() - 1)
                x ^= lsb
            for lp in lperms:
                nm = 0
                for li in sel:
                    nm |= 1 << lp[li]
                if nm not in seen:
                    seen.add(nm)
                    orb.add(nm)
                    dq.append(nm)
        orbits.append(orb)
        print("orbit", len(orbits), "size", len(orb), "total", len(seen), "t=%.1f" % (time.time() - t0), flush=True)
    # sanity: all orbit elements invariant under B, weight/size valid
    fcount = Counter((m & fixedmask).bit_count() for m in seen)
    print("total closure", len(seen), "orbits", len(orbits), "sizes", Counter(len(o) for o in orbits))
    print("fixed-line selection histogram", dict(sorted(fcount.items())))
    new_masks = [m for m in seen if m not in set(seeds)]
    print("new beyond old1428", len(new_masks))
    (OUT / "orbit_closure.json").write_text(json.dumps(dict(
        group_order=len(group), orbit_sizes=[len(o) for o in orbits],
        total=len(seen), old_seeds=len(seeds), new_beyond_old1428=len(new_masks),
        fixed_line_count_hist={str(k): v for k, v in sorted(fcount.items())},
        mask_hex=sorted(format(m, "0100x") for m in seen),
        new_mask_hex=sorted(format(m, "0100x") for m in new_masks),
    ), indent=1) + "\n")
    print("elapsed", time.time() - t0)


if __name__ == "__main__":
    main()
