#!/usr/bin/env python3
"""brute_vantage.py — 第3 vantage: 出版 class_check.py の brute-force reps
（isqrt 全走査・Cornacchia 不使用）で最小 witness 結果を検証する。

mode:
  --landscape        : 全 landscape エントリ（20件）の類集合を出版ロジックで
                       再計算し Node 版と class 単位で比較
  --full-range Q     : q0=Q の [minM, witnessM] の全整数 M（F 制限なし）を
                       brute-force で走査し、carrier・witness を報告
                       （F 外 witness が見つかれば K2560 反例）
  --samples          : 各 q0 で landscape 外の F メンバーを決定的サンプリングし
                       「原始 >=5 類なし」を brute-force で確認
"""
import sys, os, json
from math import isqrt, gcd
from itertools import combinations

BASE = os.path.dirname(os.path.abspath(__file__))
# load only the function definitions of the published script (its main body
# expects CLI args); the file itself is kept verbatim in the kit.
_src = open(os.path.join(BASE, "class_check_published.py")).read().split("M = int(sys.argv[1])")[0]
_ns = {}
exec(_src, _ns)
reps, ncut5_of = _ns["reps"], _ns["ncut5_of"]

def classes_of(M, q0):
    zs = reps(M)
    groups = {}
    for z in zs:
        groups.setdefault((z[0] % q0, z[1] % q0), []).append(z)
    out = []
    for r, gz in sorted(groups.items()):
        if len(gz) < 5:
            continue
        if gcd(gcd(r[0], r[1]), q0) != 1:
            continue
        w0 = ((-r[0]) % q0, (-r[1]) % q0)
        pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0) for z in gz]
        out.append({"rho": [r[0], r[1]], "size": len(gz), "ncut5": ncut5_of(pts)})
    return out

def main():
    args = sys.argv[1:]
    loo = {e["q0"]: e for e in json.load(open(os.path.join(BASE, "../inputs/loophole-witnesses.json")))}

    if "--landscape" in args:
        fails, checks = [], 0
        report = []
        for q0 in [9, 21, 25, 41, 46, 47, 53, 63]:
            nl = json.load(open(os.path.join(BASE, "../outputs/landscape-q%d.json" % q0)))
            for e in nl:
                cls = classes_of(e["M"], q0)
                ncm = min(c["ncut5"] for c in cls) if cls else None
                checks += 1
                ok = ncm == e["ncut5min"] and sorted(map(json.dumps, map(lambda c: {"rho": c["rho"], "size": c["size"], "ncut5": c["ncut5"]}, cls))) == sorted(map(json.dumps, map(lambda c: {"rho": c["rho"], "size": c["size"], "ncut5": c["ncut5"]}, e["classes"])))
                if not ok:
                    fails.append({"q0": q0, "M": e["M"], "node": e, "brute": cls})
                report.append({"q0": q0, "M": e["M"], "brute_classes": len(cls), "brute_ncut5min": ncm, "match": ok})
        json.dump({"checks": checks, "fails": fails, "report": report},
                  open(os.path.join(BASE, "../outputs/brute-landscape.json"), "w"), indent=1)
        print("landscape checks=%d fails=%d" % (checks, len(fails)))
        return

    if "--full-range" in args:
        q0 = int(args[args.index("--full-range") + 1])
        cfg = loo[q0]
        lo, hi, first = cfg["minM"], cfg["witnessM"], cfg["first"]
        carriers, witnesses = [], []
        for M in range(lo, hi + 1):
            cls = classes_of(M, q0)
            if cls:
                ncm = min(c["ncut5"] for c in cls)
                carriers.append({"M": M, "ncut5min": ncm, "n_classes": len(cls)})
                if ncm == first:
                    witnesses.append(M)
        out = {"q0": q0, "range": [lo, hi], "scannedAll": True, "carriers": carriers,
               "witnesses": witnesses, "Mstar": witnesses[0] if witnesses else None}
        json.dump(out, open(os.path.join(BASE, "../outputs/brute-fullrange-q%d.json" % q0), "w"), indent=1)
        print("q0=%d all-M carriers=%d witnesses=%s Mstar=%s" % (q0, len(carriers), witnesses, out["Mstar"]))
        return

    if "--samples" in args:
        fails, checks = [], 0
        rep = []
        for q0 in [9, 21, 25, 41, 46, 47, 53, 63]:
            nl = json.load(open(os.path.join(BASE, "../outputs/landscape-q%d.json" % q0)))
            known = {e["M"] for e in nl}
            py = json.load(open(os.path.join(BASE, "../outputs/xcheck-scan-q%d.json" % q0)))
            # deterministic sample: F members from the python scan fCount... we do not
            # store all F members; instead sample every k-th integer in range that is
            # an F member (recomputed here via trial division) and not in landscape.
            cfg = loo[q0]
            lo, hi = cfg["minM"], cfg["witnessM"]
            k = max(1, (hi - lo) // 60)
            sampled = 0
            for M in range(lo, hi + 1):
                if sampled >= 40:
                    break
                if (M - lo) % k != 0 or M in known:
                    continue
                # F membership by trial division
                n, s = M, 0
                while n % 2 == 0:
                    n //= 2; s += 1
                if s > 1:
                    continue
                okf, d = True, 3
                while d * d <= n:
                    if n % d == 0:
                        if d % 4 == 3: okf = False; break
                        e = 0
                        while n % d == 0:
                            n //= d; e += 1
                    d += 2
                if n > 1 and n % 4 == 3:
                    okf = False
                if not okf:
                    continue
                cls = classes_of(M, q0)
                checks += 1
                sampled += 1
                if cls:
                    fails.append({"q0": q0, "M": M, "classes": cls})
                rep.append({"q0": q0, "M": M, "primClasses": len(cls)})
        json.dump({"checks": checks, "fails": fails, "report": rep},
                  open(os.path.join(BASE, "../outputs/brute-samples.json"), "w"), indent=1)
        print("sample checks=%d fails=%d" % (checks, len(fails)))
        return

if __name__ == "__main__":
    main()
