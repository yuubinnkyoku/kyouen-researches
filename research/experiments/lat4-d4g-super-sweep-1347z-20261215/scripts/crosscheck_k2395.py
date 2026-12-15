#!/usr/bin/env python3
"""Cross-check my superlat census (Z4/D4 towers) against K2395 published CSVs.

Join key: (parent, index_m, subgroup element-set in (Z/m)^4), robust to
different canonical-generator conventions. Compares ach, f_vector, rho2,
detGram, relevant_count, cell_types.
"""
import json, sys
from itertools import product

def subgroup_elements(gens, m):
    """Closure of gens under addition mod m, in (Z/m)^4."""
    els = {(0, 0, 0, 0)}
    frontier = {(0, 0, 0, 0)}
    while frontier:
        new = set()
        for e in frontier:
            for g in gens:
                n = tuple((e[i] + g[i]) % m for i in range(4))
                if n not in els:
                    els.add(n); new.add(n)
        frontier = new
    return tuple(sorted(els))

def norm_ach(s):
    """'2|4|8|16' or [2,4,8,16] -> tuple"""
    if isinstance(s, list):
        return tuple(s)
    return tuple(int(x) for x in s.split("|"))

def norm_fvec(s):
    if isinstance(s, list):
        return tuple(s)
    return tuple(int(x) for x in str(s).split("-"))

def norm_frac(s):
    if isinstance(s, list):
        return (s[0], s[1])
    if "/" not in str(s):
        return (int(s), 1)
    a, b = str(s).split("/")
    return (int(a), int(b))

def norm_cells(s):
    """dict {'16,32,24,8':16} -> canonical str"""
    if isinstance(s, dict):
        return ";".join(k + ":" + str(v) for k, v in sorted(s.items()))
    return str(s)

def main():
    mine = json.load(open(sys.argv[1]))
    theirs = {}
    for fn in sys.argv[2:]:
        for line in open(fn):
            line = line.strip()
            if not line or line.startswith("name,"):
                continue
            f = line.split(",")
            # name,parent,index_m,gens,kind,ach,f_vector,rho2,detGram,relevant_count,cstar_equals_relevant,cell_types
            name, parent, m, gens, kind = f[0], f[1], int(f[2]), f[3], f[4]
            ach, fvec, rho2, detg = f[5], f[6], f[7], f[8]
            rel = int(f[9])
            gl = [tuple(int(x) for x in g.split()) for g in gens.split(";")]
            key = (parent, m, subgroup_elements(gl, m))
            cells = ",".join(f[11:])
            ct = {}
            for part in cells.split():
                if ":" not in part:
                    continue
                head, cnt = part.rsplit(":", 1)
                ct[head] = int(cnt)
            theirs[key] = dict(name=name, ach=norm_ach(ach), fvec=norm_fvec(fvec),
                               rho2=norm_frac(rho2), detg=norm_frac(detg),
                               rel=rel, cells=norm_cells(ct))
    n_match = n_mine = 0
    diffs = []
    for L in mine["lattices"]:
        meta = L.get("meta")
        if not meta or meta.get("base") not in ("Z4", "D4"):
            continue
        m = meta["index"]
        if m > 5:
            continue  # diag family is beyond K2395's swept range
        key = (meta["base"], m, subgroup_elements([tuple(g) for g in meta["gens"]], m))
        n_mine += 1
        if key not in theirs:
            diffs.append(("NO-MATCH", L["name"]))
            continue
        t = theirs[key]
        ok = (norm_ach(L["ach"]) == t["ach"])
        ok2 = (norm_fvec(L["f_vector"]) == t["fvec"])
        ok3 = (norm_frac(L["rho2"]) == t["rho2"])
        ok4 = (norm_frac(L["detGram"]) == t["detg"])
        ok5 = (L["relevant_count"] == t["rel"])
        ok6 = (norm_cells(L["cell_types"]) == t["cells"])
        if not (ok and ok2 and ok3 and ok4 and ok5 and ok6):
            diffs.append(("FIELD-DIFF", L["name"], t["name"],
                          norm_ach(L["ach"]), t["ach"], norm_frac(L["rho2"]), t["rho2"],
                          norm_frac(L["detGram"]), t["detg"], L["relevant_count"], t["rel"]))
        else:
            n_match += 1
    print("mine(Z4/D4 towers):", n_mine, " matched:", n_match, " diffs:", len(diffs))
    for d in diffs[:20]:
        print(" ", d)
    # coverage: every their row with parent Z4/D4 and m in my scope must be hit
    return 0 if not diffs else 1

if __name__ == "__main__":
    sys.exit(main())
