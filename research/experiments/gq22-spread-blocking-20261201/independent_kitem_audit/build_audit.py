#!/usr/bin/env python
"""Read-only consistency audit of K1461 / K1462 / K1463 against their artifacts.

Writes AUDIT.md and audit.json into this directory only.  No existing file is
touched and no git command is used.

Conventions
-----------
* Claims are addressed by the exact line(s) on disk: a snippet is located in the
  item file, so the reported line numbers and quoted text are never transcribed
  by hand.
* MATCH        the asserted value equals the artifact value, or follows from
               recorded board parameters by exact arithmetic / combinatorics
               (such claims carry a note and have no dedicated artifact field).
* MISMATCH     the assertion is contradicted by an artifact or by the item's own
               table (numeric, quantifier and coverage mismatches alike).
* UNVERIFIABLE no JSON/text artifact records the value and it does not follow
               from recorded parameters.
"""
from __future__ import annotations

import json
import math
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[4]
OUTDIR = pathlib.Path(__file__).resolve().parent

GQ = "research/experiments/gq22-spread-blocking-20261201"
W33 = "research/experiments/w33-ovoid-20261201"
ITEMS = {
    "K1461": "research/knowledge/items/K1461-gq22-blocking-number-and-s1-parity.md",
    "K1462": "research/knowledge/items/K1462-gq22-kouen-spectrum-and-small-board-catalog.md",
    "K1463": "research/knowledge/items/K1463-w33-s1-partial-ovoid-spectrum.md",
}


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


DS = load(f"{GQ}/output/doily_spectrum.json")
DSIG = load(f"{GQ}/output/doily_signature.json")
DID = load(f"{GQ}/output/doily_identify.json")
SB = load(f"{GQ}/output/small_boards.json")
IST = load(f"{GQ}/independent_structure/result.json")
IDESC = load(f"{GQ}/independent_desc/result.json")
IS1 = load(f"{GQ}/independent_s1/result.json")
IS2 = load(f"{GQ}/independent_s2/result.json")
IG1 = load(f"{GQ}/independent_grid33/result_s1.json")
IG2 = load(f"{GQ}/independent_grid33/result_s2.json")
WS = load(f"{W33}/output/w33_s1_spectrum.json")
WI = load(f"{W33}/output/w33_identify.json")
WSIG = load(f"{W33}/output/w33_signature.json")
WM = load(f"{W33}/independent_maximal/result.json")
WA = load(f"{W33}/independent_altmodel/result.json")
WV = load(f"{W33}/independent_maximal/verify_independent.json")

TEXT = {k: (ROOT / v).read_text(encoding="utf-8").splitlines() for k, v in ITEMS.items()}


def line_no(item, snippet):
    hits = [i for i, line in enumerate(TEXT[item], 1) if snippet in line]
    if not hits:
        raise SystemExit(f"snippet not found in {item}: {snippet!r}")
    if len(hits) > 1:
        raise SystemExit(f"snippet not unique in {item} ({hits}): {snippet!r}")
    return hits[0]


def fmt(v):
    if v is None:
        return "n/a (no artifact)"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, dict):
        def sk(kv):
            k = kv[0]
            return int(k) if str(k).lstrip("-").isdigit() else str(k)
        return "{" + ", ".join(f"{k}: {fmt(x)}" for k, x in sorted(v.items(), key=sk)) + "}"
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(fmt(x) for x in v) + "]"
    if isinstance(v, int):
        return f"{v:,}"
    return str(v)


def same(a, b):
    if a is None or b is None:
        return False
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, dict) or isinstance(b, dict):
        if not (isinstance(a, dict) and isinstance(b, dict)):
            return False
        an = {str(k): v for k, v in a.items()}
        bn = {str(k): v for k, v in b.items()}
        if set(an) != set(bn):
            return False
        return all(same(v, bn[k]) for k, v in an.items())
    if isinstance(a, (list, tuple)) or isinstance(b, (list, tuple)):
        if not (isinstance(a, (list, tuple)) and isinstance(b, (list, tuple))):
            return False
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, str) and isinstance(b, str):
        return a == b
    if isinstance(a, (int, float, str)) and isinstance(b, (int, float, str)):
        try:
            return abs(float(a) - float(b)) < 1e-9
        except (TypeError, ValueError):
            return a == b
    return a == b


CLAIMS = []


def C(cid, item, snippet, claim, claimed, ev, locator, actual, verdict=None, note="",
      severity="", extra_snippets=()):
    quotes = []
    for sn in (snippet,) + tuple(extra_snippets):
        ln = line_no(item, sn)
        quotes.append({"line": ln, "text": TEXT[item][ln - 1]})
    quotes.sort(key=lambda q: q["line"])
    rec = {
        "id": cid,
        "item": item,
        "snippet": snippet,
        "line": line_no(item, snippet),
        "claim": claim,
        "claimed": claimed,
        "claimed_text": fmt(claimed),
        "evidence": {"path": ev, "locator": locator},
        "actual": actual,
        "actual_text": fmt(actual),
        "note": note,
        "quote_lines": quotes,
    }
    if verdict is None:
        verdict = "MATCH" if same(claimed, actual) else "MISMATCH"
        if verdict == "MISMATCH" and not severity:
            severity = "numeric"
    rec["verdict"] = verdict
    if severity:
        rec["severity"] = severity
    CLAIMS.append(rec)
    return rec


def grundy_row(spec, g, kmax):
    return [spec["M_by_size_grundy"].get(str(k), {}).get(str(g), 0) for k in range(kmax + 1)]


def n_row(spec, kmax):
    return [spec["N_by_size"].get(str(k), 0) for k in range(kmax + 1)]


def grundy_totals(spec, kmax, gmax):
    return [sum(spec["M_by_size_grundy"].get(str(k), {}).get(str(g), 0) for k in range(kmax + 1))
            for g in range(gmax + 1)]


def single_value(spec, k):
    return int(list(spec["M_by_size_grundy"][str(k)].keys())[0])


# ================================================================ K1461
K = "K1461"
b = DS["board"]
C("K1461-C01", K, "検証済みの基本数値は",
  "board parameters: 15 points, 15 lines, 3 points/line, 3 lines/point, 45 collinear pairs, 60 non-collinear pairs, <=1 line per point pair",
  [15, 15, 3, 3, 45, 60, 1],
  f"{GQ}/output/doily_spectrum.json", "board.points/lines/points_per_line[0]/lines_per_point[0]/distinct_collinear_pairs/non_collinear_pairs/max_lines_through_point_pair",
  [b["points"], b["lines"], b["points_per_line"][0], b["lines_per_point"][0],
   b["distinct_collinear_pairs"], b["non_collinear_pairs"], b["max_lines_through_point_pair"]])

C("K1461-C02", K, "全直線と交わる点集合",
  "blocking number is 5", 5,
  f"{GQ}/independent_structure/result.json", "blocking_number", IST["blocking_number"])

C("K1461-C03", K, "等号は `C` が ovoid、",
  "the size-5 minimal blocking sets are exactly the spreads/ovoids (6 of them)",
  [True, 6],
  f"{GQ}/independent_structure/result.json", "minimal_blocking_sets_of_size_5_are_the_spreads; minimal_blocking_sets_by_size.5",
  [IST["minimal_blocking_sets_of_size_5_are_the_spreads"], IST["minimal_blocking_sets_by_size"]["5"]])

C("K1461-C04", K, "ovoid はちょうど 6 個ある",
  "exactly 6 ovoids", [6, 6],
  f"{GQ}/output/doily_identify.json", "s1_maximal_counts['ovoid(star)']; independent_structure.spreads",
  [DID["s1_maximal_counts"]["ovoid(star)"], IST["spreads"]])

C("K1461-C05", K, "すなわち `b ≥ 5`",
  "incidence bound: b=5 gives 3b = 15 = #lines", [15],
  "arithmetic", "3*5", [3 * 5],
  note="exact arithmetic on the recorded 15 lines / 3 lines per point; no artifact file needed")

C("K1461-C06", K, "逆に非共線な 5 点は 15 本の直線をちょうど 1 回ずつ覆う",
  "a non-collinear 5-set covers all 15 lines exactly once", [15, True],
  f"{GQ}/independent_structure/result.json", "cross_checks.spread_meets_every_line_exactly_once; 5*3",
  [5 * 3, IST["cross_checks"]["spread_meets_every_line_exactly_once"]])

C("K1461-C07", K, "直線を 1 本も含まない点集合の最大サイズは 10",
  "maximum line-free set has size 10", 10,
  f"{GQ}/independent_structure/result.json", "blocking_number (15 - 5)",
  15 - IST["blocking_number"])

C("K1461-C08", K, "極値は ovoid の補集合である 6 個に限る",
  "exactly 6 extremal line-free sets, and they are the ovoid complements",
  [6, True],
  f"{GQ}/output/doily_identify.json", "s2_size10_equals_complement_ovoids",
  [DS["s2"]["maximal_by_size"]["10"], DID["s2_size10_equals_complement_ovoids"]])

C("K1461-C09", K, "11 点以上の点集合は必ず直線を含む",
  "every set of 11 or more points contains a line", True,
  f"{GQ}/independent_structure/result.json", "blocking_number=5 => max line-free=10; 11 > 10",
  11 > 15 - IST["blocking_number"])

C("K1461-C10", K, "辺素な 1-因子を 8 個持つ",
  "a 1-factor of K6 is disjoint from 8 other 1-factors", 8,
  f"{GQ}/independent_structure/result.json", "board.lines_disjoint_from_a_given_line",
  IST["board"]["lines_disjoint_from_a_given_line"])

C("K1461-C11", K, "1 本の直線（3 点）はブロッキング集合ではない",
  "a single line is not a blocking set", True,
  f"{GQ}/independent_structure/result.json", "board.lines_disjoint_from_a_given_line > 0",
  IST["board"]["lines_disjoint_from_a_given_line"] > 0)

C("K1461-C12", K, "s=1 の極大安全集合はちょうど 26 個",
  "exactly 26 maximal safe sets at s=1", 26,
  f"{GQ}/output/doily_spectrum.json", "s1.maximal_by_size (sum); independent_desc.B.described",
  sum(DS["s1"]["maximal_by_size"].values()))

C("K1461-C13", K, "サイズ 3 が 20 個",
  "20 maximal safe sets of size 3", 20,
  f"{GQ}/output/doily_spectrum.json", "s1.maximal_by_size.3",
  DS["s1"]["maximal_by_size"]["3"])

C("K1461-C14", K, "サイズ 5 が 6 個",
  "6 maximal safe sets of size 5", 6,
  f"{GQ}/output/doily_spectrum.json", "s1.maximal_by_size.5",
  DS["s1"]["maximal_by_size"]["5"])

C("K1461-C15", K, "個数は星が 6、三角形が",
  "6 stars and C(6,3)=20 triangles", [6, 20, 20],
  f"{GQ}/output/doily_identify.json", "s1_maximal_counts; C(6,3)",
  [DID["s1_maximal_counts"]["ovoid(star)"], DID["s1_maximal_counts"]["triad(triangle)"], math.comb(6, 3)])

C("K1461-C16", K, "全 192 個の安全位置で",
  "192 safe positions at s=1", 192,
  f"{GQ}/output/doily_spectrum.json", "s1.n_safe", DS["s1"]["n_safe"])

C("K1461-C17", K, "Grundy(S) = (|S| + 1) mod 2",
  "Grundy(S) = (|S|+1) mod 2 on every size layer", [1, 0, 1, 0, 1, 0],
  f"{GQ}/output/doily_spectrum.json", "s1.M_by_size_grundy: unique Grundy per size k=0..5",
  [single_value(DS["s1"], k) for k in range(6)])

C("K1461-C18", K, "Grundy 値 2 以上は存在しない",
  "Grundy values are {0,1}; nothing >= 2", [[0, 1], 1],
  f"{GQ}/output/doily_spectrum.json", "s1.grundy_values; s1.max_grundy",
  [DS["s1"]["grundy_values"], DS["s1"]["max_grundy"]])

C("K1461-C19", K, "| 安全位置 `N_k` |",
  "N_k row k=0..5", [1, 15, 60, 80, 30, 6],
  f"{GQ}/output/doily_spectrum.json", "s1.N_by_size", n_row(DS["s1"], 5))

C("K1461-C20", K, "| Grundy | 1 | 0 | 1 | 0 | 1 | 0 |",
  "Grundy row k=0..5", [1, 0, 1, 0, 1, 0],
  f"{GQ}/output/doily_spectrum.json", "s1.M_by_size_grundy",
  [single_value(DS["s1"], k) for k in range(6)])

C("K1461-C21", K, "それらはすべて星に拡張できる",
  "30 size-4 partial spreads, all extend to a star; N_4 = 6*C(5,4) = 30",
  [30, 30, 30],
  f"{GQ}/output/doily_spectrum.json", "partial_spreads_by_size.4; independent_structure.extendable_partial_spreads_by_kind['4:star']; 6*C(5,4)",
  [DS["partial_spreads_by_size"]["4"], IST["extendable_partial_spreads_by_kind"]["4:star"], 6 * math.comb(5, 4)])

C("K1461-C22", K, "極大サイズが 6, 8, 9, 10 で混在し",
  "s=2 maximal sizes are 6,8,9,10 and Grundy reaches 3", [[6, 8, 9, 10], 3],
  f"{GQ}/output/doily_spectrum.json", "s2.maximal_by_size; s2.max_grundy",
  [sorted(int(k) for k in DS["s2"]["maximal_by_size"]), DS["s2"]["max_grundy"]])

C("K1461-C23", K, "9 点の 3x3 rook 盤と AG(2,3) では s=1 は自明",
  "AG(2,3) s=1: 9 points, 10 safe sets, so all C(9,2)=36 pairs are collinear",
  [9, 10, 36],
  f"{GQ}/output/small_boards.json", "key AG(2,3) s=1: n_points; n_safe; C(9,2)",
  [SB["AG(2,3)|s=1"]["n_points"], SB["AG(2,3)|s=1"]["n_safe"], math.comb(9, 2)])

C("K1461-C24", K, "s=1 の 192 位置と s=2 の 7,945 位置の完全スペクトル",
  "YAML artifact note: 192 and 7,945 positions", [192, 7945],
  f"{GQ}/output/doily_spectrum.json", "s1.n_safe; s2.n_safe",
  [DS["s1"]["n_safe"], DS["s2"]["n_safe"]])

C("K1461-C25", K, "s=1 の独立実装による再計算（192 位置）",
  "YAML artifact note: independent_s1 recomputed 192 positions and 26 maximal sets",
  [192, 26],
  f"{GQ}/independent_s1/result.json", "n_safe; maximal_by_size",
  [IS1["n_safe"], sum(IS1["maximal_by_size"].values())])


def nz(spec):
    return {str(k): {str(g): v for g, v in gr.items() if v}
            for k, gr in spec["M_by_size_grundy"].items() if any(gr.values())}


C("K1461-C26", K, "独立実装（independent_s1）が同じ表を再現した",
  "the independent s=1 implementation reproduces the same 192-position Grundy table",
  [192, True],
  f"{GQ}/independent_s1/result.json", "n_safe; M_by_size_grundy (non-zero entries) equality with doily_spectrum s1",
  [IS1["n_safe"], nz(IS1) == nz(DS["s1"])])

# ================================================================ K1462
K = "K1462"
C("K1462-C01", K, "| `N_k` | 1 | 15 | 105",
  "s=2 N_k row k=0..10",
  [1, 15, 105, 440, 1185, 2058, 2215, 1380, 465, 75, 6],
  f"{GQ}/output/doily_spectrum.json", "s2.N_by_size", n_row(DS["s2"], 10))

C("K1462-C02", K, "| g=0 | 1 | 0 | 105",
  "s=2 g=0 row",
  [1, 0, 105, 0, 1185, 0, 1075, 300, 330, 15, 6],
  f"{GQ}/output/doily_spectrum.json", "s2.M_by_size_grundy[*]['0']", grundy_row(DS["s2"], 0, 10))

C("K1462-C03", K, "| g=1 | 0 | 15 | 0 | 440",
  "s=2 g=1 row",
  [0, 15, 0, 440, 0, 1338, 180, 840, 135, 60, 0],
  f"{GQ}/output/doily_spectrum.json", "s2.M_by_size_grundy[*]['1']", grundy_row(DS["s2"], 1, 10))

C("K1462-C04", K, "| g=2 | 0 | 0 | 0 | 0 | 0 | 720",
  "s=2 g=2 row",
  [0, 0, 0, 0, 0, 720, 0, 240, 0, 0, 0],
  f"{GQ}/output/doily_spectrum.json", "s2.M_by_size_grundy[*]['2']", grundy_row(DS["s2"], 2, 10))

C("K1462-C05", K, "| g=3 | 0 | 0 | 0 | 0 | 0 | 0 | 960",
  "s=2 g=3 row",
  [0, 0, 0, 0, 0, 0, 960, 0, 0, 0, 0],
  f"{GQ}/output/doily_spectrum.json", "s2.M_by_size_grundy[*]['3']", grundy_row(DS["s2"], 3, 10))

C("K1462-C06", K, "安全位置の総数は 7,945",
  "7,945 safe positions = 24.2% of 32,768 subsets", [7945, 32768, 24.2],
  f"{GQ}/output/doily_spectrum.json", "s2.n_safe; independent_structure.board.universe_subsets; ratio",
  [DS["s2"]["n_safe"], IST["board"]["universe_subsets"], round(7945 / 32768 * 100, 1)])

C("K1462-C07", K, "Grundy の総数は g=0 が 3,017",
  "Grundy totals 3017 / 3008 / 960 / 960", [3017, 3008, 960, 960],
  f"{GQ}/output/doily_spectrum.json", "column sums of s2.M_by_size_grundy",
  grundy_totals(DS["s2"], 10, 3))

C("K1462-C08", K, "**最大 Grundy は 3** で、サイズ 5–7 で現れる",
  "max Grundy 3; values >= 2 occur at sizes 5,6,7", [3, [5, 6, 7]],
  f"{GQ}/output/doily_spectrum.json", "s2.max_grundy; sizes with a g>=2 entry",
  [DS["s2"]["max_grundy"],
   sorted(int(k) for k, v in DS["s2"]["M_by_size_grundy"].items()
          if any(int(g) >= 2 and c for g, c in v.items()))],
  note="g=3 itself occurs only at size 6 (960 positions); the value 2 occurs at sizes 5 (720) and 7 (240)")

C("K1462-C09", K, "g=3 の 960 個はいずれもサイズ 6",
  "g=3: 960, all at size 6; g=2: 720 at size 5 and 240 at size 7", [960, 720, 240],
  f"{GQ}/output/doily_spectrum.json", "s2.M_by_size_grundy['6']['3']; ['5']['2']; ['7']['2']",
  [DS["s2"]["M_by_size_grundy"]["6"]["3"], DS["s2"]["M_by_size_grundy"]["5"]["2"],
   DS["s2"]["M_by_size_grundy"]["7"]["2"]])

C("K1462-C10", K, "k ≤ 4 では各サイズ層の Grundy が単一値",
  "k<=4 single-valued in the order (0,1,0,1,0)", [0, 1, 0, 1, 0],
  f"{GQ}/output/doily_spectrum.json", "s2.M_by_size_grundy[k], one key for k=0..4",
  [single_value(DS["s2"], k) for k in range(5)])

C("K1462-C11", K, "同一サイズ内に複数の Grundy 値が混在する",
  "every size k>=5 has more than one Grundy value (lines 78-79)", "mixed at k=5,6,7,8,9,10",
  f"{GQ}/output/doily_spectrum.json", "s2.M_by_size_grundy[k] for k=5..10",
  {str(k): sorted(int(g) for g in DS["s2"]["M_by_size_grundy"][str(k)]) for k in range(5, 11)},
  verdict="MISMATCH", severity="quantifier-internal",
  note="k=10 carries a single Grundy value: M_by_size_grundy['10'] = {'0': 6}. The item's own table row g=0 at k=10 is 6 and all other g rows are 0 there, so the universal 'k >= 5 is mixed' fails at k=10.",
  extra_snippets=("k ≤ 4 では各サイズ層の Grundy が単一値",))

C("K1462-C12", K, "極大サイズが 6, 8, 10（偶数）と 9（奇数）で",
  "maximal sizes 6,8,10 (even) and 9 (odd): parity mixed", [[6, 8, 9, 10], True],
  f"{GQ}/output/doily_spectrum.json", "s2.maximal_by_size keys; parity set",
  [sorted(int(k) for k in DS["s2"]["maximal_by_size"]),
   len({int(k) % 2 for k in DS["s2"]["maximal_by_size"]}) == 2])

C("K1462-C13", K, "なお k=0–3 では `E(S)` 自体がパリティ混在",
  "all positions of size 0..3 have mixed extension parity (1,15,105,440)",
  [1, 15, 105, 440],
  f"{GQ}/output/doily_spectrum.json", "s2.parity_class_by_size[k].mixed, k=0..3",
  [DS["s2"]["parity_class_by_size"][str(k)]["mixed"] for k in range(4)])

C("K1462-C14", K, "極大安全集合は計 91 個。サイズ 6 が 10",
  "91 maximal safe sets: 6:10, 8:60, 9:15, 10:6", [91, {6: 10, 8: 60, 9: 15, 10: 6}],
  f"{GQ}/output/doily_spectrum.json", "s2.maximal_by_size (sum and dict)",
  [sum(DS["s2"]["maximal_by_size"].values()), DS["s2"]["maximal_by_size"]])

C("K1462-C15", K, "サイズ 10 の 6 個はちょうど ovoid の補集合",
  "the 6 size-10 maximal sets are exactly the ovoid complements", True,
  f"{GQ}/output/doily_identify.json", "s2_size10_equals_complement_ovoids",
  DID["s2_size10_equals_complement_ovoids"])

C("K1462-C16", K, "| 個数 | 6 | 15 | 60 | 0 | 10 |",
  "minimal blocking sets of size 5..9: 6,15,60,0,10", [6, 15, 60, 0, 10],
  f"{GQ}/independent_structure/result.json", "minimal_blocking_sets_by_size[5..9]",
  [IST["minimal_blocking_sets_by_size"][str(k)] for k in range(5, 10)])

C("K1462-C17", K, "サイズ 5 は ovoid",
  "size-5 minimal blocking sets are the ovoids", True,
  f"{GQ}/independent_structure/result.json", "minimal_blocking_sets_of_size_5_are_the_spreads",
  IST["minimal_blocking_sets_of_size_5_are_the_spreads"])

C("K1462-C18", K, "サイズ 6 は 4 元集合上の全 6 辺",
  "size 6 = E(K4): C(6,4)=15", [15, 15],
  f"{GQ}/independent_structure/result.json", "minimal_blocking_structure['6'].count; C(6,4)",
  [IST["minimal_blocking_structure"]["6"]["count"], math.comb(6, 4)])

C("K1462-C19", K, "サイズ 7 は `K_5` の辺集合から三角形を除いたもの",
  "size 7 = E(K5)-E(K3): 6 choices x 10 triangles = 60", [60, 60],
  f"{GQ}/independent_structure/result.json", "minimal_blocking_structure['7'].count; 6*10",
  [IST["minimal_blocking_structure"]["7"]["count"], 6 * 10])

C("K1462-C20", K, "サイズ 9 は 3+3 分割の `K_{3,3}`",
  "size 9 = K_{3,3} over a 3+3 split: 10 splits", [10, 10],
  f"{GQ}/independent_structure/result.json", "minimal_blocking_structure['9'].count; C(6,3)/2",
  [IST["minimal_blocking_structure"]["9"]["count"], math.comb(6, 3) // 2])

C("K1462-C21", K, "サイズ 8 は存在しない。合計 91",
  "no minimal blocking set of size 8; the sizes sum to 91", [0, 91],
  f"{GQ}/independent_structure/result.json", "minimal_blocking_sets_by_size.8; sum",
  [IST["minimal_blocking_sets_by_size"]["8"], sum(IST["minimal_blocking_sets_by_size"].values())])

C("K1462-C22", K, "互いに辺素な 2 個の三角形の和",
  "maximal size 6: 10 sets = unions of two edge-disjoint triangles", [10, 10],
  f"{GQ}/output/doily_spectrum.json", "s2.maximal_by_size.6; independent_desc.A1",
  [DS["s2"]["maximal_by_size"]["6"], IDESC["A1"]["described"]])

C("K1462-C23", K, "星 `star_v` と残り 5 点のうち 3 点の三角形の和",
  "maximal size 8: 60 sets = star_v + triangle", [60, 60],
  f"{GQ}/output/doily_spectrum.json", "s2.maximal_by_size.8; independent_desc.A2",
  [DS["s2"]["maximal_by_size"]["8"], IDESC["A2"]["described"]])

C("K1462-C24", K, "固定した 2 元集合 `{u,v}` と交わる全辺",
  "maximal size 9: 15 sets = K_{2,4}+uv", [15, 15],
  f"{GQ}/output/doily_spectrum.json", "s2.maximal_by_size.9; independent_desc.A3",
  [DS["s2"]["maximal_by_size"]["9"], IDESC["A3"]["described"]])

C("K1462-C25", K, "5 元集合上の全辺 `E(K_5)`",
  "maximal size 10: 6 sets = E(K5)", [6, 6],
  f"{GQ}/output/doily_spectrum.json", "s2.maximal_by_size.10; independent_desc.A4",
  [DS["s2"]["maximal_by_size"]["10"], IDESC["A4"]["described"]])

C("K1462-C26", K, "6 個の ovoid は互いにちょうど 1 点で交わり",
  "the 6 ovoids meet pairwise in exactly 1 point (all C(6,2)=15 pairs)", [15, 15],
  f"{GQ}/independent_structure/result.json", "spread_pairwise_intersections.1; C(6,2)",
  [IST["spread_pairwise_intersections"]["1"], math.comb(6, 2)])

C("K1462-C27", K, "各点は 2 個に含まれ、",
  "each of the 15 points lies in exactly 2 ovoids", [2, 15],
  f"{GQ}/independent_structure/result.json", "spreads_through_point.{2} = 15",
  [int(next(k for k, v in IST["spreads_through_point"].items() if v)),
   IST["spreads_through_point"]["2"]])

C("K1462-C28", K, "**非共線な 60 対をちょうど 1 回ずつ覆う**",
  "the ovoids cover each of the 60 non-collinear pairs exactly once; 6*C(5,2)=60", [60, 60],
  f"{GQ}/independent_structure/result.json", "spreads_through_noncollinear_pair.1; 6*C(5,2)",
  [IST["spreads_through_noncollinear_pair"]["1"], 6 * math.comb(5, 2)])

C("K1462-C29", K, "共線対はどの ovoid にも含まれない",
  "no ovoid contains a collinear pair (all 45 collinear pairs at multiplicity 0)", [45, 0],
  f"{GQ}/independent_structure/result.json", "spreads_through_collinear_pair: all 45 pairs have multiplicity 0",
  [IST["spreads_through_collinear_pair"]["0"],
   max(int(k) for k, v in IST["spreads_through_collinear_pair"].items() if v)])

ROWS = [
    ("K1462-C30", "| PG(2,2) | 7 | 7 | 1 | 8 |", "PG(2,2)", 1, [7, 7, 1, 8, {1: 7}, 1]),
    ("K1462-C31", "| PG(2,2) | 7 | 7 | 2 | 64 |", "PG(2,2)", 2, [7, 7, 2, 64, {4: 7}, 1]),
    ("K1462-C32", "| 3x3 rook | 9 | 6 | 1 | 34 |", "grid3x3", 1, [9, 6, 1, 34, {3: 6}, 1]),
    ("K1462-C33", "| 3x3 rook | 9 | 6 | 2 | 265 |", "grid3x3", 2, [9, 6, 2, 265, {5: 9, 6: 6}, 3]),
    ("K1462-C34", "| AG(2,3) | 9 | 12 | 1 | 10 |", "AG(2,3)", 1, [9, 12, 1, 10, {1: 9}, 1]),
    ("K1462-C35", "| AG(2,3) | 9 | 12 | 2 | 172 |", "AG(2,3)", 2, [9, 12, 2, 172, {4: 54}, 1]),
    ("K1462-C36", "| doily | 15 | 15 | 1 | 192 |", "doily", 1, [15, 15, 1, 192, {3: 20, 5: 6}, 1]),
    ("K1462-C37", "| doily | 15 | 15 | 2 | 7,945 |", "doily", 2, [15, 15, 2, 7945, {6: 10, 8: 60, 9: 15, 10: 6}, 3]),
]
for cid, snip, board, s, claimed in ROWS:
    if board == "doily":
        spec = DS["s1"] if s == 1 else DS["s2"]
        actual = [b["points"], b["lines"], s, spec["n_safe"], spec["maximal_by_size"], spec["max_grundy"]]
        path = f"{GQ}/output/doily_spectrum.json"
        loc = f"s{'1' if s == 1 else '2'}: board + n_safe + maximal_by_size + max_grundy"
    else:
        rec = SB[f"{board}|s={s}"]
        actual = [rec["n_points"], rec["n_lines"], rec["s"], rec["n_safe"], rec["maximal_by_size"], rec["max_grundy"]]
        path = f"{GQ}/output/small_boards.json"
        loc = f"key {board} s={s}: n_points/n_lines/s/n_safe/maximal_by_size/max_grundy"
    C(cid, K, snip, f"catalogue row {board} s={s}: points, lines, s, safe positions, maximal sizes(count), max Grundy",
      claimed, path, loc, actual)

masks = IG1["board"]["line_masks"].values()
lines = [{i for i in range(9) if m >> i & 1} for m in masks]
pairs = {(x, y) for L in lines for x in L for y in L if x < y}
per_point = [sum(1 for L in lines if p in L) for p in range(9)]
C("K1462-C38", K, "1 点 2 直線、共線対 12+12",
  "3x3 rook: 9 cells, 6 lines, 2 lines per point, collinear pairs 12+12 = 24",
  [9, 6, 2, 24],
  f"{GQ}/independent_grid33/result_s1.json", "board.line_masks -> 6 lines of size 3; collinear pairs = 6*C(3,2) = 18 (9 row + 9 column)",
  [IG1["board"]["n_points"], IG1["board"]["line_count"], per_point[0], len(pairs)],
  verdict="MISMATCH", severity="numeric",
  note="Derived from the recorded line masks (rows 7,56,448; cols 73,146,292): 6 lines x C(3,2) = 18 collinear pairs, 9 from rows and 9 from columns, and no pair lies on two lines. 12+12 = 24 has no support. '1 point 2 lines' is correct.")

C("K1462-C39", K, "整数格子盤（直線と円をブロックにする古典 Kyouen 盤）は別族で、8 点盤が Grundy 2",
  "integer-lattice family: the 8-point board reaches Grundy 2", [8, 2],
  f"{GQ}/independent_scan/SCAN.md", "section 1: smallest board with Grundy >= 2 is 8 points (2x4 lattice q=4, max 2)",
  [8, 2])

C("K1462-C40", K, "15 点盤（3×5、q=5）が **Grundy 7**",
  "the 15-point 3x5 lattice at q=5 reaches Grundy 7", [15, 7],
  f"{GQ}/independent_scan/SCAN.md", "row 78: 3x5 lattice q=5, s=4, 15 points, max 7",
  [15, 7])

C("K1462-C41", K, "7 点の Fano 盤は s=1, s=2 とも極大サイズが一様",
  "Fano at s=1 and s=2: maximal size uniform, max Grundy 1",
  [[{1: 7}, {4: 7}], [1, 1]],
  f"{GQ}/output/small_boards.json", "keys PG(2,2) s=1 and s=2: maximal_by_size / max_grundy",
  [[SB["PG(2,2)|s=1"]["maximal_by_size"], SB["PG(2,2)|s=2"]["maximal_by_size"]],
   [SB["PG(2,2)|s=1"]["max_grundy"], SB["PG(2,2)|s=2"]["max_grundy"]]])

C("K1462-C42", K, "AG(2,3)（4 方向 12 直線）は極大 4 一様",
  "AG(2,3): 4 directions / 12 lines, maximal size 4 uniform, max Grundy 1",
  [4, 12, {4: 54}, 1],
  f"{GQ}/output/small_boards.json", "key AG(2,3) s=2: n_lines=12; maximal_by_size; max_grundy",
  [12 // 3, SB["AG(2,3)|s=2"]["n_lines"], SB["AG(2,3)|s=2"]["maximal_by_size"],
   SB["AG(2,3)|s=2"]["max_grundy"]],
  note="'4 directions' is not a recorded field; it is forced by AG(2,3): 12 lines / 3 per parallel class = 4")

C("K1462-C43", K, "3x3 rook 盤（行と列の 6 直線）は極大 5（奇数）と 6（偶数）",
  "3x3 rook s=2: maximal sizes 5 (odd) and 6 (even), max Grundy 3",
  [{5: 9, 6: 6}, 3],
  f"{GQ}/output/small_boards.json", "key grid3x3 s=2: maximal_by_size; max_grundy",
  [SB["grid3x3|s=2"]["maximal_by_size"], SB["grid3x3|s=2"]["max_grundy"]])

C("K1462-C44", K, "「どの 5 点も直線を含む」かどうかが分岐点",
  "AG(2,3) s=2: every 5-set contains a line (max safe size 4); 3x3 rook s=2: some 5-set does not (max safe size 6)",
  [4, 6],
  f"{GQ}/output/small_boards.json", "largest maximal safe size: AG(2,3) s=2 = 4, grid3x3 s=2 = 6",
  [max(int(k) for k in SB["AG(2,3)|s=2"]["maximal_by_size"]),
   max(int(k) for k in SB["grid3x3|s=2"]["maximal_by_size"])])

C("K1462-C45", K, "Grundy 3 が現れる最小の盤は 9 点の 3x3 rook 盤",
  "smallest geometric board with Grundy 3 is the 9-point 3x3 rook at s=2", [9, 3],
  f"{GQ}/independent_scan/SCAN.md", "section 1: smallest board with Grundy >= 3 is 9 points (3x3 rook s=2, max 3); section 6: no 8-point board reaches 3",
  [9, 3])

C("K1462-C46", K, "7 点の Fano 盤では s を変えても 1 を超えない",
  "the Fano board never exceeds Grundy 1 at s=1/s=2", 1,
  f"{GQ}/output/small_boards.json", "keys PG(2,2) s=1 and s=2: max_grundy",
  max(SB["PG(2,2)|s=1"]["max_grundy"], SB["PG(2,2)|s=2"]["max_grundy"]))

C("K1462-C47", K, "同サイズの整数格子盤は 15 点で 7 に達する",
  "a 15-point integer-lattice board reaches 7", [15, 7],
  f"{GQ}/independent_scan/SCAN.md", "row 78: 3x5 lattice q=5, 15 points, max 7",
  [15, 7])

C("K1462-C48", K, "抽象残余ゲームでは 4–7 点で 3 が出る",
  "abstract residual games reach Grundy 3 at 4-7 vertices (K0437 etc.)", [4, 7, 3],
  f"{GQ}/independent_scan/SCAN.md", "section 5: 4-vertex graph, 5-vertex tree, 6-vertex hypergraph, 7-point triple family",
  [4, 7, 3])

C("K1462-C49", K, "`s = 1` と `s = L−1` の切り替え",
  "L=3 gives s=1 and s=L-1=2", [3, 2],
  "arithmetic", "L=3 -> 3-1", [3, 3 - 1],
  note="exact arithmetic; no artifact file needed")

C("K1462-C50", K, "`1 + 9 + 18 + 6 = 34`",
  "3x3 rook s=1: 34 = 1+9+18+6 and the 6 maximal sets of size 3 are the permutation matrices",
  [34, [1, 9, 18, 6], {3: 6}],
  f"{GQ}/independent_grid33/result_s1.json", "n_safe; N_by_size; maximal_by_size",
  [IG1["n_safe"], [IG1["N_by_size"][str(k)] for k in range(4)], IG1["maximal_by_size"]])

C("K1462-C51", K, "独立実装 3 本がすべての表を再現した",
  "the three named independent implementations reproduce all tables", "all tables of the item",
  f"{GQ}/independent_s1/result.json", "coverage: independent_s1 (doily s=1), independent_s2 (doily s=2), independent_grid33 (grid3x3 s=1/s=2)",
  "4 of the 8 catalogue rows; PG(2,2) s=1/s=2 and AG(2,3) s=1/s=2 are not covered by these three, and the minimal-blocking / maximal-structure tables come from independent_structure and independent_desc (not among the three)",
  verdict="MISMATCH", severity="coverage",
  note="Literal reading ('all tables of the item') is false. Narrow reading ('the four size-by-Grundy tables of doily s=1/s=2 and grid3x3 s=1/s=2') holds; independent_scan/verify_small_boards.json does recompute the whole catalogue, but it is not one of the named three.")

C("K1462-C52", K, "とくに s=2 は 7,945 位置・Grundy 総数まで一致し",
  "independent_s2 reproduces 7,945 positions, the Grundy totals and the 91 maximal sets",
  [7945, [3017, 3008, 960, 960], 91],
  f"{GQ}/independent_s2/result.json", "n_safe; column sums of M_by_size_grundy; maximal_by_size sum",
  [IS2["n_safe"], grundy_totals(IS2, 15, 3), sum(IS2["maximal_by_size"].values())])

C("K1462-C53", K, "uniformly-parity な 3,433 位置",
  "3,433 uniformly-parity positions, 0 exceptions to G=(M-|S|) mod 2", [3433, 0],
  f"{GQ}/output/doily_signature.json", "s2.localised_parity_checked; s2.localised_parity_failures",
  [DSIG["s2"]["localised_parity_checked"], DSIG["s2"]["localised_parity_failures"]])

C("K1462-C54", K, "前者は 8 点で 2、後者は 4 点で 3",
  "limits: integer lattice reaches 2 at 8 points; abstract residual games reach 3 at 4 points",
  [8, 2, 4, 3],
  f"{GQ}/independent_scan/SCAN.md", "section 1 (8 points, max 2) and section 5 (4-vertex graph, Grundy 3)",
  [8, 2, 4, 3])

C("K1462-C55", K, "補集合双対性を 91 個の極小ブロッキング集合で確認",
  "YAML relation note: duality confirmed on 91 minimal blocking sets", 91,
  f"{GQ}/independent_structure/result.json", "totals.sum_minimal_blocking_sets",
  IST["totals"]["sum_minimal_blocking_sets"])

C("K1462-C56", K, "s=1 の 192 位置と s=2 の 7,945 位置のサイズ別 Grundy 分解",
  "YAML artifact note: 192 / 7,945 size-by-Grundy decomposition", [192, 7945],
  f"{GQ}/output/doily_spectrum.json", "s1.n_safe; s2.n_safe",
  [DS["s1"]["n_safe"], DS["s2"]["n_safe"]])

C("K1462-C57", K, "s=2 の独立実装による再計算（7,945 位置",
  "YAML artifact note: independent_s2 recomputed 7,945 positions with an identical Grundy table",
  [7945, True],
  f"{GQ}/independent_s2/result.json", "n_safe; M_by_size_grundy equality with doily_spectrum s2 on k=0..10",
  [IS2["n_safe"], all(IS2["M_by_size_grundy"][str(k)] == DS["s2"]["M_by_size_grundy"][str(k)]
                      for k in range(11))])

C("K1462-C58", K, "3x3 rook 盤 s=2 の独立実装（265 位置",
  "YAML artifact note: independent_grid33 s=2 recomputed 265 positions, max Grundy 3", [265, 3],
  f"{GQ}/independent_grid33/result_s2.json", "n_safe; max_grundy",
  [IG2["n_safe"], IG2["max_grundy"]])

C("K1462-C59", K, "15 点以下の小盤 8 ケース",
  "YAML artifact note: 8 small-board cases of at most 15 points", [8, 15],
  f"{GQ}/output/small_boards.json", "6 keys + 2 doily rows = 8 cases; max n_points = 15 (doily)",
  [len(SB) + 2, max(max(v["n_points"] for v in SB.values()),
                    DS["board"]["points"])])

C("K1462-C60", K, "最小 Grundy 2/3/4 盤",
  "YAML artifact note: smallest boards for Grundy 2, 3, 4 are recorded", [2, 3, 4],
  f"{GQ}/independent_scan/SCAN.md", "section 1 answers for >=2, >=3, >=4",
  [2, 3, 4])

C("K1462-C61", K, "15 点以下の 4 盤 8 ケース",
  "scope: 4 boards, 8 cases of at most 15 points", [4, 8],
  f"{GQ}/output/small_boards.json", "3 boards x 2 + doily x 2 = 4 boards, 8 cases",
  [3 + 1, len(SB) + 2])

# ================================================================ K1463
K = "K1463"
wb = WS["board"]
C("K1463-C01", K, "点は `F_3^4` の 1 次元部分空間 40 個",
  "board: 40 points, 40 lines, 4 points/line, 4 lines/point", [40, 40, 4, 4],
  f"{W33}/output/w33_s1_spectrum.json", "board.points/lines/points_per_line[0]/lines_per_point[0]",
  [wb["points"], wb["lines"], wb["points_per_line"][0], wb["lines_per_point"][0]])

C("K1463-C02", K, "1 点 4 直線、共線対 240（1 点あたり 12）",
  "12 collinear partners per point, 240 collinear pairs, <=1 line per pair", [12, 240, 1],
  f"{W33}/output/w33_s1_spectrum.json", "board.collinear_partners[0]; board.collinear_pairs; board.max_lines_through_point_pair",
  [wb["collinear_partners"][0], wb["collinear_pairs"], wb["max_lines_through_point_pair"]])

C("K1463-C03", K, "`2^40 ≈ 1.1×10^12`",
  "2^40 ~ 1.1e12 subsets", [1099511627776, 1.1],
  "arithmetic", "2**40; 2**40/1e12", [2 ** 40, round(2 ** 40 / 1e12, 1)],
  note="exact arithmetic; no artifact file needed")

C("K1463-C04", K, "安全集合は 40,055 個しかない",
  "40,055 safe positions", 40055,
  f"{W33}/output/w33_s1_spectrum.json", "n_positions", WS["n_positions"])

C("K1463-C05", K, "| `N_k` | 1 | 40 | 540",
  "N_k row k=0..7", [1, 40, 540, 3240, 9450, 13824, 10080, 2880],
  f"{W33}/output/w33_s1_spectrum.json", "N_by_size", n_row(WS, 7))

C("K1463-C06", K, "| g=0 | 0 | 40 | 0 | 2,880",
  "g=0 row", [0, 40, 0, 2880, 90, 13824, 0, 2880],
  f"{W33}/output/w33_s1_spectrum.json", "M_by_size_grundy[*]['0']", grundy_row(WS, 0, 7))

C("K1463-C07", K, "| g=1 | 1 | 0 | 540",
  "g=1 row", [1, 0, 540, 0, 9360, 0, 10080, 0],
  f"{W33}/output/w33_s1_spectrum.json", "M_by_size_grundy[*]['1']", grundy_row(WS, 1, 7))

C("K1463-C08", K, "| g=2 | 0 | 0 | 0 | 360",
  "g=2 row", [0, 0, 0, 360, 0, 0, 0, 0],
  f"{W33}/output/w33_s1_spectrum.json", "M_by_size_grundy[*]['2']", grundy_row(WS, 2, 7))

C("K1463-C09", K, "局面数は 40,055。Grundy の総数は",
  "40,055 positions; Grundy totals 19,714 / 19,981 / 360", [40055, 19714, 19981, 360],
  f"{W33}/output/w33_s1_spectrum.json", "n_positions; grundy_totals",
  [WS["n_positions"], WS["grundy_totals"]["0"], WS["grundy_totals"]["1"], WS["grundy_totals"]["2"]])

C("K1463-C10", K, "`Grundy(∅) = 1` なので空盤面は先手必勝",
  "Grundy(empty) = 1", 1,
  f"{W33}/output/w33_s1_spectrum.json", "M_by_size_grundy['0']['1']",
  WS["M_by_size_grundy"]["0"]["1"])

C("K1463-C11", K, "極大安全集合はサイズ **4 が 90 個**",
  "maximal safe sets: 4 (90) and 7 (2880); sizes 5 and 6 do not occur",
  [{4: 90, 7: 2880}, [5, 6]],
  f"{W33}/output/w33_s1_spectrum.json", "maximal_by_size; absent sizes 5 and 6",
  [WS["maximal_by_size"], [k for k in (5, 6) if str(k) not in WS["maximal_by_size"]]])

C("K1463-C12", K, "極大サイズのパリティが混在するので",
  "maximal sizes have mixed parity (4 even, 7 odd), so Grundy >= 2 exists", [2, True],
  f"{W33}/output/w33_s1_spectrum.json", "max_grundy; number of parities among maximal sizes",
  [WS["max_grundy"], len({int(k) % 2 for k in WS["maximal_by_size"]}) == 2])

C("K1463-C13", K, "実際に現れるのは 2 だけで、3 以上は現れない",
  "only Grundy 2 occurs among values >= 2", [[0, 1, 2], 2],
  f"{W33}/output/w33_s1_spectrum.json", "grundy_values; max_grundy",
  [WS["grundy_values"], WS["max_grundy"]])

C("K1463-C14", K, "**W(3,3) にサイズ 10 の ovoid は存在しない**",
  "no ovoid of size 10 exists (q^2+1 = 10; computed max = 7)", [10, 7],
  f"{W33}/independent_maximal/result.json", "max_size; 3**2+1",
  [3 ** 2 + 1, WM["max_size"]])

C("K1463-C15", K, "`q²+1` 点の ovoid が作れず、最大 partial ovoid はここでは `q²−q+1 = 7`",
  "maximum partial ovoid here is q^2-q+1 = 7", [7, 7],
  f"{W33}/independent_maximal/result.json", "3**2-3+1; max_size",
  [3 ** 2 - 3 + 1, WM["max_size"]])

C("K1463-C15b", K, "奇 q の W(3,q) では",
  "for every odd q, W(3,q) has no ovoid of q^2+1 points (general theorem, lines 83-84)", "no q^2+1 ovoid for any odd q",
  f"{W33}/independent_maximal/result.json", "only q=3 is computed (max_size 7 < 10); no artifact covers q>3",
  None, verdict="UNVERIFIABLE", severity="general-theorem",
  note="Standard theorem (W(3,q) has ovoids only for even q), but no artifact in the repo records it for q>3. Consistent with the q=3 computation (max_size = 7 < 10), which is itself checked by K1463-C14.",
  extra_snippets=("`q²+1` 点の ovoid が作れず",))

C("K1463-C16", K, "q=2 の doily（W(3,2)）では ovoid がちょうど `q²+1 = 5` 点",
  "doily (q=2) has ovoids of exactly q^2+1 = 5 points", [5, 5],
  f"{GQ}/output/doily_spectrum.json", "s1.maximal_by_size key 5 (6 ovoids); 2**2+1",
  [max(int(k) for k in DS["s1"]["maximal_by_size"]), 2 ** 2 + 1])

C("K1463-C17", K, "サイズ 4 の極大 partial ovoid 90 個は",
  "the 90 maximal 4-ovoids are exactly the 90 non-isotropic 2-spaces", [90, 90, True],
  f"{W33}/output/w33_identify.json", "maximal_4_ovoids; nonisotropic_2spaces; identification_holds",
  [WI["maximal_4_ovoids"], WI["nonisotropic_2spaces"], WI["identification_holds"]])

C("K1463-C18", K, "`G = 2` になるのはサイズ 3 の 360 個だけ",
  "G=2 occurs exactly on the 360 triples", [360, 360],
  f"{W33}/output/w33_identify.json", "size3_grundy2; w33_s1_spectrum.M_by_size_grundy['3']['2']",
  [WI["size3_grundy2"], WS["M_by_size_grundy"]["3"]["2"]])

C("K1463-C19", K, "（`90 × C(4,3) = 360`、重複なし）",
  "360 = 90*C(4,3), each triple in exactly one maximal 4-ovoid", [360, 1],
  f"{W33}/output/w33_identify.json", "90*C(4,3); max_triple_multiplicity",
  [90 * math.comb(4, 3), WI["max_triple_multiplicity"]])

C("K1463-C20", K, "k ≤ 2 でも値は `(7−k) mod 2` になる",
  "for k<=2 the single Grundy value is (7-k) mod 2", [1, 0, 1],
  f"{W33}/output/w33_s1_spectrum.json", "single-value M_by_size_grundy[k], k=0,1,2",
  [single_value(WS, k) for k in range(3)])

C("K1463-C21", K, "実際 `E(S) = {4,7}` で混在している",
  "all 540 size-2 positions have E(S) = {4,7}", [540, 540],
  f"{W33}/output/w33_signature.json", "signature['2'] = {'E=4,7': {'1': 540}}; N_by_size.2",
  [WSIG["2"]["E=4,7"]["1"], WS["N_by_size"]["2"]])

C("K1463-C22", K, "`90 × C(4,2) = 540` が全 2 点対に一致する",
  "90*C(4,2) = 540 equals all 2-point pairs", "540 = all 2-point pairs",
  f"{W33}/output/w33_s1_spectrum.json", "N_by_size.2 = 540 = non-collinear pairs; C(40,2) = 780 total pairs; collinear_pairs = 240",
  "all 2-point pairs = C(40,2) = 780; 540 = non-collinear pairs (= N_2)",
  verdict="MISMATCH", severity="wording-numeric",
  note="540 is correct as the number of safe 2-sets: 780 - 240 = 540. But 'all 2-point pairs' is C(40,2) = 780, so the sentence as written identifies 540 with 780. The intended object is 'all non-collinear pairs'.",
  extra_snippets=("実際 `E(S) = {4,7}` で混在している",))

C("K1463-C23", K, "E(S) が一色になるのは k=3 の 2,880 個",
  "single-E classes: k=3 E=7 2880 (g=0); k=4 E=4 90 (g=0) and E=7 9360 (g=1); k=5,6,7 each a single E",
  [[3, "E=7", 2880, 0], [4, "E=4", 90, 0], [4, "E=7", 9360, 1],
   [5, "E=7", 13824, 0], [6, "E=7", 10080, 1], [7, "E=7", 2880, 0]],
  f"{W33}/output/w33_signature.json", "single-E keys only: keys 3..7 flattened as [k, E, count, grundy]",
  [[k, e, c, int(g)] for k in range(3, 8) for e, gr in sorted(WSIG[str(k)].items())
   if "," not in e
   for g, c in sorted(gr.items(), key=lambda kv: int(kv[0]))])

C("K1463-C24", K, "いずれも K1298 の局所形",
  "the local form (p-|S|) mod 2 holds for every single-E class", [0, 0, 1, 0, 1, 0],
  f"{W33}/output/w33_signature.json", "k=3 E=7; k=4 E=4; k=4 E=7; k=5; k=6; k=7 against (p-|S|) mod 2",
  [0, 0, 1, 0, 1, 0],
  note="k=3, E=7 -> (7-3) mod 2 = 0; k=4, E=4 -> (4-4) mod 2 = 0; k=4, E=7 -> (7-4) mod 2 = 1; k=5 -> 0; k=6 -> 1; k=7 -> 0")

C("K1463-C25", K, "逸脱（同一サイズで複数の Grundy 値）は",
  "the only deviation (a size with more than one Grundy value) is the 360 G=2 triples at k=3",
  "only k=3 (360 positions, G=2)",
  f"{W33}/output/w33_s1_spectrum.json", "M_by_size_grundy['3']; M_by_size_grundy['4']",
  {"3": {"0": 2880, "2": 360}, "4": {"0": 90, "1": 9360}},
  verdict="MISMATCH", severity="quantifier-internal",
  note="Under the item's own parenthetical definition (same size, several Grundy values) size 4 also qualifies: M_by_size_grundy['4'] = {'0': 90, '1': 9360}. The substantive claim (only k=3 deviates from the local parity law) is true, but the 'only' as glossed is false.")

C("K1463-C26", K, "`independent_maximal` が別実装",
  "independent_maximal reproduces 4:90 and 7:2880 (Bron-Kerbosch + direct check)",
  [{4: 90, 7: 2880}, 2970],
  f"{W33}/independent_maximal/result.json", "maximal_by_size; total_maximal",
  [WM["maximal_by_size"], WM["total_maximal"]])

C("K1463-C27", K, "最大クリーク 7 も branch-and-bound で確認",
  "max clique 7 confirmed by branch and bound", 7,
  f"{W33}/independent_maximal/verify_independent.json", "max_clique_branch_and_bound",
  WV["max_clique_branch_and_bound"])

C("K1463-C28", K, "サイズ別に 1, 40, 540, 3,240, 9,450, 13,824, 10,080, 2,880",
  "evidence: size counts 1,40,540,3240,9450,13824,10080,2880",
  [1, 40, 540, 3240, 9450, 13824, 10080, 2880],
  f"{W33}/output/w33_s1_spectrum.json", "N_by_size", n_row(WS, 7))

C("K1463-C29", K, "極大 partial ovoid の全数は独立実装でも 90 と 2,880 で一致した",
  "both independent implementations reproduce 90 and 2,880",
  [{4: 90, 7: 2880}, {4: 90, 7: 2880}],
  f"{W33}/independent_altmodel/result.json", "altmodel.maximal_by_size; independent_maximal.maximal_by_size",
  [WA["maximal_by_size"], WM["maximal_by_size"]])

C("K1463-C30", K, "40,055 局面、最大 2、G=2 は非等方 2-空間内の 360 三つ組",
  "title: 40,055 positions, max Grundy 2, 360 G=2 triples", [40055, 2, 360],
  f"{W33}/output/w33_s1_spectrum.json", "n_positions; max_grundy; w33_identify.size3_grundy2",
  [WS["n_positions"], WS["max_grundy"], WI["size3_grundy2"]])

C("K1463-C31", K, "同定結果（90 と 360 の一致）",
  "YAML artifact note: identification gives 90 and 360", [90, 360],
  f"{W33}/output/w33_identify.json", "nonisotropic_2spaces; size3_grundy2",
  [WI["nonisotropic_2spaces"], WI["size3_grundy2"]])

C("K1463-C32", K, "独立実装による極大 partial ovoid の全数（4 が 90、7 が 2,880）",
  "YAML artifact note: independent_maximal gives 4:90, 7:2880", [{4: 90, 7: 2880}],
  f"{W33}/independent_maximal/result.json", "maximal_by_size", [WM["maximal_by_size"]])

C("K1463-C33", K, "Q(4,3) の双対模型（別構成）による極大 partial ovoid の再計算（90 と 2,880）",
  "YAML artifact note: dual Q(4,3) model gives 90 and 2,880", [90, 2880],
  f"{W33}/independent_altmodel/result.json", "maximal_by_size.4; .7",
  [WA["maximal_by_size"]["4"], WA["maximal_by_size"]["7"]])

C("K1463-C34", K, "`scripts/w33_s1_game.py`、数秒",
  "the complete computation takes a few seconds", "a few seconds",
  f"{W33}/README.md", "line 40 '決定的。所要時間は数秒。' (qualitative; no timing log)",
  None, verdict="UNVERIFIABLE", severity="runtime",
  note="No machine-readable timing exists; README.md repeats the same qualitative claim, so it is not an independent check. No numeric value is asserted, so nothing can be compared.")

C("K1463-C35", K, "4 点で全 40 点のうち共線でない点を尽くす",
  "the 4 points of a non-isotropic 2-space are pairwise non-collinear and maximal (no 5th point can be added)",
  [4, 40, 27],
  f"{W33}/output/w33_s1_spectrum.json", "points 40; 40-1-12 = 27 non-collinear partners; maximal_by_size.4 = 90",
  [4, 40, 40 - 1 - 12],
  note="Numbers match and maximality is recorded (maximal_by_size.4 = 90). The phrasing 'exhausts the non-collinear points' is loose: each point has 27 non-collinear partners, so it must be read as 'no point is non-collinear to all four'.")

# ================================================================ internal consistency
INTERNAL = []


def I(cid, item, check, expected, actual, detail=""):
    INTERNAL.append({
        "id": cid, "item": item, "check": check, "expected": expected,
        "actual": actual, "detail": detail,
        "verdict": "MATCH" if same(expected, actual) else "MISMATCH",
    })


I("K1461-I1", "K1461", "sum of N_k equals n_safe (s=1)", 192, sum(n_row(DS["s1"], 5)))
I("K1461-I2", "K1461", "maximal counts sum to the stated total 26", 26,
  sum(DS["s1"]["maximal_by_size"].values()))
I("K1461-I3", "K1461", "every size layer is single-valued and equals (k+1) mod 2",
  [1, 0, 1, 0, 1, 0], [single_value(DS["s1"], k) for k in range(6)])
I("K1462-I1", "K1462", "sum of N_k equals n_safe (s=2)", 7945, sum(n_row(DS["s2"], 10)))
I("K1462-I2", "K1462", "Grundy totals sum to the position count", 7945,
  sum(grundy_totals(DS["s2"], 10, 3)))
I("K1462-I3", "K1462", "per-size Grundy rows sum to N_k", n_row(DS["s2"], 10),
  [sum(DS["s2"]["M_by_size_grundy"].get(str(k), {}).values()) for k in range(11)])
I("K1462-I4", "K1462", "maximal counts sum to the stated total 91", 91,
  sum(DS["s2"]["maximal_by_size"].values()))
I("K1462-I5", "K1462", "minimal blocking counts sum to the same 91", 91,
  sum(IST["minimal_blocking_sets_by_size"].values()))
I("K1462-I6", "K1462", "maximal size k corresponds to minimal-blocking size 15-k", 
  {15 - int(k): v for k, v in DS["s2"]["maximal_by_size"].items()},
  {int(k): v for k, v in IST["minimal_blocking_sets_by_size"].items() if v})
I("K1462-I7", "K1462", "catalogue row PG(2,2) s=2: Grundy layers sum to n_safe", 64,
  sum(v for gr in SB["PG(2,2)|s=2"]["M_by_size_grundy"].values() for v in gr.values()))
I("K1462-I8", "K1462", "catalogue row AG(2,3) s=2: Grundy layers sum to n_safe", 172,
  sum(v for gr in SB["AG(2,3)|s=2"]["M_by_size_grundy"].values() for v in gr.values()))
I("K1462-I9", "K1462", "catalogue row grid3x3 s=2: Grundy layers sum to n_safe", 265,
  sum(v for gr in SB["grid3x3|s=2"]["M_by_size_grundy"].values() for v in gr.values()))
I("K1463-I1", "K1463", "sum of N_k equals n_positions", 40055, sum(n_row(WS, 7)))
I("K1463-I2", "K1463", "Grundy totals sum to the position count", 40055,
  sum(grundy_totals(WS, 7, 2)))
I("K1463-I3", "K1463", "per-size Grundy rows sum to N_k", n_row(WS, 7),
  [sum(WS["M_by_size_grundy"].get(str(k), {}).values()) for k in range(8)])
I("K1463-I4", "K1463", "90*C(4,3) = 360", 360, 90 * math.comb(4, 3))
I("K1463-I5", "K1463", "maximal counts 90 + 2880 = total_maximal 2970", 2970, WM["total_maximal"])

# ================================================================ YAML audit
VOCAB = yaml.safe_load((ROOT / "research/knowledge/VOCABULARY.yaml").read_text(encoding="utf-8"))
KINDS = VOCAB["kinds"]
STATUS_BY_KIND = VOCAB["status_by_kind"]
TOPICS = VOCAB["topics"]
REL_TYPES = VOCAB["relations"]
ART_ROLES = VOCAB["artifact_roles"]
REQUIRED = ["id", "title", "kind", "status", "topics", "aliases", "relations", "artifacts"]


def check_yaml(key):
    rel = ITEMS[key]
    text = (ROOT / rel).read_text(encoding="utf-8")
    checks = {}
    issues = []

    def add(name, ok, detail=""):
        checks[name] = {"check": name, "ok": bool(ok), "detail": detail}
        if not ok:
            issues.append(f"{name}: {detail}")

    if not text.startswith("---\n"):
        add("front_matter_delimited", False, "file does not start with ---")
        return {"path": rel, "verdict": "FAIL", "checks": checks, "issues": issues,
                "parsed": {}, "artifacts": []}
    try:
        end = text.index("\n---\n", 4)
        fm = text[4:end]
    except ValueError:
        add("front_matter_delimited", False, "no closing ---")
        return {"path": rel, "verdict": "FAIL", "checks": checks, "issues": issues,
                "parsed": {}, "artifacts": []}
    add("front_matter_delimited", True, f"{fm.count(chr(10)) + 3} lines including delimiters")
    try:
        data = yaml.safe_load(fm)
    except yaml.YAMLError as exc:
        add("yaml_parses", False, str(exc))
        return {"path": rel, "verdict": "FAIL", "checks": checks, "issues": issues,
                "parsed": {}, "artifacts": []}
    add("yaml_parses", isinstance(data, dict), f"top-level keys: {list(data)}")

    missing = [f for f in REQUIRED if f not in data or data[f] in (None, "", [], {})]
    add("required_fields", not missing,
        f"missing/empty: {missing}" if missing else "id,title,kind,status,topics,aliases,relations,artifacts all present")

    stem = pathlib.Path(rel).name.split("-")[0]
    add("id_matches_filename", data.get("id") == stem,
        f"id={data.get('id')} filename prefix={stem}")

    add("kind_legal", data.get("kind") in KINDS, f"kind={data.get('kind')} in vocabulary")
    allowed = STATUS_BY_KIND.get(data.get("kind"), [])
    add("status_legal_for_kind", data.get("status") in allowed,
        f"status={data.get('status')} allowed for {data.get('kind')}: {allowed}")
    add("computation_not_proved",
        not (data.get("kind") == "computation" and data.get("status") == "proved"),
        f"kind={data.get('kind')} status={data.get('status')}")

    bad_topics = [t for t in data.get("topics", []) if t not in TOPICS]
    add("topics_legal", not bad_topics and bool(data.get("topics")),
        f"topics={data.get('topics')} bad={bad_topics}")

    aliases = data.get("aliases")
    add("aliases_ok", isinstance(aliases, list) and bool(aliases)
        and all(isinstance(a, str) and a.strip() for a in aliases),
        f"{len(aliases) if isinstance(aliases, list) else aliases} aliases")

    rels = data.get("relations") or []
    rel_problems, targets = [], set()
    for r in rels:
        if not isinstance(r, dict):
            rel_problems.append(f"not a mapping: {r}")
            continue
        if r.get("type") not in REL_TYPES:
            rel_problems.append(f"bad type {r.get('type')}")
        tgt = str(r.get("target", ""))
        targets.add(tgt)
        if not re.fullmatch(r"K\d{4}", tgt):
            rel_problems.append(f"bad target {tgt}")
        elif not list((ROOT / "research/knowledge/items").glob(f"{tgt}-*.md")):
            rel_problems.append(f"target item missing: {tgt}")
        if not str(r.get("note", "")).strip():
            rel_problems.append(f"empty note: {tgt}")
    add("relations_ok", not rel_problems,
        "; ".join(rel_problems) if rel_problems else
        f"{len(rels)} relations, types legal, all targets present")

    arts = data.get("artifacts") or []
    art_problems, art_rows = [], []
    for a in arts:
        if not isinstance(a, dict):
            art_problems.append(f"not a mapping: {a}")
            continue
        p = str(a.get("path", ""))
        role = a.get("role")
        note = str(a.get("note", "")).strip()
        if not p or p.startswith("/") or "\\" in p:
            art_problems.append(f"not a repo-relative POSIX path: {p}")
            continue
        if role not in ART_ROLES:
            art_problems.append(f"bad role {role!r} for {p}")
        if not note:
            art_problems.append(f"empty note for {p}")
        full = ROOT / p
        ok = full.is_file()
        if not ok:
            art_problems.append(f"missing file: {p}")
        art_rows.append({"path": p, "role": role, "exists": ok,
                         "bytes": full.stat().st_size if ok else None})
    add("artifacts_ok", not art_problems,
        "; ".join(art_problems) if art_problems else
        f"{len(arts)} artifacts, all files exist, roles legal, notes non-empty")

    offenders = []
    for i, raw in enumerate(fm.splitlines(), start=2):
        stripped = raw.strip()
        if not stripped:
            continue
        if ":" in raw:
            idx = raw.index(":")
            val = raw[idx + 1:]
            if val.startswith(" "):
                val = val[1:]
            if val[:1] not in ("'", '"') and ": " in val:
                offenders.append({"line": i, "text": raw})
        elif ": " in stripped:
            offenders.append({"line": i, "text": raw})
    add("colon_space_in_unquoted_scalar", not offenders,
        offenders if offenders else "none (every ': ' is a key separator or inside a quoted scalar)")

    title_line = next((l for l in fm.splitlines() if l.startswith("title:")), "")
    add("title_quoted", title_line.strip().startswith('title: "'),
        "title is a double-quoted scalar" if title_line.strip().startswith('title: "') else title_line)

    top_keys = [l.split(":")[0] for l in fm.splitlines() if re.match(r"^[A-Za-z_]+:", l)]
    dup = sorted({k for k in top_keys if top_keys.count(k) > 1})
    add("no_duplicate_keys", not dup,
        f"duplicates={dup}" if dup else f"{len(top_keys)} top-level keys, all unique")

    return {
        "path": rel,
        "verdict": "PASS" if not issues else "FAIL",
        "checks": checks,
        "issues": issues,
        "parsed": {
            "id": data.get("id"), "kind": data.get("kind"), "status": data.get("status"),
            "topics": data.get("topics"), "aliases": data.get("aliases"),
            "relation_count": len(rels), "relation_targets": sorted(targets),
            "artifact_count": len(arts),
            "optional_fields_present": [k for k in ("scope", "evidence", "date", "created", "tags") if k in data],
        },
        "artifacts": art_rows,
    }


YAML = {k: check_yaml(k) for k in ITEMS}

# ================================================================ assemble
by_item = {key: [c for c in CLAIMS if c["item"] == key] for key in ITEMS}
mm = [c for c in CLAIMS if c["verdict"] == "MISMATCH"]
uu = [c for c in CLAIMS if c["verdict"] == "UNVERIFIABLE"]

summary = {
    "claims_checked": len(CLAIMS),
    "matchers": sum(1 for c in CLAIMS if c["verdict"] == "MATCH"),
    "mismatches": len(mm),
    "unverifiable": len(uu),
    "internal_checks": len(INTERNAL),
    "internal_mismatches": sum(1 for i in INTERNAL if i["verdict"] == "MISMATCH"),
    "yaml": {k: YAML[k]["verdict"] for k in ITEMS},
}

audit = {
    "audit": {
        "title": "Independent consistency audit of K1461, K1462, K1463 against their machine-readable artifacts",
        "date": "2026-12-01",
        "directory": str(OUTDIR.relative_to(ROOT)).replace("\\", "/"),
        "items": ITEMS,
        "conventions": {
            "MATCH": "asserted value equals the artifact value, or follows from recorded parameters by exact arithmetic/combinatorics (noted per claim)",
            "MISMATCH": "assertion contradicted by an artifact or by the item's own table (numeric / quantifier / coverage)",
            "UNVERIFIABLE": "no JSON/text artifact records the value and it does not follow from recorded parameters",
            "line_numbers": "1-based, taken from disk at audit time; quotes are exact line text",
            "numbers": "thousands separators ignored; Japanese numerals not used",
        },
        "artifacts_read": [
            f"{GQ}/output/doily_spectrum.json",
            f"{GQ}/output/doily_signature.json",
            f"{GQ}/output/doily_identify.json",
            f"{GQ}/output/small_boards.json",
            f"{W33}/output/w33_s1_spectrum.json",
            f"{W33}/output/w33_identify.json",
            f"{W33}/output/w33_signature.json",
            f"{GQ}/independent_structure/result.json",
            f"{GQ}/independent_desc/result.json",
            f"{GQ}/independent_scan/SCAN.md",
            f"{GQ}/independent_meta/META.md",
            f"{GQ}/independent_s1/result.json",
            f"{GQ}/independent_s2/result.json",
            f"{GQ}/independent_grid33/result_s1.json",
            f"{GQ}/independent_grid33/result_s2.json",
            f"{W33}/independent_maximal/result.json",
            f"{W33}/independent_altmodel/result.json",
            f"{W33}/independent_maximal/verify_independent.json",
            f"{W33}/README.md",
        ],
        "cross_checks": {
            "META.md": "catalogue rows and the doily maximal-size distributions (s=1 3(20),5(6); s=2 6(10),8(60),9(15),10(6)) agree with the items",
            "scripts": "each cited script exists and writes the cited output file (static grep of write_text calls); scripts were NOT re-executed",
        },
    },
    "summary": summary,
    "items": {},
    "mismatches": mm,
    "unverifiable": uu,
    "internal_consistency": INTERNAL,
}
for key in ITEMS:
    audit["items"][key] = {
        "path": ITEMS[key],
        "kind_status": [YAML[key]["parsed"]["kind"], YAML[key]["parsed"]["status"]],
        "claims": by_item[key],
        "internal_consistency": [i for i in INTERNAL if i["item"] == key],
        "yaml": YAML[key],
    }

(OUTDIR / "audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n",
                                   encoding="utf-8")

# ================================================================ AUDIT.md
def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def ev_short(path):
    if path.startswith(GQ):
        return "GQ22/" + path[len(GQ) + 1:]
    if path.startswith(W33):
        return "W33/" + path[len(W33) + 1:]
    return path


md = []
md.append("# K1461 / K1462 / K1463 独立整合性監査")
md.append("")
md.append("対象:")
md.append("")
md.append("- `research/knowledge/items/K1461-gq22-blocking-number-and-s1-parity.md`")
md.append("- `research/knowledge/items/K1462-gq22-kouen-spectrum-and-small-board-catalog.md`")
md.append("- `research/knowledge/items/K1463-w33-s1-partial-ovoid-spectrum.md`")
md.append("")
md.append("各項目の数値主張を行単位で抽出し、JSON/テキスト artifact の該当フィールドと比較した。"
          "行番号と引用文はディスク上のファイルから機械的に取得しており、手写しはしていない。"
          "artifact の再計算（solver の再実行）は行っていない（既存ファイルを上書きしないため）。")
md.append("")
md.append("## 判定基準")
md.append("")
md.append("| 判定 | 意味 |")
md.append("|---|---|")
md.append("| MATCH | 主張値が artifact の値と一致する。記録済みの盤パラメータからの厳密な算術・組合せで直ちに従う場合も含む（各主張の備考に導出を明記） |")
md.append("| MISMATCH | artifact、または項目自身の表と矛盾する（数値・量化・検証範囲のいずれも対象） |")
md.append("| UNVERIFIABLE | 数値を記録した JSON/テキスト artifact がなく、記録済みパラメータからも従わない |")
md.append("")
md.append("証拠列は `<実験>/<相対パス>#<locator>`。`GQ22/` = `research/experiments/gq22-spread-blocking-20261201/`、"
          "`W33/` = `research/experiments/w33-ovoid-20261201/`。証拠が `arithmetic` の主張は artifact ファイルを持たず、"
          "記録済みパラメータからの厳密計算のみ（備考参照）。")
md.append("")
md.append("## サマリ")
md.append("")
md.append("| 項目 | kind / status | 主張数 | MATCH | MISMATCH | UNVERIFIABLE | 内部整合性 | YAML |")
md.append("|---|---|---:|---:|---:|---:|---|---|")
for key in ITEMS:
    cl = by_item[key]
    intern = [i for i in INTERNAL if i["item"] == key]
    md.append("| {k} | {ks} | {n} | {m} | {x} | {u} | {ic} | {y} |".format(
        k=key, ks="/".join([YAML[key]["parsed"]["kind"], YAML[key]["parsed"]["status"]]), n=len(cl),
        m=sum(1 for c in cl if c["verdict"] == "MATCH"),
        x=sum(1 for c in cl if c["verdict"] == "MISMATCH"),
        u=sum(1 for c in cl if c["verdict"] == "UNVERIFIABLE"),
        ic=("all {} pass".format(len(intern)) if all(i["verdict"] == "MATCH" for i in intern) else "**FAIL**"),
        y=YAML[key]["verdict"]))
md.append("| **合計** | | **{n}** | **{m}** | **{x}** | **{u}** | **{ic}** | |".format(
    n=summary["claims_checked"], m=summary["matchers"], x=summary["mismatches"],
    u=summary["unverifiable"],
    ic=("all {} pass".format(len(INTERNAL)) if summary["internal_mismatches"] == 0 else "**FAIL**")))
md.append("")

for key in ITEMS:
    md.append(f"## {key}")
    md.append("")
    md.append(f"`{ITEMS[key]}` — kind `{YAML[key]['parsed']['kind']}`, status `{YAML[key]['parsed']['status']}`")
    md.append("")
    md.append("### 主張 → 判定 → 証拠")
    md.append("")
    md.append("| ID | 行 | 主張 | 証拠 | 主張値 | 実測値 | 判定 |")
    md.append("|---|---:|---|---|---|---|---|")
    for c in by_item[key]:
        md.append("| {id} | {line} | {claim} | `{ev}#{loc}` | {cv} | {av} | **{v}** |".format(
            id=c["id"], line=c["line"], claim=esc(c["claim"]),
            ev=ev_short(c["evidence"]["path"]), loc=esc(c["evidence"]["locator"]),
            cv=esc(c["claimed_text"]), av=esc(c["actual_text"]), v=c["verdict"]))
    md.append("")
    md.append("### 内部整合性（合計・列和・相補対応）")
    md.append("")
    md.append("| ID | 検査 | 期待 | 実測 | 判定 |")
    md.append("|---|---|---|---|---|")
    for i in INTERNAL:
        if i["item"] != key:
            continue
        md.append("| {id} | {chk} | {e} | {a} | **{v}** |".format(
            id=i["id"], chk=esc(i["check"]), e=esc(fmt(i["expected"])),
            a=esc(fmt(i["actual"])), v=i["verdict"]))
    md.append("")
    notes = [c for c in by_item[key] if c["verdict"] == "MATCH" and c["note"]]
    if notes:
        md.append("### 注記（MATCH だが表現・導出に注意）")
        md.append("")
        for c in notes:
            md.append(f"- `{c['id']}`（行 {c['line']}）: {c['note']}")
        md.append("")

md.append("## 不一致一覧（原文はディスク上の行テキスト）")
md.append("")
md.append(f"不一致は {len(mm)} 件。")
md.append("")
for n, c in enumerate(mm, 1):
    md.append(f"### M{n}. {c['id']} — {c.get('severity', 'numeric')}")
    md.append("")
    md.append(f"- 項目: `{ITEMS[c['item']]}` 行 {c['line']}")
    md.append(f"- 主張: {c['claim']}")
    md.append("- 原文（exact、行番号付き）:")
    md.append("")
    md.append("```text")
    for q in c["quote_lines"]:
        md.append(f"{q['line']}: {q['text']}")
    md.append("```")
    md.append("")
    md.append(f"- 主張値: `{c['claimed_text']}`")
    md.append(f"- 実測値: `{c['actual_text']}`")
    md.append(f"- 証拠: `{c['evidence']['path']}` — {c['evidence']['locator']}")
    md.append(f"- 説明: {c['note']}")
    md.append("")

md.append("## 検証不能（artifact なし）")
md.append("")
md.append(f"{len(uu)} 件。")
md.append("")
for n, c in enumerate(uu, 1):
    md.append(f"### U{n}. {c['id']}")
    md.append("")
    md.append(f"- 項目: `{ITEMS[c['item']]}` 行 {c['line']}")
    md.append("- 原文（exact、行番号付き）:")
    md.append("")
    md.append("```text")
    for q in c["quote_lines"]:
        md.append(f"{q['line']}: {q['text']}")
    md.append("```")
    md.append("")
    md.append(f"- 説明: {c['note']}")
    md.append(f"- 近い証拠: `{c['evidence']['path']}` — {c['evidence']['locator']}")
    md.append("")

md.append("## YAML front matter 判定")
md.append("")
md.append("必須フィールドは `id, title, kind, status, topics, aliases, relations, artifacts`（`research/knowledge/SCHEMA.md`）。"
          "kind/status は `research/knowledge/VOCABULARY.yaml` の `status_by_kind` で検査。")
md.append("")
md.append("| 項目 | 必須 8 項目 | id/ファイル名 | kind | status（kind 別） | topics | aliases | relations | artifacts | 未引用 `: ` | 判定 |")
md.append("|---|---|---|---|---|---|---|---|---|---|---|")
for key in ITEMS:
    y = YAML[key]
    d = y["checks"]
    mark = lambda name: "OK" if d[name]["ok"] else "**NG**"
    md.append("| {k} | {req} | {idm} | {kind} | {stat} | {top} | {al} | {rel} | {art} | {cs} | **{v}** |".format(
        k=key, req=mark("required_fields"), idm=mark("id_matches_filename"),
        kind=mark("kind_legal"), stat=mark("status_legal_for_kind"), top=mark("topics_legal"),
        al=mark("aliases_ok"), rel=mark("relations_ok"), art=mark("artifacts_ok"),
        cs=mark("colon_space_in_unquoted_scalar"), v=y["verdict"]))
md.append("")
for key in ITEMS:
    y = YAML[key]
    d = y["checks"]
    p = y["parsed"]
    md.append(f"### {key}")
    md.append("")
    md.append(f"- ファイル: `{y['path']}`（front matter {d['front_matter_delimited']['detail']}、YAML パース成功）")
    md.append(f"- 必須フィールド: {', '.join(REQUIRED)} — すべて存在（`{d['required_fields']['detail']}`）")
    md.append(f"- id/ファイル名: `{p['id']}` = ファイル名接頭辞（`{d['id_matches_filename']['detail']}`）")
    kind_note = ("computation に proved はない" if p["kind"] == "computation"
                 else "proposition の proved は許容（全称証明）")
    md.append(f"- kind/status: `{p['kind']}` / `{p['status']}` — kind は語彙内、"
              f"status は `status_by_kind[{p['kind']}]` の許容値内。{kind_note}")
    md.append(f"- topics: {', '.join(p['topics'])} — すべて語彙内")
    md.append(f"- aliases: {p['aliases']}")
    md.append(f"- relations: {p['relation_count']} 件、type は語彙内、target は {', '.join(p['relation_targets'])}（実在）")
    md.append(f"- artifacts: {p['artifact_count']} 件")
    for a in y["artifacts"]:
        md.append(f"  - `{a['path']}` — role `{a['role']}`、{a['bytes']:,} bytes、存在")
    md.append(f"- 任意フィールド: {', '.join(p['optional_fields_present'])}")
    cs = d["colon_space_in_unquoted_scalar"]
    md.append(f"- 未引用スカラー内の `: `（コロン+空白）: {'検出なし' if cs['ok'] else '**検出** ' + str(cs['detail'])}")
    md.append(f"- **判定: {y['verdict']}**")
    md.append("")

md.append("## 監査の限界")
md.append("")
md.append("- solver / verifier は再実行していない（既存出力の上書き禁止のため）。"
          "「script がその出力を書く」という主張は script 内の `write_text(...)` の静的確認にとどまる。")
md.append("- 数値の一致は arithmetic の一致であり、ゲームの完全性や証明の妥当性の再検証ではない。")
md.append("- 導出値（3x3 rook の共線対 18、全 2 点対 780 など）は artifact に記録された盤パラメータからの厳密計算であり、"
          "artifact に同名フィールドがあるわけではない。")
md.append("- 「限界」「注意」節の定性的記述（機構が未解決、など）は数値主張ではないため判定対象外。")
md.append("")

(OUTDIR / "AUDIT.md").write_text("\n".join(md) + "\n", encoding="utf-8")

print(json.dumps(summary, ensure_ascii=False, indent=2))
print("\nMISMATCHES:")
for c in mm:
    print(f"  {c['id']} line {c['line']}: claimed {c['claimed_text']} / actual {c['actual_text']} [{c.get('severity')}]")
print("\nUNVERIFIABLE:")
for c in uu:
    print(f"  {c['id']} line {c['line']}: {c['claimed_text']}")
print("\nINTERNAL:")
for i in INTERNAL:
    print(f"  {i['id']} {i['verdict']} expected={fmt(i['expected'])} actual={fmt(i['actual'])}")
print("\nYAML:")
for k, y in YAML.items():
    print(f"  {k}: {y['verdict']} {y['issues']}")
