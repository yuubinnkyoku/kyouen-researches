"""Audit 103 / K1518 + K1513 certificates against the RAW board file.

Independent of the item's verifiers: this reads the shared board
  research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt
and (i) checks that this audit's own coordinate model (w3q) reproduces exactly the same
set of 400 isotropic lines, (ii) replays the certificates stored in the experiments
tree with a freshly written checker.

Checked certificates
  K(3) >= 149 : independent_k3_push/climbA_149.json  (149-point 3-safe set)
  K(4) = 200  : m4_from_2ovoids.json example_points  (200-point 4-ovoid)
  K(1) >= 33  : independent_k1/witness.json
  K(2) = 100  : independent_ladder37/witnesses.json
  K(5) >= 243, K(6) = 300, K(7) >= 345 : independent_ladder37/witnesses.json
"""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from w3q import W3Q  # noqa: E402

REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BOARD = os.path.join(REPO, "research", "experiments",
                     "tau-q7-and-w35-census-20261202", "w37_board.txt")
EXP = os.path.join(REPO, "research", "experiments", "w37-k53-20261202")


def load_board(path):
    with open(path) as f:
        n, m = map(int, f.readline().split())
        lines = []
        for _ in range(m):
            lines.append(tuple(sorted(int(x) for x in f.readline().split())))
    return n, m, lines


def hist(counts):
    h = {}
    for c in counts:
        h[c] = h.get(c, 0) + 1
    return dict(sorted(h.items()))


def main():
    out = {"board": BOARD, "checks": {}}
    n, m, lines = load_board(BOARD)
    out["board_header"] = dict(points=n, lines=m)
    W = W3Q(7)
    out["model_vs_board"] = dict(
        model_points=W.n, model_lines=len(W.iso_lines),
        same_line_set=set(lines) == set(W.iso_lines),
        header_matches_model=(n == W.n and m == len(W.iso_lines)),
    )
    # incidence table from the raw board (point -> lines) -- never from the model
    inc = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            inc[p].append(li)

    def counts_from_board(S):
        c = [0] * len(lines)
        for p in S:
            for li in inc[p]:
                c[li] += 1
        return c

    def check(name, S, s, expect_hist=None, exact=None, note=""):
        S = sorted(set(S))
        c = counts_from_board(S)
        h = hist(c)
        ok = all(x <= s for x in c)
        rec = dict(name=name, size=len(S), max_line_count=max(c), hist=h,
                   s_safe=ok, s=s, note=note)
        if exact is not None:
            rec["size_ok"] = (len(S) == exact)
        if expect_hist is not None:
            rec["hist_ok"] = (h == expect_hist)
        # deficiency identity  sum_L (s - |S cap L|) = (q+1)(q^2+1)*s - (q+1)*|S|
        rec["counting_identity"] = dict(
            lhs=sum(s - x for x in c),
            rhs=(8 * 400 * s // 8) * 0 + ((7 + 1) * (7 ** 2 + 1) * s - 8 * len(S)),
        )
        out["checks"][name] = rec
        print(name, json.dumps({k: rec[k] for k in rec if k != "counting_identity"}, default=str), flush=True)
        return rec

    # ---- K(3) >= 149 ---------------------------------------------------------
    p149 = os.path.join(EXP, "independent_k3_push", "climbA_149.json")
    d = json.load(open(p149))
    out["climbA_149_keys"] = sorted(d.keys())
    S149 = d.get("points") or d.get("S") or d.get("set")
    if S149 is None:
        for k, val in d.items():
            if isinstance(val, list) and len(val) > 100 and all(isinstance(x, int) for x in val):
                S149 = val
                out["climbA_149_points_key"] = k
                break
    check("K3_149", S149, 3, expect_hist={3: 392, 2: 8}, exact=149,
          note="climbA_149.json, replayed on raw board")
    # concurrence of the 8 deficient lines + inside/outside test
    c149 = counts_from_board(sorted(set(S149)))
    defi = [lines[i] for i, x in enumerate(c149) if x < 3]
    common = set(defi[0]).intersection(*[set(L) for L in defi[1:]]) if defi else set()
    out["checks"]["K3_149"]["deficient_lines"] = len(defi)
    out["checks"]["K3_149"]["deficient_common_points"] = sorted(common)
    out["checks"]["K3_149"]["common_point_inside_S"] = sorted(common)[0] in set(S149) if common else None

    # ---- K(4) = 200 ---------------------------------------------------------
    p4 = os.path.join(EXP, "m4_from_2ovoids.json")
    d4 = json.load(open(p4))
    S4 = d4["example_points"]
    check("K4_200", S4, 4, expect_hist={4: 400}, exact=200,
          note="m4_from_2ovoids.json example_points (union of two 2-ovoids)")
    out["checks"]["K4_200"]["declared_all_are_4ovoids"] = d4.get("all_are_4ovoids")

    # ---- other witnesses ----------------------------------------------------
    wit = os.path.join(EXP, "independent_ladder37", "witnesses.json")
    if os.path.exists(wit):
        dw = json.load(open(wit))
        out["ladder_witness_keys"] = sorted(dw.keys())
        for key, val in dw.items():
            S = None
            if isinstance(val, dict):
                for kk in ("points", "S", "set", "witness"):
                    if isinstance(val.get(kk), list):
                        S = val[kk]
                        break
                if S is None:
                    continue
                s = val.get("s")
            elif isinstance(val, list) and all(isinstance(x, int) for x in val):
                S, s = val, None
            else:
                continue
            if s is None:
                continue
            check(f"ladder_{key}_s{s}", S, s, note=f"witnesses.json:{key}")

    # ---- K(1) 33-point partial ovoid ---------------------------------------
    k1p = os.path.join(EXP, "independent_k1", "witness.json")
    if os.path.exists(k1p):
        dk = json.load(open(k1p))
        out["k1_keys"] = sorted(dk.keys())
        S = None
        for kk in ("points", "S", "set"):
            if isinstance(dk.get(kk), list):
                S = dk[kk]
                break
        if S is None:
            for kk, val in dk.items():
                if isinstance(val, list) and len(val) > 20 and all(isinstance(x, int) for x in val):
                    S = val
                    break
        if S is not None:
            check("K1_33", S, 1, expect_hist={1: 33, 0: 367}, exact=33, note="independent_k1/witness.json")

    json.dump(out, open(os.path.join(HERE, "a5_board_report.json"), "w"), indent=1, default=str)
    print(json.dumps({k: out["checks"][k].get("size_ok", None) for k in out["checks"]}, indent=1))


if __name__ == "__main__":
    main()
