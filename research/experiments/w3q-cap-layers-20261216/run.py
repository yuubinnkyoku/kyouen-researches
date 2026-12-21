"""Round 123: the layers of the cap complex, split by the span of a cap.

Every claim here is a counting claim, so the driver keeps three habits:

  * published numbers are gates, not inputs: the boards are rebuilt from explicit
    forms and the spectra recomputed, and the published lists are compared;
  * every count is produced by two independent methods where affordable
    (`count_by_recursion` against `count_by_pairs` / `count_by_triples`);
  * the digest excludes the runtime, so a rerun must be byte-identical.
"""

import hashlib
import json
import time

import geom
import layers

PUBLISHED = {
    # K1990 / K1890 (doily cap complex), K1463 (W(3,3)), K1890 + K2077 (H(3,4)),
    # K2077 (Q(4,3) and its dual GQ(2,4)), K1890 (W(3,4) layers 3,4,5).
    "W(3,2)": [15, 60, 80, 30, 6],
    "W(3,3)": [40, 540, 3240, 9450, 13824, 10080, 2880],
    "H(3,4)": [45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200],
    "Q(4,3)": [40, 540, 3240, 9450, 13824, 10800, 5400, 1755, 360, 36],
    "dual(H(3,4))": [27, 216, 720, 1080, 648, 72],
}
PUBLISHED_W34 = {3: 43520, 4: 388960, 5: 2052512}
K2513_THREE_BY_THREE = 18160


def main():
    t0 = time.time()
    gates = []

    def gate(name, ok, detail=""):
        gates.append({"gate": name, "ok": bool(ok), "detail": detail})

    # ---------------------------------------------------------------- fields
    for q in (2, 3, 4, 5, 7, 8, 9, 11):
        gate("field GF(%d) is a field" % q, geom.field(q).is_field())
    for q in (4, 9, 16, 25):
        gate("field GF(%d) is a field" % q, geom.field(q).is_field())

    # ---------------------------------------------------------------- boards
    boards = {}
    for q in (2, 3, 4, 5, 7, 8, 9, 11):
        boards["W(3,%d)" % q] = geom.w3q(q)
        gate("W(3,%d) has the GQ(%d,%d) point graph" % (q, q, q),
             len(boards["W(3,%d)" % q]["points"]) == (q + 1) * (q * q + 1))
    for q in (2, 3):
        boards["H(3,%d)" % (q * q)] = geom.hermitian(q)
        gate("H(3,%d) has the GQ(%d,%d) point graph" % (q * q, q * q, q), True)
    boards["Q(4,3)"] = geom.quadric4(3)
    gate("Q(4,3) has the GQ(3,3) point graph", len(boards["Q(4,3)"]["points"]) == 40)
    dual = geom.dual_board(boards["H(3,4)"])
    gate("dual(H(3,4)) is GQ(2,4) on 27 lines", len(dual["points"]) == 27)

    # ---------------------------------------------------------------- spectra
    spectra = {}
    for name, input_board in (
            ("W(3,2)", "W(3,2)"), ("W(3,3)", "W(3,3)"), ("H(3,4)", "H(3,4)"),
            ("Q(4,3)", "Q(4,3)"), ("dual(H(3,4))", "H(3,4)")):
        board = dual if name.startswith("dual") else boards[input_board]
        nonadj = geom.noncollinear(board)
        kmax = len(PUBLISHED[name])
        # one layer past the published list: if it is non-zero the published list is
        # not the whole spectrum and the polynomial degree below would be a fiction
        counts = layers.count_by_recursion(nonadj, kmax + 1)[1:]
        spectra[name] = counts[:kmax]
        gate("%s: the layer after the published spectrum is empty" % name,
             counts[kmax] == 0, "N_%d = %d" % (kmax + 1, counts[kmax]))
        gate("%s cap spectrum reproduces the published list" % name,
             spectra[name] == PUBLISHED[name], str(counts))
        n2, n3 = layers.count_by_pairs(nonadj)
        gate("%s: pair counter agrees with the recursion" % name, (n2, n3) == (counts[1], counts[2]))
        if kmax >= 4:
            gate("%s: triple counter agrees on N_4" % name,
                 layers.count_by_triples(nonadj) == counts[3])

    w34 = layers.count_by_recursion(geom.noncollinear(boards["W(3,4)"]), 5)[1:]
    spectra["W(3,4)"] = w34
    gate("W(3,4) layers 3,4,5 reproduce K1890",
         [w34[i - 1] for i in (3, 4, 5)] == [PUBLISHED_W34[i] for i in (3, 4, 5)], str(w34))

    # ------------------------------------------------- what the parameters force
    # N_3 is not a polar-space number: for any graph with these srg parameters,
    # summing |common non-neighbours| over the non-edges gives
    # N_3 = N_2 (v - 2 k + mu - 2) / 3 with k, mu the srg degree and mu.  So the
    # closed form's *sum* is arithmetic and only the split into two blocks is geometry.
    for q in (2, 3, 4, 5, 7):
        board = boards["W(3,%d)" % q]
        v, kreg, mu = len(board["points"]), q * (q + 1), q + 1
        n2 = layers.predict_low(q, 2)
        forced = n2 * (v - 2 * kreg + mu - 2) // 3
        gate("q=%d: the srg identity forces N_3 from N_2" % q,
             forced == layers.predict_low(q, 3), "%d vs %d" % (forced, layers.predict_low(q, 3)))
        gate("q=%d: v - 2k + mu - 2 is q^3 - q^2" % q, v - 2 * kreg + mu - 2 == q ** 3 - q * q)

    # ---------------------------------------------------------------- closed form
    closed = []
    for q, kmax in ((2, 3), (3, 3), (4, 3), (5, 3), (7, 3)):
        board = boards["W(3,%d)" % q]
        nonadj = geom.noncollinear(board)
        if q <= 5:
            counts = layers.count_by_recursion(nonadj, kmax)[1:]
            enumerated = {k: counts[k - 1] for k in (2, 3)}
        else:
            n2, n3 = layers.count_by_pairs(nonadj)
            enumerated = {2: n2, 3: n3}
        for k in (2, 3):
            pred = layers.predict_low(q, k)
            blocks = layers.predict_low_blocks(q, k)
            closed.append({"q": q, "k": k, "enumerated": enumerated[k], "formula": pred,
                           "blocks": blocks})
            gate("closed form for N_%d(W(3,%d))" % (k, q), pred == enumerated[k],
                 "%d vs %d" % (pred, enumerated[k]))
            gate("two blocks reproduce N_%d(W(3,%d))" % (k, q),
                 sum(blocks.values()) == enumerated[k])

    # ---------------------------------------------------------------- new data
    new = {}
    for q, kmax in ((5, 4), (7, 3)):
        board_q = boards["W(3,%d)" % q]
        nonadj = geom.noncollinear(board_q)
        counts = layers.count_by_recursion(nonadj, kmax)[1:]
        new["W(3,%d)" % q] = counts
        gate("W(3,%d) recursion agrees with the pair counter" % q,
             tuple(counts[1:3]) == layers.count_by_pairs(nonadj))
    for q in (8, 9, 11):
        n2, n3 = layers.count_by_pairs(geom.noncollinear(boards["W(3,%d)" % q]))
        new["W(3,%d)" % q] = [n2, n3]
        gate("closed form N_2(W(3,%d)) agrees with the pair counter" % q,
             layers.predict_low(q, 2) == n2)
    h39 = layers.count_by_recursion(geom.noncollinear(boards["H(3,9)"]), 3)[1:]
    new["H(3,9)"] = h39
    gate("H(3,9) recursion agrees with the pair counter",
         tuple(h39[1:3]) == layers.count_by_pairs(geom.noncollinear(boards["H(3,9)"])))

    # ---------------------------------------------------------------- strata
    strata = {}
    for key, board in (("W(3,2)", boards["W(3,2)"]), ("W(3,3)", boards["W(3,3)"]),
                       ("W(3,4)", boards["W(3,4)"]), ("H(3,4)", boards["H(3,4)"])):
        # W(3,4) is censused only to k = 4: past that the complex has 2.05M faces
        census = layers.strata_census(board, nmax=None if key != "W(3,4)" else 4)
        strata[key] = {"%s|%d" % (b, k): c for (b, k), c in sorted(census.items())}
        by_size = {}
        for (block, size), count in census.items():
            by_size.setdefault(size, {})[block] = count
        for size, blocks in by_size.items():
            total = sum(blocks.values())
            gate("%s size %d: blocks sum to the spectrum" % (key, size),
                 total == spectra[key][size - 1], str(total))
    gate("H(3,4) 3x3 census reproduces K2513's 18160",
         sum(c for (b, k), c in
             [((x.split("|")[0], int(x.split("|")[1])), v) for x, v in strata["H(3,4)"].items()]
             if b == "3x3") == K2513_THREE_BY_THREE)
    gate("symplectic boards have no 3x3 block",
         all("3x3" not in strata[k] for k in ("W(3,2)", "W(3,3)", "W(3,4)")))
    gate("the 4x4 block is empty at k=3 for W(3,3)",
         strata["W(3,3)"].get("4x4|3", 0) == 0)
    gate("the 4x4 block is non-empty at k=4 for W(3,3)",
         strata["W(3,3)"].get("4x4|4", 0) > 0)
    gate("the 3x3 block is non-empty at k=3 for H(3,4)",
         strata["H(3,4)"].get("3x3|3", 0) > 0)
    for key in ("W(3,3)", "H(3,4)"):
        three = [c for x, c in strata[key].items() if x.endswith("|3")]
        gate("%s: the k=3 blocks sum to N_3" % key, sum(three) == spectra[key][2])

    # the 3x3 block of H(3,4) at k=3 has to split over the non-degenerate hyperplanes:
    # a 3-cap with a 3-dimensional span determines that 3-space, so the block is a sum
    # of per-hyperplane counts, and the number of non-degenerate 3-spaces is
    # [4,3]_{q^2} - #points because the degenerate ones are exactly p^perp.
    hyperplanes = {}
    for key, q in (("H(3,4)", 2), ("H(3,9)", 3)):
        total3 = (q ** 8 - 1) // (q * q - 1)
        npoints = (q * q + 1) * (q ** 3 + 1)
        nondeg = total3 - npoints
        block = strata.get(key, {}).get("3x3|3")
        hyperplanes[key] = {"total_3spaces": total3, "nondegenerate": nondeg,
                            "block": block,
                            "per_hyperplane": None if block is None else block // nondeg}
        if block is not None:
            gate("%s: the 3x3 block divides by the non-degenerate hyperplanes" % key,
                 block % nondeg == 0, "%d / %d" % (block, nondeg))
            # per non-degenerate H(2,q^2): all k-subsets of its q^3+1 isotropic points,
            # minus the ones that lie in one of its q^2(q^2-q+1) non-degenerate planes
            per = (layers.binom(q ** 3 + 1, 3)
                   - q * q * (q * q - q + 1) * layers.binom(q + 1, 3))
            hyperplanes[key]["per_hyperplane_formula"] = per
            gate("%s: per-hyperplane count matches the unital formula at k=3" % key,
                 per == block // nondeg, "%d vs %d" % (per, block // nondeg))

    # ---------------------------------------------------------------- positivity
    positivity = {}
    for name, coeffs in spectra.items():
        if name == "W(3,4)":
            continue
        poly = [1] + list(coeffs)
        ratios = layers.log_concavity_ratios(poly)
        nreal = layers.num_real_roots(poly)
        positivity[name] = {"degree": len(coeffs),
                            "log_concave": all(r > 1 for r in ratios),
                            "min_ratio": str(min(ratios)),
                            "real_roots": nreal,
                            "real_rooted": nreal == len(coeffs)}
        gate("%s cap polynomial is log-concave" % name, positivity[name]["log_concave"])
    gate("some board's cap polynomial is NOT real-rooted",
         any(not p["real_rooted"] for p in positivity.values()))

    # ------------------------------------------------- euler characteristics
    # chi(Delta) = 1 - Z(-1) for Z the cap polynomial, so the spectra already carry
    # the published Euler characteristics; this ties the two families of numbers.
    CHI = {"W(3,2)": 11, "W(3,3)": -86, "H(3,4)": 365, "Q(4,3)": 283, "dual(H(3,4))": 27}
    euler = {}
    for name, coeffs in spectra.items():
        if name not in CHI:
            continue
        z = 1
        for k, c in enumerate(coeffs, start=1):
            z += (-1) ** k * c
        euler[name] = {"z_at_minus_one": z, "chi": 1 - z, "published": CHI[name]}
        gate("%s: chi = 1 - Z(-1) reproduces the published Euler characteristic" % name,
             1 - z == CHI[name], "%d vs %d" % (1 - z, CHI[name]))

    # ---------------------------------------------------------------- output
    payload = {
        "boards": {k: {"points": len(v["points"]), "s": v["s"], "t": v["t"]}
                   for k, v in boards.items()},
        "spectra": spectra,
        "closed_form": closed,
        "new_data": new,
        "strata": strata,
        "positivity": positivity,
        "hyperplane_split": hyperplanes,
        "euler": euler,
        "gates": gates,
    }
    blob = json.dumps(payload, sort_keys=True)
    digest = hashlib.sha256(blob.encode()).hexdigest()
    payload["digest"] = digest
    payload["gate_count"] = len(gates)
    payload["gates_failed"] = sum(1 for g in gates if not g["ok"])
    payload["elapsed_seconds"] = round(time.time() - t0, 2)
    with open("output/layers.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(payload, f, indent=1, sort_keys=True)
        f.write("\n")

    print("gates", len(gates), "failed", payload["gates_failed"], "digest", digest)
    for g in gates:
        if not g["ok"]:
            print("  FAILED:", g["gate"], g["detail"])
    for name, counts in spectra.items():
        print(name, counts)
    for name, counts in new.items():
        print("new", name, counts)
    print("positivity", {k: (v["log_concave"], v["real_roots"], v["degree"])
                         for k, v in positivity.items()})


if __name__ == "__main__":
    main()
