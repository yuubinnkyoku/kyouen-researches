#!/usr/bin/env python3
"""verify_witness_py.py --- independent verification of single-hole-violation
witnesses from dc_block_fullverify.js outputs.

For each witness matrix (list of 0/1 row strings):
  - thin check: every row/col sum in [1,3]
  - total m check (m = T+2)
  - spectrum by BRUTE FORCE over all contiguous sub-rectangles
    (direct summation, independent of the JS prefix-sum method)
  - CE check: m-1 present, m-3 absent
  - missing list (values in 1..m absent from spectrum)
  - dihedral canonical key (8 elements: id, Fr, Fc, FrFc, T, TFr, TFc, TFrFc)
    -> type classification across witnesses
  - explicit point set realization (compressed grid)

Usage: python3 verify_witness_py.py witness1.json witness2.json ...
Each input is a dc_block_fullverify output JSON (uses .witnesses and .T).
Output: JSON on stdout.
"""
import json
import sys


def parse_rows(rows):
    return [[int(c) for c in r] for r in rows]


def brute_spectrum(M):
    r = len(M)
    s = len(M[0])
    spec = {0}
    for i1 in range(r):
        for i2 in range(i1 + 1, r + 1):
            for j1 in range(s):
                for j2 in range(j1 + 1, s + 1):
                    spec.add(sum(M[i][j] for i in range(i1, i2)
                                 for j in range(j1, j2)))
    return spec


def thin_ok(M):
    r, s = len(M), len(M[0])
    for i in range(r):
        c = sum(M[i])
        if not (1 <= c <= 3):
            return False
    for j in range(s):
        c = sum(M[i][j] for i in range(r))
        if not (1 <= c <= 3):
            return False
    return True


def canon_key(M):
    r, s = len(M), len(M[0])
    variants = []
    variants.append([row[:] for row in M])
    variants.append(M[::-1])                       # row reversal
    variants.append([row[::-1] for row in M])      # col reversal
    variants.append([row[::-1] for row in M[::-1]])
    T = [[M[i][j] for i in range(r)] for j in range(s)]  # transpose
    t2 = len(T)
    t3 = len(T[0])
    variants.append(T)
    variants.append(T[::-1])
    variants.append([row[::-1] for row in T])
    variants.append([row[::-1] for row in T[::-1]])
    return min(''.join(''.join(map(str, row)) for row in v) for v in variants)


def main():
    out = {"inputs": [], "types": {}}
    for path in sys.argv[1:]:
        with open(path) as f:
            data = json.load(f)
        T = data["T"]
        m = T + 2
        for w in data.get("witnesses", []):
            M = parse_rows(w["rows"])
            r, s = len(M), len(M[0])
            assert (r, s) == (w["r"], w["s"]), "shape mismatch"
            res = {
                "src": path, "T": T, "m": m, "r": r, "s": s,
                "anti": w["anti"], "localIdx": w["localIdx"],
                "thin": thin_ok(M),
                "total": sum(sum(row) for row in M),
                "ce_m1": None, "ce_m3": None, "missing": None,
                "jsMissing": w.get("missing"), "ok": False,
            }
            spec = brute_spectrum(M)
            res["ce_m1"] = (m - 1) in spec
            res["ce_m3"] = (m - 3) in spec
            res["missing"] = [k for k in range(1, m + 1) if k not in spec]
            res["ok"] = (res["thin"] and res["total"] == m
                         and res["ce_m1"] and not res["ce_m3"]
                         and res["missing"] == w.get("missing"))
            ck = canon_key(M)
            res["canonKey"] = ck
            if ck not in out["types"]:
                out["types"][ck] = {"first": res, "members": 0, "m": m}
            out["types"][ck]["members"] += 1
            pts = [(i, j) for i in range(r) for j in range(s) if M[i][j]]
            res["points"] = pts
            out["inputs"].append(res)
    out["summary"] = {
        "nWitnesses": len(out["inputs"]),
        "allOk": all(x["ok"] for x in out["inputs"]),
        "nDihedralTypes": len(out["types"]),
        "typeSizes": {k: v["members"] for k, v in out["types"].items()},
    }
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
