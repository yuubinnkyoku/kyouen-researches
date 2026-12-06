"""Independent re-check of every claim in this directory, from the stored bytes.

Nothing here trusts census.py's summary: the group elements are re-checked from
the matrices, the dumped systems are re-read and compared with the model, and
every stored solution is expanded and tested on all 400 lines of W(3,7) with
bitmasks (60k+ solutions x 400 lines needs the fast path).
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, "../w37-quotient-exact-20261206")
import quotient as Q

HERE = Path(__file__).resolve().parent
Q7 = 7
IDENT = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
MINUS_I = [6, 0, 0, 0, 0, 6, 0, 0, 0, 0, 6, 0, 0, 0, 0, 6]
PSEUDO = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
OUTER = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 6, 0, 0, 0, 0, 6]
CLASS4 = [0, 0, 0, 1, 0, 0, 6, 0, 0, 1, 0, 0, 6, 0, 0, 0]
# label -> (matrix, square is -I?, expected similitude)
MATS = {"pseudo": (PSEUDO, True, 1), "outer": (OUTER, False, 6),
        "class4": (CLASS4, True, 6)}
need = []


def check(name, ok, detail=""):
    need.append((name, bool(ok), detail))


def mul(a, b, q=Q7):
    return [sum(a[4 * i + t] * b[4 * t + j] for t in range(4)) % q
            for i in range(4) for j in range(4)]


def read_log(cell):
    stats, sols = {}, []
    for ln in (HERE / "output" / "runs" / f"{cell}.log").read_text().splitlines():
        t = ln.split()
        if not t:
            continue
        if t[0] == "sol":
            sols.append(t[1])
        elif len(t) == 2:
            stats[t[0]] = t[1]
    return stats, sols


def main():
    pts, lines = Q.geometry(Q7)
    pos = {p: i for i, p in enumerate(pts)}
    lindex = {s: i for i, s in enumerate(lines)}
    check("geometry: W(3,7) has 400 points and 400 lines",
          len(pts) == 400 and len(lines) == 400, f"{len(pts)} / {len(lines)}")

    perms = {}
    for label, (m, sq_is_minus_i, want_sim) in MATS.items():
        sq = mul(m, m)
        fourth = mul(sq, sq)
        sim = [c for c in range(Q7) if all(
            Q.bilin(Q.apply(m, a, Q7), Q.apply(m, b, Q7), Q7)
            == (c * Q.bilin(a, b, Q7)) % Q7 for a in pts for b in pts)]
        check(f"{label}: one similitude factor, equal to {want_sim}", sim == [want_sim],
              str(sim))
        if sq_is_minus_i:
            check(f"{label}: g^2 = -I, order exactly 4",
                  sq == MINUS_I and fourth == IDENT)
        else:
            check(f"{label}: g^2 = I, order exactly 2", sq == IDENT and m != IDENT)
        pp, lp = Q.action(m, pts, lines, pos, lindex, Q7)
        perms[label] = (pp, m)
        porb, lorb = Q.orbits(pp), Q.orbits(lp)
        fixed_pts = sum(1 for i, j in enumerate(pp) if i == j)
        if label in ("pseudo", "class4"):
            check(f"{label}: no fixed point, 200 orbits of size 2",
                  fixed_pts == 0 and len(porb) == 200
                  and {len(o) for o in porb} == {2}, str(fixed_pts))
        else:
            check("outer: 16 fixed points, 192 orbits of size 2",
                  fixed_pts == 16 and len(porb) == 208
                  and sorted(Counter(len(o) for o in porb).items())
                  == [(1, 16), (2, 192)])
            pointwise = sum(1 for o in lorb if len(o) == 1
                            and all(pp[i] == i for i in lines[o[0]]))
            check("outer: exactly 2 pointwise-fixed lines (the two eigenspaces)",
                  pointwise == 2, str(pointwise))

    summary = json.loads((HERE / "output" / "census_involutions.json").read_text())
    cells = {c["name"]: c for c in summary["cells"]}
    for name, rep, q, m, force in (
            ("W33-identity-m2", IDENT, 3, 2, False),
            ("pseudo-m3", PSEUDO, 7, 3, False),
            ("pseudo-m2", PSEUDO, 7, 2, False),
            ("outer-m3", OUTER, 7, 3, True),
            ("outer-m2", OUTER, 7, 2, True),
            ("class4-m3", CLASS4, 7, 3, False),
            ("class4-m2", CLASS4, 7, 2, False)):
        mod, info, (p2, l2, variables, side) = Q.model_for(
            name, rep, q=q, m=m, verbose=False, force=force, side="points")
        hdr, cons, forced = {}, [], {}
        for ln in (HERE / "output" / "systems" / f"{name}.txt").read_text().splitlines():
            if ln.startswith("#") or not ln.strip():
                continue
            t = ln.split()
            if t[0] == "c":
                rhs, n = int(t[1]), int(t[2])
                cons.append((rhs, [(int(t[3 + 2 * i]), int(t[4 + 2 * i]))
                                   for i in range(n)]))
            elif t[0] == "forced":
                forced[int(t[1])] = int(t[2])
            else:
                hdr[t[0]] = t[1]
        check(f"{name}: dumped header matches the model",
              int(hdr["nvars"]) == mod.nvars
              and int(hdr["ncons"]) == len(mod.cons)
              and int(hdr["m"]) == m and int(hdr["q"]) == q)
        check(f"{name}: every dumped equation equals the model's",
              cons == [(r, list(t)) for r, t in mod.cons] and forced == mod.forced)
        stats, sols = read_log(name)
        check(f"{name}: search is complete (capped = limited = timeout = 0)",
              stats.get("capped") == "0" and stats.get("limited") == "0"
              and stats.get("timeout") == "0", stats.get("status"))
        check(f"{name}: stored solutions == reported count",
              len(sols) == int(stats.get("solutions", "-1")),
              f"{len(sols)} vs {stats.get('solutions')}")
        check(f"{name}: json agrees with the log",
              cells[name]["stats"]["solutions"] == stats.get("solutions")
              and int(cells[name]["nvars"]) == mod.nvars)

        line_masks = [sum(1 << p for p in L) for L in l2]
        want = m * len(p2) // (q + 1)
        orbit_mask = [sum(1 << x for x in o) for o in variables]
        bad = 0
        sizes = set()
        for bits in sols:
            S = 0
            for k, c in enumerate(bits):
                if c == "1":
                    S |= orbit_mask[k]
            sizes.add(bin(S).count("1"))
            if any((S & L).bit_count() != m for L in line_masks):
                bad += 1
        check(f"{name}: all {len(sols)} stored solutions meet all {len(l2)} "
              f"lines of W(3,{q}) in exactly {m} points",
              bad == 0 and sizes <= {want},
              f"{bad} failures, sizes {sorted(sizes)}")

        if name.startswith(("pseudo", "outer", "class4")):
            lab = name.split("-")[0]
            pp = perms[lab][0]
            orbit_of = [0] * len(p2)
            for k, o in enumerate(variables):
                for x in o:
                    orbit_of[x] = k
            ninv = sum(1 for bits in sols
                       if all(orbit_of[pp[x]] == orbit_of[x]
                              for k, c in enumerate(bits) if c == "1"
                              for x in variables[k]))
            check(f"{name}: all {len(sols)} solutions are unions of g-orbits",
                  ninv == len(sols), f"{ninv}/{len(sols)}")

    # the m=2 families, expanded to point sets, are pairwise disjoint
    fams = {}
    for cell, rep, force in (("pseudo-m2", PSEUDO, False),
                             ("outer-m2", OUTER, True),
                             ("class4-m2", CLASS4, False)):
        _mod, _info, (p3, _l3, var3, _s3) = Q.model_for(
            cell, rep, q=7, m=2, verbose=False, force=force, side="points")
        om = [sum(1 << x for x in o) for o in var3]
        sets = set()
        for bits in read_log(cell)[1]:
            S = 0
            for k, c in enumerate(bits):
                if c == "1":
                    S |= om[k]
            sets.add(S)
        fams[cell] = sets
    keys = sorted(fams)
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            inter = len(fams[keys[i]] & fams[keys[j]])
            check(f"{keys[i]} and {keys[j]} are disjoint", inter == 0,
                  f"intersection {inter}")
    total = sum(len(v) for v in fams.values())
    check("lower bound N_2 >= 76608 (disjoint union of the three families)",
          total == 76608, str(total))

    check("m=3: zero invariant 3-ovoids for all four involution classes",
          cells["pseudo-m3"]["stats"]["solutions"] == "0"
          and cells["outer-m3"]["stats"]["solutions"] == "0"
          and cells["class4-m3"]["stats"]["solutions"] == "0")
    check("m=3 outer cell reproduces K1741's 21670 nodes",
          cells["outer-m3"]["stats"]["nodes"] == "21670",
          cells["outer-m3"]["stats"]["nodes"])
    check("the m=2 positive controls of the same three cells are not empty",
          [cells[c]["stats"]["solutions"] for c in
           ("pseudo-m2", "outer-m2", "class4-m2")]
          == ["47040", "13104", "16464"],
          str([cells[c]["stats"]["solutions"] for c in
               ("pseudo-m2", "outer-m2", "class4-m2")]))
    check("W(3,3) m=2 calibration reproduces K1716's 432",
          cells["W33-identity-m2"]["stats"]["solutions"] == "432")

    nfail = sum(1 for _n, ok, _d in need if not ok)
    for name, ok, detail in need:
        print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))
    print(f"\n{len(need)} checks, {nfail} failures")
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
