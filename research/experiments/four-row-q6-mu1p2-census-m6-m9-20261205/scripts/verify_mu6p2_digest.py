#!/usr/bin/env python3
# verify_mu6p2_digest.py — memory-light independent full re-census for the
# LARGE mu+2 cells (m=9,10,11), derived from the published verify_mu6_census.py
# (same Engine, imported unchanged; no code shared with the Node census).
#
# The published `fullperm` mode holds full solution sets of a whole
# arrangement in memory, which is infeasible at mu+2 scale (up to 1,034,870
# solutions in one arrangement).  This variant compares, PER PAIR (i,j):
#   * status (witness vs no-solutions),
#   * the exact solution count,
#   * sha256 over the newline-joined SORTED canonical forms of the pair's
#     solutions  (canonical = "|"-joined ","-joined row column lists).
# Per-pair sets are tiny (avg ~20 solutions), so the whole (m,sigma) census
# is re-derived independently and compared pair-by-pair without holding
# global sets.  A hash collision would be needed for a false PASS; the
# `spotcheck` mode additionally does EXACT set equality on a sample of
# witness pairs, and m=6,7,8 use the published exact `fullperm` mode.
#
# Modes:
#   nodedigest <m> <sigma>
#       stream output/census_m<m>_s<sigma>.jsonl once, emit
#       output/nodedigest_m<m>_s<sigma>.jsonl (one line per witness pair).
#   fullperm_digest <m> <sigma> <perm> [i_from] [i_to]
#       independent Python re-census of the arrangement's pairs (i-range
#       optional), compared pair-by-pair against the nodedigest file.
#   spotcheck <m> <sigma> <perm> <numpairs>
#       exact set-equality comparison on <numpairs> evenly-spaced witness
#       pairs of the arrangement (Python engine vs Node JSONL lines).
import sys, json, hashlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_mu6_census import arrangements, Engine, EXPECT_CIRCLES


def canonical(rows):
    return "|".join(",".join(map(str, r)) for r in rows)


def pair_digest(sols):
    lines = sorted(canonical(rows) for rows in sols)
    return len(lines), hashlib.sha256("\n".join(lines).encode()).hexdigest()


def main():
    mode = sys.argv[1]
    if mode == "nodedigest":
        m, sigma = int(sys.argv[2]), int(sys.argv[3])
        node_fn = f"output/census_m{m}_s{sigma}.jsonl"
        out_fn = f"output/nodedigest_m{m}_s{sigma}.jsonl"
        groups = {}
        total = 0
        with open(node_fn) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                w = json.loads(line)
                key = (w["perm"], w["i"], w["j"])
                g = groups.get(key)
                if g is None:
                    g = groups[key] = []
                g.append(canonical(w["rows"]))
                total += 1
        with open(out_fn, "w") as f:
            for (p, i, j) in sorted(groups):
                lines = sorted(groups[(p, i, j)])
                sha = hashlib.sha256("\n".join(lines).encode()).hexdigest()
                f.write(json.dumps({"perm": p, "i": i, "j": j,
                                    "n": len(lines), "sha": sha}) + "\n")
        print(json.dumps({"nodedigest": out_fn, "m": m, "sigma": sigma,
                          "witness_pairs": len(groups),
                          "solutions": total}))
        sys.exit(0)
    if mode == "fullperm_digest":
        m, sigma = int(sys.argv[2]), int(sys.argv[3])
        perm = int(sys.argv[4])
        i_from = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        i_to = int(sys.argv[6]) if len(sys.argv) > 6 else None
        arr = arrangements(m, sigma)[perm]
        eng = Engine(m, arr)
        assert eng.NC == EXPECT_CIRCLES[m], "catalog mismatch"
        n0 = len(eng.A0)
        i_to = n0 if i_to is None else min(i_to, n0)
        dig = {}
        with open(f"output/nodedigest_m{m}_s{sigma}.jsonl") as f:
            for line in f:
                w = json.loads(line)
                if w["perm"] == perm and i_from <= w["i"] < i_to:
                    dig[(w["i"], w["j"])] = (w["n"], w["sha"])
        tally = {"quickfail": 0, "searched": 0, "unknown": 0}
        pairs_ok = 0
        mism = []
        py_sols = 0
        for i in range(i_from, i_to):
            for j in range(len(eng.A1)):
                res = eng.pair_search(i, j)
                s = res["status"]
                if s in ("quickfail", "infeasible"):
                    tally["quickfail"] += 1
                    if (i, j) in dig:
                        mism.append({"i": i, "j": j, "kind": "node-has-solutions-py-quickfail"})
                    continue
                tally["searched"] += 1
                if s == "unknown":
                    tally["unknown"] += 1
                    mism.append({"i": i, "j": j, "kind": "py-unknown"})
                    continue
                n, sha = pair_digest(res["sols"])
                py_sols += n
                if s == "witness":
                    if (i, j) not in dig:
                        mism.append({"i": i, "j": j, "kind": "py-has-solutions-node-none"})
                    else:
                        nd, nsha = dig[(i, j)]
                        if nd != n or nsha != sha:
                            mism.append({"i": i, "j": j, "kind": "digest-mismatch",
                                         "py": [n, sha], "node": [nd, nsha]})
                        else:
                            pairs_ok += 1
                else:  # eliminated
                    if (i, j) in dig:
                        mism.append({"i": i, "j": j, "kind": "node-has-solutions-py-eliminated"})
                    else:
                        pairs_ok += 1
        # node digest entries outside the py scan (should be none)
        for (i, j) in dig:
            if not (i_from <= i < i_to):
                continue
        ok = (not mism) and tally["unknown"] == 0
        print(json.dumps({"fullperm_digest": f"m{m}_s{sigma}_p{perm}",
                          "profile": arr["profile"], "i_range": [i_from, i_to],
                          "pairs": tally["quickfail"] + tally["searched"],
                          "tally": tally, "py_solutions": py_sols,
                          "node_witness_pairs": len(dig),
                          "pairs_compared_ok": pairs_ok,
                          "mismatches": mism[:10], "n_mismatch": len(mism),
                          "verdict": "PASS" if ok else "FAIL"}))
        sys.exit(0 if ok else 1)
    if mode == "spotcheck":
        m, sigma = int(sys.argv[2]), int(sys.argv[3])
        perm = int(sys.argv[4])
        npairs = int(sys.argv[5])
        arr = arrangements(m, sigma)[perm]
        eng = Engine(m, arr)
        keys = []
        with open(f"output/nodedigest_m{m}_s{sigma}.jsonl") as f:
            for line in f:
                w = json.loads(line)
                if w["perm"] == perm:
                    keys.append((w["i"], w["j"]))
        step = max(1, len(keys) // npairs)
        sel = set(keys[::step][:npairs])
        node_sols = {}
        with open(f"output/census_m{m}_s{sigma}.jsonl") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                w = json.loads(line)
                if w["perm"] == perm and (w["i"], w["j"]) in sel:
                    node_sols.setdefault((w["i"], w["j"]), set()).add(canonical(w["rows"]))
        ok = True
        checked = 0
        fails = []
        for (i, j) in sorted(sel):
            res = eng.pair_search(i, j)
            py_set = set(canonical(rows) for rows in res["sols"])
            nd_set = node_sols.get((i, j), set())
            checked += 1
            if py_set != nd_set:
                ok = False
                fails.append({"i": i, "j": j, "py": len(py_set), "node": len(nd_set)})
        print(json.dumps({"spotcheck": f"m{m}_s{sigma}_p{perm}",
                          "pairs_checked": checked, "fails": fails[:10],
                          "verdict": "PASS" if ok and checked > 0 else "FAIL"}))
        sys.exit(0 if ok and checked > 0 else 1)
    raise SystemExit("unknown mode")


if __name__ == "__main__":
    main()
