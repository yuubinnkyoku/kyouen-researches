#!/usr/bin/env python3
# indep_L4_check.py — 1410z locus kill queue L4 補題群の独立第三者検証（精査版）。
# 対象主張（dfcd0e0d README・L4）:
#  (1) minΣC(T,a)（a列・k≤3・T石の ΣC(k,2) 最小値）は T について狭義単調
#      （限界費用 0,1,2）であり、locus 条件 minΣC = S=2b−3 の解 T* は高々1つ。
#  (2) 閉形式: S ≤ a → T* = a+S（分岐A）・a < S ≤ 3a → T* = (3a+S)/2
#      （分岐B・3a+S 奇数なら非存在）・S > 3a → 非存在（READMEに明示なし・
#      本検証が特定した適用範囲の境界）・境界 a = 2b−3 で両式一致（T*=2a）。
#  (3) K2159 の整数レベル T=(3a+2b−3)/2（3a+2b−3 偶のとき）は
#      a > 2b−3 では locus でない。
#  (4) 改善領域: T*−1 < B(a,b)（6項min）となる（a,b）は a ≤ b+1 帯で
#      成立（床の詳細を除けば）。
import json
from datetime import datetime, timezone

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def f_marginal(T, a):
    # 限界費用: 1石目0・2石目1・3石目2（各列高さ≤3）
    if T < 0 or T > 3 * a:
        return None
    if T <= a:
        return 0
    if T <= 2 * a:
        return T - a
    return 2 * T - 3 * a

def f_enum(T, a):
    # 独立第2実装（全列挙・小a用クロスチェック）
    if T > 3 * a:
        return None
    best = [None]
    def rec(col, rem, cost):
        if col == a:
            if rem == 0 and (best[0] is None or cost < best[0]):
                best[0] = cost
            return
        for k in range(0, min(3, rem) + 1):
            rec(col + 1, rem - k, cost + k * (k - 1) // 2)
    rec(0, T, 0)
    return best[0]

def B(a, b):
    return min(3 * a, 3 * b, a + 2 * b - 3, b + 2 * a - 3,
               (3 * a + 2 * b - 3) // 2, (3 * b + 2 * a - 3) // 2)

def locus_closed(a, b):
    # 精査版: S ≤ a → A / a < S ≤ 3a → B（奇なら非存在）/ S > 3a → 非存在
    S = 2 * b - 3
    if S <= a:
        return ("A", a + S)
    if S > 3 * a:
        return ("-", None)
    tot = 3 * a + S
    if tot % 2 == 0:
        return ("B", tot // 2)
    return ("-", None)

report = {"check": "X1410z_L4_indep_v2", "ts": now(), "axes": {}}

# (1)+(2): 閉形式 vs 直接走査（3 ≤ a,b ≤ 30）
mism = []
for a in range(3, 31):
    for b in range(3, 31):
        S = 2 * b - 3
        sols = [T for T in range(0, 3 * a + 1) if f_marginal(T, a) == S]
        br, Ts = locus_closed(a, b)
        if Ts is None:
            if sols:
                mism.append((a, b, "closed=NONE", "scan=" + str(sols)))
        else:
            if sols != [Ts]:
                mism.append((a, b, "closed=" + str(Ts), "scan=" + str(sols)))
report["axes"]["closed_form_vs_scan"] = {"n_mismatch": len(mism), "mismatches": mism[:10], "result": "PASS" if not mism else "FAIL"}

# 単調性
mono_viol = []
for a in range(3, 31):
    prev = None
    for T in range(0, 3 * a + 1):
        f = f_marginal(T, a)
        if prev is not None and not (0 <= f - prev <= 2):
            mono_viol.append((a, T, f - prev))
        prev = f
report["axes"]["monotone_marginal_costs"] = {"n_violation": len(mono_viol), "result": "PASS" if not mono_viol else "FAIL"}

# 実装1 vs 実装2
xchk = []
for a in range(1, 7):
    for T in range(0, 3 * a + 1):
        if f_marginal(T, a) != f_enum(T, a):
            xchk.append((a, T))
report["axes"]["two_impl_crosscheck"] = {"n_mismatch": len(xchk), "result": "PASS" if not xchk else "FAIL"}

# 境界 a = 2b−3 で A/B 一致・T*=2a（全ペアプロファイル）
boundary_ok, boundary_n = True, 0
for b in range(3, 21):
    a = 2 * b - 3
    if a < 3:
        continue
    boundary_n += 1
    br, Ts = locus_closed(a, b)
    # 分岐B式との比較: S=a のとき (3a+S)/2 = 2a
    if not (Ts == 2 * a and br == "A"):
        boundary_ok = False
    # T*=2a は全列2プロファイル（ΣC = a = S）であることを直接確認
    if f_marginal(2 * a, a) != 2 * b - 3:
        boundary_ok = False
report["axes"]["boundary_agreement"] = {"n_checked": boundary_n, "result": "PASS" if boundary_ok else "FAIL"}

# (3): K2159 整数レベル（3a+2b−3 偶）は a > 2b−3 で locus でない
k2159_bad = []
k2159_ok = 0
for a in range(3, 61):
    for b in range(3, 31):
        s = 3 * a + 2 * b - 3
        if s % 2 != 0:
            continue  # K2159 レベルは整数として存在しない
        Tk = s // 2
        S = 2 * b - 3
        if a > 2 * b - 3:
            if f_marginal(Tk, a) == S:
                k2159_bad.append((a, b, Tk))
            else:
                k2159_ok += 1
report["axes"]["k2159_integer_level_nonlocus_when_a_gt_2bm3"] = {
    "n_checked_nonlocus_expected": k2159_ok, "counterexamples": k2159_bad[:10], "n_counterexample": len(k2159_bad),
    "result": "PASS" if not k2159_bad else "FAIL"}

# (3b) 床レベル ⌊(3a+2b−3)/2⌋ の奇数ケース: a=2b−2 で locus になる例外を特徴付け
floor_locus = []
for a in range(3, 61):
    for b in range(3, 31):
        s = 3 * a + 2 * b - 3
        if s % 2 == 0:
            continue
        Tk = s // 2
        S = 2 * b - 3
        if f_marginal(Tk, a) == S:
            floor_locus.append((a, b, Tk, a - (2 * b - 3)))
report["axes"]["k2159_floor_level_locus_exceptions_odd"] = {
    "n": len(floor_locus), "examples": floor_locus[:12],
    "all_have_a_eq_2bm2": all(x[3] == 1 for x in floor_locus),
    "note": "3a+2b−3 が奇数のとき K2159 の整数レベルは存在しないが、床レベルは a=2b−2 で分岐Aの locus T* と一致する"}

# (4): 改善領域（可行 T* のみ）
improve, out_of_band = [], []
in_band_noimp = []
for a in range(3, 61):
    for b in range(3, 61):
        br, Ts = locus_closed(a, b)
        if Ts is None:
            continue
        imp = (Ts - 1) < B(a, b)
        if imp:
            improve.append((a, b))
            if a > b + 1:
                out_of_band.append((a, b, Ts, B(a, b)))
        elif a <= b + 1:
            in_band_noimp.append((a, b, Ts, B(a, b)))
report["axes"]["improvement_region"] = {
    "n_improving": len(improve),
    "n_out_of_band_a_gt_b_plus_1": len(out_of_band),
    "out_of_band_examples": out_of_band[:10],
    "n_in_band_not_improving": len(in_band_noimp),
    "in_band_noimp_examples": in_band_noimp[:10],
    "result": "PASS" if not out_of_band else "FAIL"}

# README 実例の検証
examples = {}
for (a, b) in [(19, 10), (21, 10), (23, 10), (16, 10), (13, 10), (15, 10), (11, 10), (11, 9), (13, 9)]:
    br, Ts = locus_closed(a, b)
    Tk = (3 * a + 2 * b - 3) // 2
    examples["(%d,%d)" % (a, b)] = {
        "S": 2 * b - 3, "branch": br, "T_star": Ts,
        "f_T_star": f_marginal(Ts, a) if Ts else None,
        "k2159_T_floor": Tk, "f_k2159_T_floor": f_marginal(Tk, a),
        "B": B(a, b), "improves_B": (Ts - 1) < B(a, b) if Ts else None,
    }
report["axes"]["readme_examples"] = examples

core = ["closed_form_vs_scan", "monotone_marginal_costs", "two_impl_crosscheck",
        "boundary_agreement", "k2159_integer_level_nonlocus_when_a_gt_2bm3",
        "improvement_region"]
allok = all(report["axes"][k]["result"] == "PASS" for k in core)
report["result"] = "PASS" if allok else "FAIL"
json.dump(report, open("/home/user/kit1410z-xcheck/output/x1410z_L4_indep.json", "w"), indent=1)
for k in core:
    print(k, "->", report["axes"][k]["result"])
print("floor exceptions (3b): n =", report["axes"]["k2159_floor_level_locus_exceptions_odd"]["n"],
      "all a=2b−2:", report["axes"]["k2159_floor_level_locus_exceptions_odd"]["all_have_a_eq_2bm2"])
print("improving:", report["axes"]["improvement_region"]["n_improving"],
      "out-of-band:", report["axes"]["improvement_region"]["n_out_of_band_a_gt_b_plus_1"],
      "in-band-noimp:", report["axes"]["improvement_region"]["n_in_band_not_improving"])
print("RESULT:", report["result"])
