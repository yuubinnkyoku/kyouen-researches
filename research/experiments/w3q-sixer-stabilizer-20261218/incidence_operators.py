"""Incidence operators between natural W(E6)-sets: ranks and integer singular spectra (K3086).

For several W(E6)-equivariant incidence / overlap maps M: C[domain] -> C[target]
(rows = domain objects, columns = target objects) we compute A = M^T M and verify
its full spectrum over Q/integers by comparing traces tr(A^k), k=1..n, with the
proposed multiset of eigenvalues (Newton: equal traces up to n => equal charpoly).

Maps:
  L->P        lines x planes, 0/1 incidence (27x45)
  L->DS       lines x double sixes, 0/1 incidence (27x36)
  S->L        sixers x lines, 0/1 incidence (72x27)
  S->P        sixers x planes, overlap |S cap P| (72x45)
  P->DS       planes x double sixes, overlap |P cap D| (45x36)
  I135->P     intersecting pairs x planes, pair contained in plane (135x45)
  F135->P     flags (l,P) x planes Q, entry [l in Q] (135x45)
  F135->L     flags x lines, entry [line = l] (135x27)
  SF432->P    sixer-line incidences x planes Q, [l in Q] (432x45)
  SF432->L    sixer-line incidences x lines, [line = l] (432x27)
  SF432->S    sixer-line incidences x sixers, [sixer = S] (432x72)

For each rank21 map with target planes/DS, the image is trivial + chi20 (the
constant target vector is in the image because row sums are constant, and the
target has only irreps 1/20/24 or 1/15'/20).  Kernel character decompositions follow
from the K3069 character decompositions.

Writes output/incidence_operators.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (HERE, E6DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from sixer_fixed_counts import sixers  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def rows_to_A(rows, ncols):
    A = [[0] * ncols for _ in range(ncols)]
    for row in rows:
        items = list(row.items())
        for i, wi in items:
            for j, wj in items:
                A[i][j] += wi * wj
    return A


def trace_powers(A, kmax):
    n = len(A)
    P = [row[:] for row in A]
    tr = []
    for k in range(1, kmax + 1):
        tr.append(sum(P[i][i] for i in range(n)))
        if k < kmax:
            P = [[sum(P[i][t] * A[t][j] for t in range(n)) for j in range(n)]
                 for i in range(n)]
    return tr


def is_scalar(A):
    n = len(A)
    c = A[0][0]
    for i in range(n):
        for j in range(n):
            if A[i][j] != (c if i == j else 0):
                return None
    return c


def main():
    ls = e6.lines()
    meet = e6.meet_matrix()
    six = [frozenset(s) for s in sixers()]
    planes = [frozenset(p) for p in tritangent_planes()]
    assert len(ls) == 27 and len(six) == 72 and len(planes) == 45

    partners = {}
    for i, S in enumerate(six):
        for j, T in enumerate(six):
            if i != j and all(sum(1 for t in T if meet[e][t] == 1) == 5 for e in S):
                partners[i] = j
                break
        assert i in partners
    ds = [six[a] | six[b] for a, b in
          sorted(set(tuple(sorted((i, partners[i]))) for i in partners))]
    assert len(ds) == 36

    intpairs = [(i, j) for i in range(27) for j in range(i + 1, 27)
                if meet[i][j] == 1]
    flags = [(l, k) for k, P in enumerate(planes) for l in sorted(P)]
    sflags = [(s, l) for s, S in enumerate(six) for l in sorted(S)]
    assert (len(intpairs), len(flags), len(sflags)) == (135, 135, 432)

    # sparse rows
    def row_lp(l):
        return {k: 1 for k, P in enumerate(planes) if l in P}

    def row_ld(l):
        return {k: 1 for k, D in enumerate(ds) if l in D}

    def row_sl(s):
        return {l: 1 for l in six[s]}

    def row_sp(s):
        return {k: len(six[s] & P) for k, P in enumerate(planes) if six[s] & P}

    def row_pd(k):
        return {d: len(planes[k] & D) for d, D in enumerate(ds) if planes[k] & D}

    def row_ip(l1, l2):
        return {k: 1 for k, P in enumerate(planes) if l1 in P and l2 in P}

    def row_fp(l, k):
        return {q: 1 for q, Q in enumerate(planes) if l in Q}

    def row_fl(l, k):
        return {l: 1}

    def row_sfp(s, l):
        return {q: 1 for q, Q in enumerate(planes) if l in Q}

    def row_sfl(s, l):
        return {l: 1}

    def row_sfs(s, l):
        return {s: 1}

    specs = {
        "L->P": ([27, 45], [(15, 1), (6, 20)]),
        "L->DS": ([27, 36], [(192, 1), (12, 20)]),
        "S->L": ([72, 27], [(96, 1), (36, 6), (6, 20)]),
        "S->P": ([72, 45], [(1440, 1), (36, 20)]),
        "P->DS": ([45, 36], [(2880, 1), (72, 20)]),
        "I135->P": ([135, 45], [(3, 45)]),
        "F135->P": ([135, 45], [(75, 1), (30, 20)]),
        "F135->L": ([135, 27], [(5, 27)]),
        "SF432->P": ([432, 45], [(240, 1), (96, 20)]),
        "SF432->L": ([432, 27], [(16, 27)]),
        "SF432->S": ([432, 72], [(6, 72)]),
    }
    builders = {
        "L->P": lambda: ([row_lp(l) for l in range(27)], 45),
        "L->DS": lambda: ([row_ld(l) for l in range(27)], 36),
        "S->L": lambda: ([row_sl(s) for s in range(72)], 27),
        "S->P": lambda: ([row_sp(s) for s in range(72)], 45),
        "P->DS": lambda: ([row_pd(k) for k in range(45)], 36),
        "I135->P": lambda: ([row_ip(l1, l2) for l1, l2 in intpairs], 45),
        "F135->P": lambda: ([row_fp(l, k) for l, k in flags], 45),
        "F135->L": lambda: ([row_fl(l, k) for l, k in flags], 27),
        "SF432->P": lambda: ([row_sfp(s, l) for s, l in sflags], 45),
        "SF432->L": lambda: ([row_sfl(s, l) for s, l in sflags], 27),
        "SF432->S": lambda: ([row_sfs(s, l) for s, l in sflags], 72),
    }

    results = {}
    checks = {}
    for name, (dims, spec) in specs.items():
        rows, ncols = builders[name]()
        assert len(rows) == dims[0] and ncols == dims[1]
        A = rows_to_A(rows, ncols)
        c = is_scalar(A)
        rank = sum(m for _, m in spec)
        if c is not None:
            assert spec == [(c, ncols)], (name, c, spec)
            spectrum_ok = True
            how = "M^T M = %d I_%d" % (c, ncols)
            tr_all = [c ** k * ncols for k in range(1, ncols + 1)]
        else:
            tr_all = trace_powers(A, ncols)
            spectrum_ok = all(
                tr_all[k - 1] == sum(m * e ** k for e, m in spec)
                for k in range(1, ncols + 1))
            how = "tr((M^T M)^k) k=1..%d match spectrum" % ncols
        # row sums constant?
        rs = {sum(r.values()) for r in rows}
        row_sum_const = len(rs) == 1
        rsval = next(iter(rs)) if row_sum_const else None
        results[name] = {
            "domain": dims[0], "target": dims[1],
            "spectrum_MtM": [[e, m] for e, m in spec],
            "rank": rank,
            "kernel_dim_domain": dims[0] - rank,
            "cokernel_dim_target": dims[1] - rank,
            "row_sums_constant": row_sum_const,
            "row_sum": rsval,
            "spectrum_verified": spectrum_ok,
            "verification": how,
        }
        checks[name + "_spectrum"] = spectrum_ok
        checks[name + "_row_sums_constant"] = row_sum_const
        print("%-10s %3d->%3d rank %2d spec %-28s rowsum %s" % (
            name, dims[0], dims[1], rank,
            str([(e, m) for e, m in spec]), rsval), flush=True)

    # image/kernel character summaries for rank-21 maps into planes/DS targets,
    # and for full-target maps (using K3069 decompositions)
    decomp = {S: {it["row"]: it["multiplicity"]
                  for it in load("we6_set_census.json")["character_decompositions"][S]}
              for S in ("lines27", "ds36", "tri45", "sixers72", "int135",
                        "flags135", "sixerline432")}
    deg = load("w_e6_character_table.json")["degrees"]

    def vec_items(v):
        return [[i, deg[i], v.get(i, 0)] for i in sorted(v) if v.get(i, 0)]

    image_1_20 = {1: 1, 11: 1}  # row1 trivial, row11 chi20 (deg20)
    interp = {
        "L->P": {"image": image_1_20,
                 "kernel_source": {r: decomp["lines27"][r] - image_1_20.get(r, 0)
                                   for r in decomp["lines27"]},
                 "kernel_target": {r: decomp["tri45"][r] - image_1_20.get(r, 0)
                                   for r in decomp["tri45"]}},
        "L->DS": {"image": image_1_20,
                  "kernel_source": {r: decomp["lines27"][r] - image_1_20.get(r, 0)
                                    for r in decomp["lines27"]},
                  "kernel_target": {r: decomp["ds36"][r] - image_1_20.get(r, 0)
                                    for r in decomp["ds36"]}},
        "S->P": {"image": image_1_20,
                 "kernel_source": {r: decomp["sixers72"][r] - image_1_20.get(r, 0)
                                   for r in decomp["sixers72"]},
                 "kernel_target": {r: decomp["tri45"][r] - image_1_20.get(r, 0)
                                   for r in decomp["tri45"]}},
        "P->DS": {"image": image_1_20,
                  "kernel_source": {r: decomp["tri45"][r] - image_1_20.get(r, 0)
                                    for r in decomp["tri45"]},
                  "kernel_target": {r: decomp["ds36"][r] - image_1_20.get(r, 0)
                                    for r in decomp["ds36"]}},
        "F135->P": {"image": image_1_20,
                    "kernel_source": {r: decomp["flags135"][r] - image_1_20.get(r, 0)
                                      for r in decomp["flags135"]},
                    "kernel_target": {r: decomp["tri45"][r] - image_1_20.get(r, 0)
                                      for r in decomp["tri45"]}},
        "SF432->P": {"image": image_1_20,
                     "kernel_source": {r: decomp["sixerline432"][r] - image_1_20.get(r, 0)
                                       for r in decomp["sixerline432"]},
                     "kernel_target": {r: decomp["tri45"][r] - image_1_20.get(r, 0)
                                       for r in decomp["tri45"]}},
        "S->L": {"image": decomp["lines27"],
                 "kernel_source": {r: decomp["sixers72"][r] - decomp["lines27"].get(r, 0)
                                   for r in decomp["sixers72"]}},
        "F135->L": {"image": decomp["lines27"],
                    "kernel_source": {r: decomp["flags135"][r] - decomp["lines27"].get(r, 0)
                                      for r in decomp["flags135"]}},
        "SF432->L": {"image": decomp["lines27"],
                     "kernel_source": {r: decomp["sixerline432"][r] - decomp["lines27"].get(r, 0)
                                       for r in decomp["sixerline432"]}},
        "SF432->S": {"image": decomp["sixers72"],
                     "kernel_source": {r: decomp["sixerline432"][r] - decomp["sixers72"].get(r, 0)
                                       for r in decomp["sixerline432"]}},
        "I135->P": {"image": decomp["tri45"],
                    "kernel_source": {r: decomp["int135"][r] - decomp["tri45"].get(r, 0)
                                      for r in decomp["int135"]}},
    }
    interp_out = {}
    for name, v in interp.items():
        r = results[name]
        # consistency: image dimension = sum mult*deg; kernel dims match
        img_dim = sum(x[1] * x[2] for x in vec_items(v["image"]))
        ks = {k: val for k, val in v["kernel_source"].items() if val}
        kt = {k: val for k, val in v.get("kernel_target", {}).items() if val}
        ks_dim = sum(deg[i] * m for i, m in ks.items())
        kt_dim = sum(deg[i] * m for i, m in kt.items())
        ok = (img_dim == r["rank"] and ks_dim == r["kernel_dim_domain"]
              and (not kt or kt_dim == r["cokernel_dim_target"]))
        checks[name + "_image_kernel_dims"] = ok
        interp_out[name] = {
            "image": vec_items(v["image"]),
            "kernel_source": vec_items(ks),
            "kernel_target": vec_items(kt),
            "dims_ok": ok,
        }

    out = {
        "title": "Incidence operators between natural W(E6)-sets: ranks and integer singular spectra",
        "results": results,
        "character_interprets": interp_out,
        "checks": checks,
    }
    with open(os.path.join(OUT, "incidence_operators.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
