#!/usr/bin/env python3
# verify_m20.py — consolidation/tiling/summary checks for the m=20 q=5 sweeps.
# Independent of search_mu5.js: reads only the chunk JSONL records and the
# .done markers, and checks exact interval tiling and record invariants.
#
#   tiling14   <m20s14_dir>   — per-perm [from,to) tiling of [0,permPairs)
#   summary14  <m20s14_dir>   — per-perm sums: pairs==permPairs, unknown==0,
#                               witnesses==0, nodes totals; grand total
#   tiling0_13 <m20s0_13_dir> — per-(sigma,perm) tiling of [0,permPairs)
#   summary0_13 <m20s0_13_dir> — per-sigma sums + grand total (expect
#                               15,164,513 pairs, unknown 0, witness 0)
import json, os, re, sys

PERM_PAIRS_14 = {0: 920550, 4: 920550, 7: 920550, 9: 920550,
                 1: 1299600, 2: 1299600, 3: 1299600, 5: 1299600, 6: 1299600, 8: 1299600}
EXPECT_TOTAL_14 = 11479800
EXPECT_TOTAL_0_13 = 15164513


def check_tiling(intervals, n):
    ivs = sorted(intervals)
    cur = 0
    for a, b in ivs:
        if a != cur:
            return False, f"gap/overlap at {cur} (next {a})"
        cur = b
    return cur == n, f"covered [0,{cur}) of [0,{n})"


def tiling14(d):
    ok = True
    by_perm = {}
    for fn in os.listdir(d):
        mt = re.match(r"^p(\d+)_(\d+)_(\d+)\.jsonl\.done$", fn)
        if not mt:
            continue
        p, a, b = int(mt.group(1)), int(mt.group(2)), int(mt.group(3))
        by_perm.setdefault(p, []).append((a, b))
    for p in sorted(PERM_PAIRS_14):
        ivs = by_perm.get(p, [])
        good, msg = check_tiling(ivs, PERM_PAIRS_14[p])
        n = sum(b - a for a, b in ivs)
        print(f"perm {p}: chunks={len(ivs)} covered={n}/{PERM_PAIRS_14[p]} {'OK' if good else 'FAIL: ' + msg}")
        ok &= good
    print("TILING14", "PASS" if ok else "FAIL")
    return ok


def summary14(d):
    ok = True
    per = {}
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".jsonl") or fn.endswith(".done"):
            continue
        mt = re.match(r"^p(\d+)_(\d+)_(\d+)\.jsonl$", fn)
        if not mt:
            continue
        p = int(mt.group(1))
        with open(os.path.join(d, fn)) as f:
            for line in f:
                r = json.loads(line)
                assert r["perm"] == p and r["pairFrom"] == int(mt.group(2)) and r["pairTo"] == int(mt.group(3)), f"record mismatch in {fn}"
                a = per.setdefault(p, {"pairs": 0, "searched": 0, "eliminated": 0, "unknown": 0,
                                       "witnesses": 0, "nodes_sum": 0, "chunks": 0, "quickfail": 0})
                a["pairs"] += r["pairs"]; a["searched"] += r["searched"]
                a["eliminated"] += r["eliminated"]; a["unknown"] += r["unknown"]
                a["witnesses"] += r["witnesses"]; a["nodes_sum"] += r["nodes_stats"]["sum"]
                a["quickfail"] += r["quickfail"]; a["chunks"] += 1
    total = 0
    for p in sorted(per):
        a = per[p]
        total += a["pairs"]
        good = (a["pairs"] == PERM_PAIRS_14[p] and a["unknown"] == 0 and a["witnesses"] == 0
                and a["searched"] == a["pairs"] and a["eliminated"] == a["pairs"])
        print(f"perm {p}: pairs={a['pairs']} searched={a['searched']} eliminated={a['eliminated']} "
              f"unknown={a['unknown']} witnesses={a['witnesses']} quickfail={a['quickfail']} "
              f"nodes_sum={a['nodes_sum']} chunks={a['chunks']} {'OK' if good else 'FAIL'}")
        ok &= good
    print(f"grand total pairs={total} (expect {EXPECT_TOTAL_14})")
    ok &= (total == EXPECT_TOTAL_14)
    print("SUMMARY14", "PASS" if ok else "FAIL")
    return {"per": per, "total": total, "ok": ok}


def load0_13(d):
    recs = []
    for fn in sorted(os.listdir(d)):
        mt = re.match(r"^c(\d+)_(\d+)_(\d+)_(\-?\d+)_(\-?\d+)\.jsonl$", fn)
        if not mt:
            continue
        sig = int(mt.group(1))
        with open(os.path.join(d, fn)) as f:
            for line in f:
                r = json.loads(line)
                r["_sig"] = sig
                recs.append(r)
    return recs


def tiling0_13(d):
    recs = load0_13(d)
    by = {}
    for r in recs:
        by.setdefault((r["_sig"], r["perm"]), []).append((r["pairFrom"], r["pairTo"]))
    ok = True
    for (sig, p), ivs in sorted(by.items()):
        n = max(b for _, b in ivs)
        good, msg = check_tiling(ivs, n)
        if not good:
            print(f"sigma={sig} perm={p}: FAIL {msg}")
            ok = False
    print(f"tiling0_13: (sigma,perm) groups={len(by)} {'OK' if ok else 'FAIL'}")
    print("TILING0_13", "PASS" if ok else "FAIL")
    return ok


def summary0_13(d):
    recs = load0_13(d)
    per_sig = {}
    ok = True
    for r in recs:
        a = per_sig.setdefault(r["_sig"], {"pairs": 0, "searched": 0, "eliminated": 0,
                                           "unknown": 0, "witnesses": 0, "nodes_sum": 0, "n": 0})
        a["pairs"] += r["pairs"]; a["searched"] += r["searched"]; a["eliminated"] += r["eliminated"]
        a["unknown"] += r["unknown"]; a["witnesses"] += r["witnesses"]
        a["nodes_sum"] += r["nodes_stats"]["sum"]; a["n"] += 1
        if r["unknown"] or r["witnesses"] or r["searched"] != r["pairs"] or r["eliminated"] != r["pairs"]:
            print(f"BAD record sigma={r['_sig']} perm={r['perm']} [{r['pairFrom']},{r['pairTo']})")
            ok = False
    total = sum(a["pairs"] for a in per_sig.values())
    for sig in sorted(per_sig):
        a = per_sig[sig]
        print(f"sigma={sig}: records={a['n']} pairs={a['pairs']} eliminated={a['eliminated']} "
              f"unknown={a['unknown']} witnesses={a['witnesses']} nodes_sum={a['nodes_sum']}")
    print(f"grand total pairs={total} (expect {EXPECT_TOTAL_0_13})")
    ok &= (total == EXPECT_TOTAL_0_13)
    print("SUMMARY0_13", "PASS" if ok else "FAIL")
    return {"per_sig": per_sig, "total": total, "ok": ok}


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    d = sys.argv[2]
    if mode == "tiling14":
        sys.exit(0 if tiling14(d) else 1)
    elif mode == "summary14":
        r = summary14(d)
        sys.exit(0 if r["ok"] else 1)
    elif mode == "json14":
        r = summary14(d)
        if not r["ok"]:
            sys.exit(1)
        out = {"m": 20, "sigma": 14, "permPairs": PERM_PAIRS_14,
               "totalPairs": r["total"], "unknown": 0, "witnesses": 0,
               "expectTotalPairs": EXPECT_TOTAL_14, "ok": True,
               "perms": {str(p): a for p, a in r["per"].items()}}
        with open(sys.argv[3], "w") as f:
            json.dump(out, f, indent=1, sort_keys=True)
        print(f"wrote {sys.argv[3]}")
        sys.exit(0)
    elif mode == "tiling0_13":
        sys.exit(0 if tiling0_13(d) else 1)
    elif mode == "summary0_13":
        r = summary0_13(d)
        sys.exit(0 if r["ok"] else 1)
    elif mode == "json0_13":
        r = summary0_13(d)
        if not r["ok"]:
            sys.exit(1)
        out = {"m": 20, "sigmaRange": [0, 13], "configs": 610,
               "totalPairs": r["total"], "unknown": 0, "witnesses": 0,
               "expectTotalPairs": EXPECT_TOTAL_0_13, "ok": True,
               "perSigma": {str(s): a for s, a in r["per_sig"].items()}}
        with open(sys.argv[3], "w") as f:
            json.dump(out, f, indent=1, sort_keys=True)
        print(f"wrote {sys.argv[3]}")
        sys.exit(0)
    else:
        print("modes: tiling14 summary14 json14 tiling0_13 summary0_13 json0_13 <dir> [outfile]")
        sys.exit(2)
