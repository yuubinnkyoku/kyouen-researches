#!/usr/bin/env python3
# k3analyze.py — k=3 (m = p^3) 予想の整数判定検証
# 予想 1 (W 3候補): W = min(H0+H1, 2*max(x2,x3), x1+x3)
# 予想 2 (D 1候補): D = 2*max(x2,x3)
# 予想 3 (failure 判定式): failure ⟺ 2*max(x2,x3) <= min(H0+H1, x1+x3)
#   (⟺ t ∈ (alpha, beta), alpha = t^5+6t^4+2t^3-20t^2+t+6 の (1.34,1.35) 根,
#    beta = sqrt(1+2*sqrt(3)/3), 中間は x2=x3 ⟺ t = sqrt(1+2*sqrt(5)/5))
# 各ユニットで brute W/D (k3scan の結果) と照合。決定的。

import json, math
from fractions import Fraction

def rung_values(A, B, p):
    c = A*A - B*B; d = 2*A*B
    x1 = 2*A*B*p*p;      H1 = c*p*p
    x2 = 4*A*B*c*p;      H2 = abs(A**4 - 6*A*A*B*B + B**4)*p
    x3 = abs(d*(d*d - 3*c*c)); H3 = abs(c*(c*c - 3*d*d))
    H0 = p**3
    return dict(x1=x1, H1=H1, x2=x2, H2=H2, x3=x3, H3=H3, H0=H0)

def main():
    d = json.load(open("k3prelim.json"))
    recs = d["P3recs"]
    n = len(recs)
    w3_mismatch = []     # W != min(3候補)
    w_rich_mismatch = [] # W != min(豊富候補)
    d_mismatch = []      # D != 2max(x2,x3)
    failcrit_mismatch = [] # failure 判定式の不一致
    winner_types = {}
    # 境界の厳密評価
    # beta^2 = 1 + 2*sqrt(3)/3: t^2 との比較は 4 乗まで整数で: 
    #   t^2 <=> 1+2s/3 (s=sqrt3) ⟺ 3(t^2-1) <=> 2s ⟺ 9(t^2-1)^2 <=> 12 (t^2>1 なので正)
    # x2=x3 ⟺ 5t^4-10t^2+1=0 (t^2 = 1+2sqrt5/5): 25(t^2-1)^2 <=> 20
    inside_interval = 0
    for r in recs:
        m = r["meta"]; A, B, p = m["A"], m["B"], m["p"]
        v = rung_values(A, B, p)
        W, D, fail = r["W"], r["D"], r["failure"]
        x1, x2, x3, H0, H1 = v["x1"], v["x2"], v["x3"], v["H0"], v["H1"]
        H2, H3 = v["H2"], v["H3"]
        two_max = 2*max(x2, x3)
        c3 = [H0+H1, two_max, x1+x3]
        w3 = min(c3)
        rich = [("2x1", 2*x1), ("x1+x2", x1+x2), ("x2+x3", x2+x3), ("x1+H1", x1+H1), ("x2+H2", x2+H2), ("x3+H3", x3+H3),
                ("H0+H2", H0+H2), ("H0+H3", H0+H3), ("2H0", 2*H0), ("2max(x1,x2)", 2*max(x1,x2)), ("2max(x1,x3)", 2*max(x1,x3)),
                ("x2+H3", x2+H3), ("x3+H2", x3+H2), ("x1+H2", x1+H2), ("x1+H3", x1+H3)]
        wr = min([v for (_, v) in rich] + c3)
        if W != w3: w3_mismatch.append((A, B, p, W, w3))
        if W != wr:
            w_rich_mismatch.append((A, B, p, W, wr, r["winner"]))
        if D != two_max: d_mismatch.append((A, B, p, D, two_max))
        crit = (two_max <= min(H0+H1, x1+x3))
        if crit != fail: failcrit_mismatch.append((A, B, p, fail, crit))
        # winner 型の集計
        wt = []
        if W == H0+H1: wt.append("H0+H1")
        if W == two_max: wt.append("2max(x2,x3)")
        if W == x1+x3: wt.append("x1+x3")
        for (nm, v) in rich:
            if W == v: wt.append(nm)
        key = ",".join(wt) if wt else "OTHER"
        winner_types[key] = winner_types.get(key, 0) + 1
        # 区間判定 (t^2 ベースの厳密比較)
        t2 = Fraction(A*A, B*B)
        # beta: t2 < 1+2sqrt3/3 ⟺ 9(t2-1)^2 < 12
        below_beta = 9*(t2-1)*(t2-1) < 12
        # x2=x3 境界: t2 < 1+2sqrt5/5 ⟺ 25(t2-1)^2 < 20 → x3 > x2 側
        below_mid = 25*(t2-1)*(t2-1) < 20
        # alpha (quintic f(t) = t^5+6t^4+2t^3-20t^2+t+6, t = A/B): 分子を整数で厳密評価
        quint = A**5 + 6*A**4*B + 2*A**3*B**2 - 20*A**2*B**3 + A*B**4 + 6*B**5
        # f(A/B) = quint / B^5, B > 0
        above_alpha = quint > 0
        if above_alpha and below_beta: inside_interval += 1
    print("units:", n)
    print("W == min(H0+H1, 2max(x2,x3), x1+x3):", n - len(w3_mismatch), "/", n)
    if w3_mismatch: print("  mismatches:", w3_mismatch[:5])
    print("W == min(rich candidates):", n - len(w_rich_mismatch), "/", n)
    if w_rich_mismatch: print("  mismatches:", w_rich_mismatch[:5])
    print("D == 2*max(x2,x3):", n - len(d_mismatch), "/", n)
    if d_mismatch: print("  mismatches:", d_mismatch[:5])
    print("failure ⟺ 2max(x2,x3) <= min(H0+H1, x1+x3):", n - len(failcrit_mismatch), "/", n)
    if failcrit_mismatch: print("  mismatches:", failcrit_mismatch[:5])
    print("winner types:", dict(sorted(winner_types.items(), key=lambda kv: -kv[1])))
    print("units with t in (alpha, beta) [exact quintic/beta tests]:", inside_interval)
    # alpha の数値
    lo, hi = 1.34, 1.35
    f = lambda t: t**5 + 6*t**4 + 2*t**3 - 20*t**2 + t + 6
    for _ in range(80):
        mid = (lo+hi)/2
        if f(mid) < 0: lo = mid
        else: hi = mid
    print("alpha (quintic root) = %.12f" % lo)
    print("beta = sqrt(1+2*sqrt(3)/3) = %.12f" % math.sqrt(1+2*math.sqrt(3)/3))
    print("mid (x2=x3) = sqrt(1+2*sqrt(5)/5) = %.12f" % math.sqrt(1+2*math.sqrt(5)/5))
    # PQ 族の failrate 参考
    print()
    print("PQ units:", len(d["PQrecs"]), "failures:", sum(1 for r in d["PQrecs"] if r["failure"]))
    print("K3ANALYZE OK")

if __name__ == "__main__":
    main()
