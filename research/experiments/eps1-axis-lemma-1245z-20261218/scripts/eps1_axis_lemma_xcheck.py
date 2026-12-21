#!/usr/bin/env python3
"""eps1_axis_lemma_xcheck.py — 独立 Python 検証（JS とコード非共有・定義から直接総当たり）

検証対象（すべて z 座標・整数厳密）:
  X1  q0=1 (full class) m ∈ [1,100]: W/D を C(n,5) 総当たりで直接計算し failure を判定。
      failure 全件で定理A結論（水平 witness 弦 t2>0・窓 ∋ (0,m)）を独立 witness 探索で確認。
      センサス (0900z summary) の M ≤ 10⁴ 部分と全数一致。
  X2  q0=2 m 奇数 ∈ [1,99]: 2 coset A(x odd)/B(x even) の W/D/failure が転置で一致（定理B）
      + failure の witness 構造（B: 水平弦窓 ∋ (0,m)、A: 垂直弦窓 ∋ (m,0)）。
  X3  鋭敏性: X6 = {(±4,−3),(±3,−4),(0,−5),(0,5)} と y-鏡映（brute 再計算）。
  X4  P3b 追加軸点集合（m=325,493 の A+top / A+both）: brute W/D + witness 構造。
  X5  JS 出力 (main-check.json) との一致（m ≤ 100 範囲の failure 集合・W・D）。
"""
import json
import math
from itertools import combinations

MMAX = 100


def circle_points(m):
    pts = []
    for x in range(0, m + 1):
        s = m * m - x * x
        y = math.isqrt(s)
        if y * y != s:
            continue
        if x == 0:
            pts += [(0, y), (0, -y)]
        elif y == 0:
            pts += [(x, 0), (-x, 0)]
        else:
            pts += [(x, y), (x, -y), (-x, y), (-x, -y)]
    return pts


def brute_W(pts):
    """min over 5-subsets of max(range_x, range_y) — 総当たり・定義のみ"""
    if len(pts) < 5:
        return None
    best = None
    for combo in combinations(pts, 5):
        xs = [p[0] for p in combo]
        ys = [p[1] for p in combo]
        s = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or s < best:
            best = s
    return best


def brute_D(pts):
    return brute_W([(x - y, x + y) for (x, y) in pts])


def witness_chords(pts, W):
    """witness 弦の独立探索（等y/等x ペア + 窓カウント）"""
    chords = []
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            (x1, y1), (x2, y2) = pts[i], pts[j]
            if y1 == y2 and abs(x1 - x2) == W:
                mx, my = (x1 + x2) / 2, y1
                win = [p for p in pts if abs(p[0] - mx) + abs(p[1] - my) <= W / 2]
                if len(win) >= 5:
                    chords.append(("h", y1, win))
            if x1 == x2 and abs(y1 - y2) == W:
                mx, my = x1, (y1 + y2) / 2
                win = [p for p in pts if abs(p[0] - mx) + abs(p[1] - my) <= W / 2]
                if len(win) >= 5:
                    chords.append(("v", x1, win))
    return chords


results = {"X1": {}, "X2": {}, "X3": {}, "X4": [], "X5": {}}

# ---------- X1: q0=1 ----------
q1_fail = []
for m in range(1, MMAX + 1):
    pts = circle_points(m)
    if len(pts) < 5:
        continue
    W, D = brute_W(pts), brute_D(pts)
    if W == D:
        chords = witness_chords(pts, W)
        hpos = [c for c in chords if c[0] == "h" and c[1] > 0]
        top = any((0, m) in c[2] for c in hpos)
        ident = all((0, m) in c[2] for c in hpos)
        q1_fail.append({"m": m, "n": len(pts), "W": W, "D": D,
                        "nChords": len(chords), "topWindow": top, "identityAllHpos": ident})
results["X1"]["failures"] = q1_fail
results["X1"]["allTopWindow"] = all(f["topWindow"] for f in q1_fail)
results["X1"]["allIdentity"] = all(f["identityAllHpos"] for f in q1_fail)

# センサス照合 (M ≤ 10⁴ = m ≤ 100)
summary = json.load(open("/home/user/work/q012-summary.json"))
census_q1 = {f["m"]: f for f in summary["allFailures"] if f["q0"] == 1 and f["M"] <= MMAX * MMAX}
mine = {f["m"]: f for f in q1_fail}
results["X1"]["censusOnly"] = sorted(set(census_q1) - set(mine))
results["X1"]["mineOnly"] = sorted(set(mine) - set(census_q1))
results["X1"]["Wmismatch"] = [m for m in set(mine) & set(census_q1) if census_q1[m]["W"] != mine[m]["W"]]

# ---------- X2: q0=2 ----------
x2 = {"pairs": 0, "transposeMismatch": 0, "failures": []}
for m in range(1, MMAX + 1, 2):
    pts = circle_points(m)
    A = [p for p in pts if p[0] % 2 != 0]
    B = [p for p in pts if p[0] % 2 == 0]
    if len(A) < 5 or len(B) < 5:
        continue
    x2["pairs"] += 1
    WA, DA = brute_W(A), brute_D(A)
    WB, DB = brute_W(B), brute_D(B)
    if WA != WB or DA != DB or (WA == DA) != (WB == DB):
        x2["transposeMismatch"] += 1
    if WB == DB:
        chB = witness_chords(B, WB)
        chA = witness_chords(A, WA)
        hposB = [c for c in chB if c[0] == "h" and c[1] > 0]
        vposA = [c for c in chA if c[0] == "v" and c[1] > 0]
        x2["failures"].append({
            "m": m, "W": WB, "D": DB,
            "B_top": any((0, m) in c[2] for c in hposB),
            "B_ident": all((0, m) in c[2] for c in hposB),
            "B_hasV": any(c[0] == "v" for c in chB),
            "A_right": any((m, 0) in c[2] for c in vposA),
            "A_ident": all((m, 0) in c[2] for c in vposA),
            "A_hasH": any(c[0] == "h" for c in chA)})
results["X2"] = x2
census_q2 = {f["m"] for f in summary["allFailures"] if f["q0"] == 2 and f["M"] <= MMAX * MMAX}
results["X2"]["censusOnly"] = sorted(census_q2 - {f["m"] for f in x2["failures"]})
results["X2"]["mineOnly"] = sorted({f["m"] for f in x2["failures"]} - census_q2)

# ---------- X3: 鋭敏性 ----------
for name, S in [
    ("X6", [(4, -3), (-4, -3), (3, -4), (-3, -4), (0, -5), (0, 5)]),
    ("X6flip", [(4, 3), (-4, 3), (3, 4), (-3, 4), (0, 5), (0, -5)]),
]:
    W, D = brute_W(S), brute_D(S)
    chords = witness_chords(S, W)
    rho = {(x, y): (-y, x) for (x, y) in S}
    rhoInv = all((-y, x) in S for (x, y) in S)
    results["X3"][name] = {
        "W": W, "D": D, "failure": W == D, "rhoInvariant": rhoInv,
        "chords": [{"orient": c[0], "t": c[1], "cnt": len(c[2]),
                    "winHasTop": (0, 5) in c[2], "win": [list(p) for p in c[2]]} for c in chords],
        "anyWindowHasTop": any((0, 5) in c[2] for c in chords)}

# ---------- X4: P3b 追加軸点集合 ----------
for m in (325, 493):
    pts = circle_points(m)
    A = [p for p in pts if p[0] % 2 != 0]
    for name, S in [("A+top", A + [(0, m)]), ("A+both", A + [(0, m), (0, -m)])]:
        W, D = brute_W(S), brute_D(S)
        fail = W == D
        entry = {"m": m, "variant": name, "n": len(S), "W": W, "D": D, "failure": fail}
        if fail:
            chords = witness_chords(S, W)
            entry["witnessWindowHasTop"] = any((0, m) in c[2] for c in chords)
            entry["chords"] = [{"orient": c[0], "t": c[1], "cnt": len(c[2])} for c in chords]
            entry["rhoInvariant"] = all((-y, x) in S for (x, y) in S)
        results["X4"].append(entry)

# ---------- X5: JS 出力との一致 ----------
js = json.load(open("/home/user/work/eps1/outputs/main-check.json"))
js_q1 = {f["m"]: f for f in js["p1"]["failureList"] if f["m"] <= MMAX}
py = {f["m"]: f for f in q1_fail}
results["X5"]["q1_set_match"] = set(js_q1) == set(py)
results["X5"]["q1_WD_mismatch"] = [m for m in set(js_q1) & set(py)
                                   if js_q1[m]["W"] != py[m]["W"] or js_q1[m]["D"] != py[m]["D"]]
js_q2 = {f["m"]: f for f in js["p2"]["failureList"] if f["m"] <= MMAX}
py_q2 = {f["m"]: f for f in x2["failures"]}
results["X5"]["q2_set_match"] = set(js_q2) == set(py_q2)
results["X5"]["q2_WD_mismatch"] = [m for m in set(js_q2) & set(py_q2)
                                   if js_q2[m]["W"] != py_q2[m]["W"] or js_q2[m]["D"] != py_q2[m]["D"]]

out_path = "/home/user/work/eps1/outputs/xcheck-python.json"
json.dump(results, open(out_path, "w"), indent=1, sort_keys=True)

ok = (results["X1"]["allTopWindow"] and results["X1"]["allIdentity"]
      and not results["X1"]["censusOnly"] and not results["X1"]["mineOnly"]
      and not results["X1"]["Wmismatch"]
      and x2["transposeMismatch"] == 0 and not results["X2"]["censusOnly"]
      and not results["X2"]["mineOnly"]
      and all(f["B_top"] and f["A_right"] and f["B_ident"] and f["A_ident"] for f in x2["failures"])
      and results["X3"]["X6"]["failure"] and not results["X3"]["X6"]["rhoInvariant"]
      and not results["X3"]["X6"]["anyWindowHasTop"]
      and results["X3"]["X6flip"]["failure"] and results["X3"]["X6flip"]["anyWindowHasTop"]
      and all((not e["failure"]) or (e.get("witnessWindowHasTop") is False and not e["rhoInvariant"])
              for e in results["X4"])
      and results["X5"]["q1_set_match"] and not results["X5"]["q1_WD_mismatch"]
      and results["X5"]["q2_set_match"] and not results["X5"]["q2_WD_mismatch"])
print("X1 failures=%d allTop=%s allIdent=%s censusOnly=%s mineOnly=%s Wmis=%d" % (
    len(q1_fail), results["X1"]["allTopWindow"], results["X1"]["allIdentity"],
    results["X1"]["censusOnly"], results["X1"]["mineOnly"], len(results["X1"]["Wmismatch"])))
print("X2 pairs=%d transposeMismatch=%d failures=%d censusOnly=%s mineOnly=%s" % (
    x2["pairs"], x2["transposeMismatch"], len(x2["failures"]),
    results["X2"]["censusOnly"], results["X2"]["mineOnly"]))
print("X3 X6 fail=%s rhoInv=%s anyTop=%s | X6flip fail=%s anyTop=%s" % (
    results["X3"]["X6"]["failure"], results["X3"]["X6"]["rhoInvariant"],
    results["X3"]["X6"]["anyWindowHasTop"],
    results["X3"]["X6flip"]["failure"], results["X3"]["X6flip"]["anyWindowHasTop"]))
print("X4 " + json.dumps(results["X4"]))
print("X5 q1_match=%s q1_WDmis=%s q2_match=%s q2_WDmis=%s" % (
    results["X5"]["q1_set_match"], results["X5"]["q1_WD_mismatch"],
    results["X5"]["q2_set_match"], results["X5"]["q2_WD_mismatch"]))
print("ALL_OK" if ok else "FAIL")
