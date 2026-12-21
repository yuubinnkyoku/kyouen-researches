# Reconcile the prediction phase, the two full Grundy implementations and the
# layer-structure census of the W_24 s=4 / s=5 games into one summary JSON.
#
# Inputs (paths relative to the experiment directory):
#   output/predictions.json            prediction phase (pre-DP)
#   output/w24_s{4,5}_stats.txt        full 2^24 mask DP (grundy_dp_full.c)
#   output/w24_s{4,5}_published.txt    2nd implementation (grundy_s_stats_published.c)
#   output/census_w24_s{4,5}.json      layer-structure census (census_w24_s45.c)
#
# Output: output/summary_analysis.json
#
# Usage: python -I analyze_census.py

import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "output")


def load(name):
    with open(os.path.join(OUT, name)) as f:
        return json.load(f)


def parse_stats(name):
    safe = root = misere = None
    size, grundy, gsize = {}, {}, {}
    with open(os.path.join(OUT, name)) as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            if t[0] == "SAFE":
                safe = int(t[1])
            elif t[0] == "ROOT":
                root = int(t[1])
                misere = int(t[2]) if len(t) > 2 else None
            elif t[0] == "SIZE":
                size[int(t[1])] = {"count": int(t[2]), "maximal": int(t[3]), "g0": int(t[4])}
            elif t[0] == "GRUNDY":
                grundy[int(t[1])] = int(t[2])
            elif t[0] == "GSIZE":
                gsize.setdefault(int(t[1]), {})[int(t[2])] = int(t[3])
    return {"safe": safe, "root": root, "misere": misere,
            "size": size, "grundy": grundy, "gsize": gsize}


published = {s: parse_stats(f"w24_s{s}_published.txt") for s in ("4", "5")}
dp = {s: parse_stats(f"w24_s{s}_stats.txt") for s in ("4", "5")}
census = {s: load(f"census_w24_s{s}.json") for s in ("4", "5")}
pred = load("predictions.json")

summary = {"experiment": "w24-s45-game-20261129",
           "board": "W_24 = S(5,8,24), 24 points, 759 octads",
           "game": "position meets every octad in <= s points, move adds one point, normal play"}

# ---- 2-implementation agreement -------------------------------------------
impl = {}
for s in ("4", "5"):
    a, b = dp[s], published[s]
    same = (a["safe"] == b["safe"] and a["size"] == b["size"]
            and a["grundy"] == b["grundy"] and a["gsize"] == b["gsize"]
            and a["root"] == b["root"])
    impl[s] = {"dp_vs_published_all_rows": same,
               "misere_root_win": published[s]["misere"] == 1}
summary["two_implementations"] = impl

# ---- parity law (K1298): G(S) = (tau - |S|) mod 2 --------------------------
parity = {}
tau = {"4": 4, "5": 6}
for s in ("4", "5"):
    ok, values = True, set()
    for k, gd in dp[s]["gsize"].items():
        expect = (tau[s] - k) % 2
        if list(gd) != [expect]:
            ok = False
        values |= set(gd)
    parity[s] = {"rule": f"G = ({tau[s]} - |S|) mod 2", "all_rows_fit": ok,
                 "grundy_values": sorted(values), "root": dp[s]["root"],
                 "gsingle_per_k": all(len(v) == 1 for v in dp[s]["gsize"].values())}
summary["parity_law"] = parity

# ---- published values (K1343) ----------------------------------------------
summary["published_match"] = {
    "s4": {"dp_safe": dp["4"]["safe"], "published_safe": 12951,
           "dp_maximal": dp["4"]["size"][4]["maximal"], "published_maximal": 10626,
           "match": dp["4"]["safe"] == 12951 and dp["4"]["size"][4]["maximal"] == 10626},
    "s5": {"dp_safe": dp["5"]["safe"], "published_safe": 168799,
           "dp_maximal": dp["5"]["size"][6]["maximal"], "published_maximal": 113344,
           "match": dp["5"]["safe"] == 168799 and dp["5"]["size"][6]["maximal"] == 113344},
    "source": "K1343 (design-kyouen-witt-20261125 / witt-s-spectrum-20261125)"}

# ---- layer tables ------------------------------------------------------------
layers = {}
for s in ("4", "5"):
    rows = []
    for L in census[s]["layers"]:
        k = L["k"]
        gval = list(L["g"])[0] if len(L["g"]) == 1 else None
        rows.append({"k": k, "safe": L["safe"], "terminal": L["terminal"],
                     "moves": L["moves"], "g_uniform": gval})
    layers[s] = rows
summary["layers"] = layers

# ---- census checks ------------------------------------------------------------
summary["census_checks"] = {}
for s in ("4", "5"):
    c = census[s]
    checks = {
        "safe_total_recomputed": c["safe_total_recomputed"],
        "safe_total_matches_dp": c["safe_total_recomputed"] == dp[s]["safe"],
        "lambda5_every_5set_in_unique_octad": c["lambda5_bad"] == 0,
        "terminal_popcount_uniform": c["terminal_popcount_bad"] == 0,
        "no_g_split_by_mult": c["g_split_cells_k_mult"] == 0,
        "no_g_split_by_moves": c["g_split_cells_k_moves"] == 0,
    }
    if s == "4":
        checks["family"] = "all 4-point subsets (octad constraint never binds: lambda_5 = 1)"
        checks["family_members_not_terminal"] = c["identification"]["family_members_not_terminal"]
        checks["terminals_outside_family"] = c["identification"]["terminals_outside_family"]
        checks["identification_two_way"] = (checks["family_members_not_terminal"] == 0
                                            and checks["terminals_outside_family"] == 0)
    else:
        checks["family"] = "6-point subsets contained in no octad"
        ident = c["identification"]
        checks["in_octad_six_unique_octad"] = ident["in_octad_containing_octads_hist"] == {"1": 21252}
        checks["in_octad_all_unsafe"] = ident["in_octad_unsafe"] == 21252
        checks["identification_two_way"] = (ident["terminals_inside_family_failure"] == 0
                                            and ident["family_members_not_terminal"] == 0)
        st = c["terminal_structure"]
        checks["f5_uniform_6"] = st["f5_hist"] == {"6": 113344}
        checks["octad_profile_uniform_45_198_285_180_45"] = \
            st["profile_hist_n0_n4"] == {"45,198,285,180,45": 113344}
        checks["dodecad_containment_terminal_uniform_18"] = st["dodecad_hist"] == {"18": 113344}
        checks["dodecad_containment_in_octad_uniform_16"] = st["dodecad_hist_in_octad"] == {"16": 21252}
        checks["clique_partition_cover_bad"] = st["structure_bad"]
        checks["transversal_bad"] = st["transversal_bad"]
        checks["seven_set_coverage_hist"] = c["seven_set_coverage_hist"]
        checks["seven_set_uncovered"] = c["seven_set_uncovered"]
        checks["move_counts_uniform"] = c["move_uniform_per_k"] == {
            "0": 24, "1": 23, "2": 22, "3": 21, "4": 20, "5": 16, "6": 0}
        checks["mult6_uniform_per_layer"] = c["mult_uniform_per_k"] == {
            "0": 113344, "1": 28336, "2": 6160, "3": 1120, "4": 160, "5": 16, "6": 1}
    summary["census_checks"][s] = checks

# ---- prediction ledger ----------------------------------------------------------
summary["prediction_ledger"] = {
    k: {"verdict": v.get("verdict"), "detail": v.get("detail")}
    for k, v in pred["predictions"].items()}
summary["predictions_all_pass_pre_dp"] = pred["all_pass"]
summary["predicted_dp_numbers"] = pred["predicted_dp"]

# ---- verdicts ---------------------------------------------------------------------
allc = summary["census_checks"]
summary["verdicts"] = {
    "predictions_9_all_pass": pred["all_pass"],
    "two_implementations_match": all(impl[s]["dp_vs_published_all_rows"] for s in ("4", "5")),
    "published_counts_reproduced": all(summary["published_match"][x]["match"] for x in ("s4", "s5")),
    "terminal_families_mask_level_identified": all(
        allc[s].get("identification_two_way", False) for s in ("4", "5")),
    "parity_theorem_full_fit": all(parity[s]["all_rows_fit"] and parity[s]["grundy_values"] == [0, 1]
                                   and parity[s]["gsingle_per_k"] for s in ("4", "5")),
    "no_g_split_anywhere": all(allc[s]["no_g_split_by_mult"] and allc[s]["no_g_split_by_moves"]
                               for s in ("4", "5")),
    "structure_predictions_confirmed": all([
        allc["5"]["f5_uniform_6"], allc["5"]["octad_profile_uniform_45_198_285_180_45"],
        allc["5"]["dodecad_containment_terminal_uniform_18"],
        allc["5"]["dodecad_containment_in_octad_uniform_16"],
        allc["5"]["clique_partition_cover_bad"] == 0,
        allc["5"]["transversal_bad"] == 0,
        allc["5"]["seven_set_uncovered"] == 0,
        allc["5"]["mult6_uniform_per_layer"]]),
}

with open(os.path.join(OUT, "summary_analysis.json"), "w") as f:
    json.dump(summary, f, indent=1, sort_keys=True)
print(json.dumps(summary["verdicts"], indent=1))
