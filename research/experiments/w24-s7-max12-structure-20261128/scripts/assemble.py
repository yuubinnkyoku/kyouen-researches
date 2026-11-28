#!/usr/bin/env python3
"""assemble.py — W_24 s=7 極大 12-cap 構造実験の統合・突合。

stage1_summary.json と stage2_part{0..3}.json を統合し、
  (1) stage1 と stage2（別手法・別プロセス）の全数値の完全一致、
  (2) K1349/K1350 公開値との突合、
  (3) インシデンス恒等式、
  (4) Task 4（極大 12-cap × ドデカッド交差）の統合と対称性チェック
を検査して output/final_summary.json を出力する。
"""
import json
import sys
from itertools import combinations

OUT = sys.argv[1] if len(sys.argv) > 1 else "output"

C = [[0] * 25 for _ in range(25)]
for i in range(25):
    C[i][0] = 1
    for j in range(1, i + 1):
        C[i][j] = C[i - 1][j - 1] + C[i - 1][j]

failures = []
checks = 0


def chk(name, cond):
    global checks
    checks += 1
    if not cond:
        failures.append(name)
        print(f"CHECK FAIL: {name}")


s1 = json.load(open(f"{OUT}/stage1_summary.json"))
s2 = [json.load(open(f"{OUT}/stage2_part{i}.json")) for i in range(4)]

# ---- stage2 per-part internal checks ----
for i, d in enumerate(s2):
    chk(f"part{i}_caps2", d["caps2"] == 30912)
    chk(f"part{i}_caps_nonmax13", d["caps_nonmax13"] == 0)
    chk(f"part{i}_defmax", d["defscan"]["defmax"] == 1020096)
    chk(f"part{i}_defnonmax", d["defscan"]["defnonmax"] == 373520)
    chk(f"part{i}_safe12", d["defscan"]["safe12"] == 1393616)
    chk(f"part{i}_unsafe12", d["defscan"]["unsafe12"] == 1310540)
    chk(f"part{i}_xor", d["defscan"]["max_xor_bad"] == 0 and d["defscan"]["nonmax_xor_bad"] == 0)
    chk(f"part{i}_lists", d["lists"] == {"max_order_bad": 0, "max_pc_bad": 0, "nonmax_order_bad": 0, "nonmax_pc_bad": 0})
    chk(f"part{i}_bitmap_samples", d["bitmap13_mismatch"] == 0 and d["defscan"]["bitmap12_mismatch"] == 0)
    chk(f"part{i}_overflow", d["pairs_overflow"] == 0 and d["hist_overflow"] == 0)
    if i == 0:
        chk(f"part{i}_dodecad", d["dodecad_extras"] == {"add_hist": {"12": 2576}, "bad": 0})
    else:
        chk(f"part{i}_dodecad_bad", d["dodecad_extras"]["bad"] == 0)
    chk(f"part{i}_weightdist", d["weight_distribution"] == {"0": 1, "8": 759, "12": 2576, "16": 759, "24": 1})

# ---- Task 1 ----
t1 = s1["task1"]
chk("t1_maximal12", t1["maximal12"] == 1020096)
chk("t1_nonmaximal12", t1["nonmaximal12"] == 373520)
chk("t1_safe12", t1["safe12"] == 1393616)
chk("t1_split", t1["safe12"] == t1["maximal12"] + t1["nonmaximal12"])
chk("t1_binom", t1["safe12"] + t1["unsafe12"] == C[24][12])
chk("t1_dodecad12", t1["dodecad12"] == 2576)
chk("t1_bitmap_sample", t1["bitmap_sample_mismatch"] == 0)
chk("s1_caps_nonmax13", s1["caps_nonmaximal13"] == 0)
chk("s1_weightdist", s1["weight_distribution"] == {"0": 1, "8": 759, "12": 2576, "16": 759, "24": 1})

# ---- profiles: stage1 vs stage2 merged, exact equality ----
def prof_key(p):
    return (p["k"], p["class"])


def pairs_as_dict(pairs_list):
    d = {}
    for pr in pairs_list:
        key = (pr["12"], pr["13"])
        d[key] = d.get(key, 0) + pr["cnt"]
    return d


def prof_map(lst):
    m = {}
    for p in lst:
        m[prof_key(p)] = {
            "pop": p["pop"], "sum12": p["sum12"], "sum13": p["sum13"],
            "hist12": p["hist12"], "hist13": p["hist13"],
            "pairs": pairs_as_dict(p["pairs"]),
        }
    return m


m1 = prof_map(s1["profiles"])
merged = {}
for d in s2:
    for p in d["profiles"]:
        k = prof_key(p)
        e = merged.setdefault(k, {"pop": 0, "sum12": 0, "sum13": 0, "hist12": {}, "hist13": {}, "pairs": {}})
        e["pop"] += p["pop"]
        e["sum12"] += p["sum12"]
        e["sum13"] += p["sum13"]
        for v, c in p["hist12"].items():
            e["hist12"][v] = e["hist12"].get(v, 0) + c
        for v, c in p["hist13"].items():
            e["hist13"][v] = e["hist13"].get(v, 0) + c
        for pr in p["pairs"]:
            key = (pr["12"], pr["13"])
            e["pairs"][key] = e["pairs"].get(key, 0) + pr["cnt"]

chk("profile_keys", set(m1) == set(merged))
for k in sorted(set(m1) & set(merged)):
    a, b = m1[k], merged[k]
    chk(f"prof_pop_{k}", a["pop"] == b["pop"])
    chk(f"prof_sum12_{k}", a["sum12"] == b["sum12"])
    chk(f"prof_sum13_{k}", a["sum13"] == b["sum13"])
    chk(f"prof_hist12_{k}", a["hist12"] == b["hist12"])
    chk(f"prof_hist13_{k}", a["hist13"] == b["hist13"])
    chk(f"prof_pairs_{k}", a["pairs"] == b["pairs"])

# ---- K1349 published profiles (uniform single pair per layer) ----
expected = [
    (9, "dodecad", 566720, 180, 21),
    (9, "nondodecad", 728640, 168, 14),
    (10, "dodecad", 170016, 36, 12),
    (10, "nondodecad", 1700160, 36, 4),
    (11, "dodecad", 30912, 0, 12),
    (11, "nondodecad", 2040192, 6, 1),
    (12, "dodecad", 2576, 0, 12),
    (12, "nonmax_nondodecad", 370944, 0, 1),
    (12, "maximal", 1020096, 1, 0),
]
for k, cls, pop, s12v, s13v in expected:
    e = merged.get((k, cls))
    chk(f"expected_pop_{k}_{cls}", e is not None and e["pop"] == pop)
    chk(f"expected_uniform_{k}_{cls}", e is not None and e["pairs"] == {(s12v, s13v): pop})
chk("profile_layers_exact9", len(merged) == 9)

# ---- incidence identities ----
for k, (cnt12_target, cnt13_target) in {
    9: (1020096 * C[12][9], 30912 * C[13][9]),
    10: (1020096 * C[12][10], 30912 * C[13][10]),
    11: (1020096 * C[12][11], 30912 * C[13][11]),
}.items():
    tot12 = sum(merged[(k, c)]["sum12"] for c in ("dodecad", "nondodecad"))
    tot13 = sum(merged[(k, c)]["sum13"] for c in ("dodecad", "nondodecad"))
    chk(f"identity12_k{k}", tot12 == cnt12_target)
    chk(f"identity13_k{k}", tot13 == cnt13_target)
tot12_12 = sum(merged[(12, c)]["sum12"] for c in ("dodecad", "nonmax_nondodecad", "maximal"))
tot13_12 = sum(merged[(12, c)]["sum13"] for c in ("dodecad", "nonmax_nondodecad", "maximal"))
chk("identity12_k12", tot12_12 == 1020096)
chk("identity13_k12", tot13_12 == 30912 * 13)

# ---- Task 3 ----
t3 = s1["task3"]
chk("t3_dodecad_ext", t3["dodecad_ext_hist"] == {"12": 2576})
chk("t3_nondodecad_ext", t3["nondodecad_ext_hist"] == {"1": 370944})
chk("t3_dodecad_d11", t3["dodecad_d11_hist"] == {"12": 2576})
chk("t3_nondodecad_d11", t3["nondodecad_d11_hist"] == {"1": 370944})
chk("t3_split", 2576 + 370944 == 373520)
chk("t3_bij", t3["bij_pairs"] == 370944 and t3["bij_distinct"] == 370944
    and t3["bij_bad"] == 0 and t3["bij_set_equal"] is True)
chk("t3_ext_vs_tcnt", t3["ext_vs_tcnt_mismatch"] == 0)
chk("d11_extras", s1["d11_extras"] == {"ext_hist": {"13": 30912}, "bad": 0})
chk("s1_crosscheck", s1["crosscheck"]["sup12_mismatch"] == 0 and s1["crosscheck"]["sup13_mismatch"] == 0)

# ---- Task 4 merge ----
pairhist = {}
ihist = {}
histc = {}
classes = {}
agg = {"processed": 0, "imax_ge11": 0, "sum_nmax": 0, "sum_inter": 0}
for d in s2:
    t = d["task4_part"]
    agg["processed"] += t["caps_processed"]
    agg["imax_ge11"] += t["imax_ge11"]
    agg["sum_nmax"] += t["sum_nmax"]
    agg["sum_inter"] += t["sum_inter"]
    for v, c in t["ihist"].items():
        ihist[int(v)] = ihist.get(int(v), 0) + c
    for v, c in t["histc"].items():
        histc[int(v)] = histc.get(int(v), 0) + c
    for e in t["pairhist"]:
        key = (e["imax"], e["nmax"])
        pairhist[key] = pairhist.get(key, 0) + e["cnt"]
    for e in d["classes"]:
        key = (e["imax"], e["nmax"], e["n10"], e["n9"], e["n8"])
        classes[key] = classes.get(key, 0) + e["cnt"]

chk("task4_processed", agg["processed"] == 1020096)
chk("task4_imax_ge11", agg["imax_ge11"] == 0)
chk("task4_single_class", pairhist == {(10, 6): 1020096})
chk("task4_ihist", ihist == {10: 1020096})
chk("task4_classes", classes == {(10, 6, 6, 40, 240): 1020096})
chk("task4_sum_nmax", agg["sum_nmax"] == 1020096 * 6)
chk("task4_sum_inter_vs_stage1", agg["sum_inter"] == s1["crosscheck"]["sum_inter_dod_side"])

# histc: symmetry histc[c] == histc[12-c] (complement pairs of dodecads), zero at 0/1/11/12
chk("task4_histc_symmetry", all(histc.get(c, 0) == histc.get(12 - c, 0) for c in range(0, 13)))
chk("task4_histc_zero", all(histc.get(c, 0) == 0 for c in (0, 1, 11, 12)))
chk("task4_histc_total", sum(histc.values()) == 1020096 * 2576)
percap = {c: histc[c] // 1020096 for c in histc}
chk("task4_histc_divisible", all(histc[c] % 1020096 == 0 for c in histc))
chk("task4_percap_total", sum(percap.values()) == 2576)
chk("task4_percap_sum", sum(c * n for c, n in percap.items()) == agg["sum_inter"] // 1020096)

maxpt = s1["crosscheck"]["maxpt"]
chk("maxpt_total", sum(maxpt) == 1020096 * 12)
chk("maxpt_uniform", all(v == 1020096 * 12 // 24 for v in maxpt))

all_pass = not failures
final = {
    "experiment": "w24-s7-max12-structure-20261128",
    "board_sha256": "1de7ba7bc8875a5f84acae6055ed8042ef74b494c4d12fe7d64d90916bab7892",
    "all_checks_pass": all_pass,
    "n_checks": checks,
    "n_failures": len(failures),
    "failures": failures,
    "task1_maximal12": t1["maximal12"],
    "task3_split": {"dodecad": 2576, "nondodecad": 370944, "total": 373520},
    "profiles": {f"{k}|{cls}": {"pop": e["pop"], "pairs": {f"{a},{b}": c for (a, b), c in e["pairs"].items()}}
                 for (k, cls), e in sorted(merged.items())},
    "task4": {
        "single_class": {"imax": 10, "nmax": 6, "n10": 6, "n9": 40, "n8": 240, "count": 1020096},
        "percap_intersection_hist": percap,
        "sum_inter": agg["sum_inter"],
        "sum_nmax": agg["sum_nmax"],
        "imax_ge11": agg["imax_ge11"],
    },
}
with open(f"{OUT}/final_summary.json", "w") as fo:
    json.dump(final, fo, indent=1)
print(f"assemble: {checks} checks, {len(failures)} failures -> all_checks_pass={all_pass}")
sys.exit(0 if all_pass else 1)
