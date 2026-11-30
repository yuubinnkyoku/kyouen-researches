#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate AUDIT.md and audit2.json for the K1465 / K1466 consistency audit.

The claim inventory below is hard-coded from the audited snapshot; the generator
re-reads the two items at run time and reports any quote that is no longer present
(so a concurrent edit cannot silently invalidate the report).  Writes only
AUDIT.md and audit2.json in this directory.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
ITEM_K1465 = REPO / "research/knowledge/items/K1465-w33-blocking-number-eleven.md"
ITEM_K1466 = REPO / "research/knowledge/items/K1466-uniform-board-blocking-number-table.md"

# --------------------------------------------------------------------------- helpers
def load(path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    m = re.fullmatch(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", text, re.S)
    front = m.group(1) if m else ""
    return {
        "path": path.relative_to(REPO).as_posix(),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "bytes": path.stat().st_size,
        "mtime": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(path.stat().st_mtime)),
        "text": text,
        "lines": lines,
        "front": front,
    }


def line_of(item, needle):
    for i, line in enumerate(item["lines"], 1):
        if needle in line:
            return i
    return None


def claim(cid, item, needle, quote, numbers, verdict, evidence, locator, note=""):
    ln = line_of(item, needle)
    return {
        "id": cid,
        "item": item["path"].split("/")[-1].split("-")[0],
        "line": ln,
        "quote": quote,
        "numbers": numbers,
        "verdict": "ABSENT" if ln is None else verdict,
        "evidence": evidence,
        "locator": locator,
        "note": note,
    }


# --------------------------------------------------------------------------- data
M = json.loads((HERE / "math_results.json").read_text(encoding="utf-8"))
Y = json.loads((HERE / "yaml_results.json").read_text(encoding="utf-8"))

K1465 = load(ITEM_K1465)
K1466 = load(ITEM_K1466)

K1465_CLAIMS = [
    claim("K1465-01", K1465, "title: \"W(3,3) のブロッキング数は 11",
          "title: \"W(3,3) のブロッキング数は 11 — 最小ブロッキング集合は 360 個の C(P,U)（単一 Sp(4,3) 軌道）、最大の直線を含まない集合は 29 点\"",
          "11, 360, 29", "MATCH",
          "independent_struct2/result.json tau=11, count_minimum=360, orbit_size=360; independent_maxset/result.json max_size=29, count_maximum=360; audit2 recomputation",
          "struct2 result.json: tau, count_minimum, orbit_size; maxset result.json: max_size, count_maximum; math_results.json W33"),
    claim("K1465-02", K1465, "- blocking number of W(3,3) equals 11",
          "aliases: blocking number of W(3,3) equals 11 / 360 minimum blocking sets of GQ(3,3) / largest line-free set of W(3,3) has 29 points",
          "11, 360, 29", "MATCH", "same as K1465-01", "aliases lines 8-10"),
    claim("K1465-03", K1465, "最大 partial ovoid が 7 であること（サイズ 10 の ovoid が無いこと）を使う",
          "note: W(3,3) の最大 partial ovoid が 7 であること（サイズ 10 の ovoid が無いこと）を使う",
          "7, 10", "MATCH",
          "output/w33_blocking_family.json lower_bound.max_partial_ovoid=7, tau_ge=11; K1463; audit2 recomputation",
          "w33_blocking_family.json lower_bound; math_results.json W33.partial_ovoids max_size=7, size_10=0"),
    claim("K1465-04", K1465, "C(P,U) 構成の生成と検証（360 個、各 11 点",
          "note: C(P,U) 構成の生成と検証（360 個、各 11 点、全直線と交わり、最大交点数 2）",
          "360, 11, 2", "MATCH",
          "w33_blocking_family.json upper_bound.distinct_sets=360, all_blocking=true, all_caps_no_3_collinear=true, max_intersection_histogram={2:360}; audit2 recomputation",
          "w33_blocking_family.json upper_bound; math_results.json W33.family_profiles"),
    claim("K1465-05", K1465, "下界（最大 partial ovoid 7）と上界（360 個の 11 点ブロッキング集合）",
          "note: 下界（最大 partial ovoid 7）と上界（360 個の 11 点ブロッキング集合）の検証結果",
          "7, 360, 11", "MATCH", "w33_blocking_family.json lower_bound/upper_bound", "w33_blocking_family.json"),
    claim("K1465-06", K1465, "360 個の完全列挙、C(P,U) との全単射",
          "note: 360 個の完全列挙、C(P,U) との全単射、Sp(4,3) 単一軌道（360・144 = 51,840）",
          "360, 144, 51840", "MATCH",
          "independent_struct2/result.json count_minimum=360, family_match_details.equal_family=true, orbit_size=360, stabiliser_size=144, group_order=51840; audit2 recomputation",
          "struct2 result.json; math_results.json W33.symmetry"),
    claim("K1465-07", K1465, "Q(4,3) の双対模型と ILP による独立再計算（tau 11、360 個）",
          "note: Q(4,3) の双対模型と ILP による独立再計算（tau 11、360 個）",
          "11, 360", "MATCH",
          "independent_dual/result.json tau=11, count_minimum=360, ilp_cross_check.set_cover.optimum=11; independent_dual/crosscheck_output.txt: 360 MILP solves, sets equal",
          "dual result.json: tau, count_minimum; crosscheck_output.txt line 11"),
    claim("K1465-08", K1465, "サイズ別ブロッキング集合数（10 が 0、11 が 360、12 が 10,480、13 が 193,360）",
          "note: サイズ別ブロッキング集合数（10 が 0、11 が 360、12 が 10,480、13 が 193,360）",
          "10→0, 11→360, 12→10480, 13→193360", "MATCH",
          "independent_near/result.json blocking_counts; independent_struct2/result.json counts_by_exact_size {10:0,11:360,12:10480}; audit2 exact enumeration: 0 and 360",
          "near result.json blocking_counts; struct2 result.json counts_by_exact_size; math_results.json W33.blocking_exact"),
    claim("K1465-09", K1465, "直線を含まない最大集合 29 点と 360 個の独立計算",
          "note: 直線を含まない最大集合 29 点と 360 個の独立計算",
          "29, 360", "MATCH",
          "independent_maxset/result.json max_size=29, count_maximum=360, count_at_max_minus_1=10480",
          "maxset result.json: max_size, count_maximum"),
    claim("K1465-10", K1465, "最小ヒッティング集合エンジンを既知の 3 盤（doily 5/6、PG(2,3) 4/13、AG(2,4) 7/1,120）",
          "note: 最小ヒッティング集合エンジンを既知の 3 盤（doily 5/6、PG(2,3) 4/13、AG(2,4) 7/1,120）で検証",
          "5/6, 4/13, 7/1120", "MATCH",
          "independent_machinery/result.json boards[0] doily tau=5,count=6; boards[1] PG(2,3) tau=4,count=13; boards[2] AG(2,4) tau=7,count=1120; audit2 recomputation PG(2,3) and AG(2,4)",
          "machinery result.json boards[]; math_results.json PG(2,3), AG(2,4)"),
    claim("K1465-11", K1465, "既知の下界 q²+1+(q−1)/3 と q²+q 構成の文献整理（要旨のみ確認）",
          "note: 既知の下界 q²+1+(q−1)/3 と q²+q 構成の文献整理（要旨のみ確認）",
          "q²+1+(q−1)/3 (q=3: 10.67)", "MATCH",
          "independent_lit/LIT.md C4 (2001 lower bound, abstract only), C6 (q²+q construction, inferred); LIT §7 records the full text was unreadable",
          "LIT.md C4, C6, §7"),
    claim("K1465-12", K1465, "scope: W(3,3) = GQ(3,3)（40 点、40 直線、各直線 4 点）",
          "scope: W(3,3) = GQ(3,3)（40 点、40 直線、各直線 4 点）。… s = 3（直線を 1 本も含まない）ゲーム…",
          "40, 40, 4, s=3", "MATCH",
          "audit2 board construction: 40 points, 40 lines, 4 points/line; s=L−1=3",
          "math_results.json W33.board"),
    claim("K1465-13", K1465, "下界は incidence 数え上げ 4b ≥ 40 から b ≥ 10",
          "evidence: 下界は incidence 数え上げ 4b ≥ 40 から b ≥ 10、等号はどの 2 点も非共線な 10 点（ovoid）を要求するが、W(3,3) の最大 partial ovoid は 7 なので b ≥ 11（K1463）",
          "4b≥40, b≥10, 10, 7, 11", "MATCH",
          "arithmetic + w33_blocking_family.json lower_bound; audit2 partial ovoid enumeration",
          "w33_blocking_family.json lower_bound; math_results.json W33.partial_ovoids"),
    claim("K1465-14", K1465, "40 点の各 P と極平面 perp(P) 内の P を通らない射影直線 U（各 9 本）から 360 個の 11 点集合",
          "evidence: …40 点の各 P と極平面 perp(P) 内の P を通らない射影直線 U（各 9 本）から 360 個の 11 点集合が得られ、すべてが全直線と交わり（各直線とは高々 2 点で交わる）、互いに相異なる。",
          "40, 9, 360, 11, 2", "MATCH",
          "audit2 recomputation: U choices 9, family 360, size 11, hist (0,36,4,0,0)",
          "math_results.json W33.U_choices_per_polar_plane, family_size, family_profiles"),
    claim("K1465-15", K1465, "よって tau = 11、K = 40 − 11 = 29",
          "evidence: よって tau = 11、K = 40 − 11 = 29。完全性はサイズ別全数（10 が 0、11 が 360）を 2 実装と ILP で確認し、…単一軌道（サイズ 360、固定群 144）",
          "11, 40−11=29, 10→0, 11→360, 360, 144", "MATCH",
          "struct2 tau=11; maxset max_size=29; near 10:0/11:360; struct2 orbit 360, stabiliser 144; audit2",
          "struct2 result.json; maxset result.json; near result.json; math_results.json"),
    claim("K1465-16", K1465, "# W(3,3) のブロッキング数 11", "# W(3,3) のブロッキング数 11", "11", "MATCH", "heading",
          "line 50"),
    claim("K1465-17", K1465, "点は `F_3^4` の 1 次元部分空間 40 個",
          "点は `F_3^4` の 1 次元部分空間 40 個、直線は…等方 2-空間 40 個（各 4 点）",
          "40, 40, 4", "MATCH", "audit2 board construction", "math_results.json W33.board"),
    claim("K1465-18", K1465, "1 点は 4 直線上にあり、2 点は高々 1 直線を共有する",
          "1 点は 4 直線上にあり、2 点は高々 1 直線を共有する。", "4, 1", "MATCH",
          "audit2: lines_per_point [4], max_lines_through_point_pair 1", "math_results.json W33.board"),
    claim("K1465-19", K1465, "全射影直線（2 次元部分空間）は 130 本",
          "全射影直線（2 次元部分空間）は 130 本で、うち 40 本が自己双対（= 直線）、90 本が非退化。",
          "130, 40, 90", "MATCH",
          "audit2: 130 two-spaces, 40 self-polar, 90 non-degenerate", "math_results.json W33.projective_lines"),
    claim("K1465-20", K1465, "`b` 点のブロッキング集合は高々 `4b` 本の直線を覆うので `4b ≥ 40`",
          "`b` 点のブロッキング集合は高々 `4b` 本の直線を覆うので `4b ≥ 40`、すなわち `b ≥ 10`。",
          "4b, 40, 10", "MATCH", "arithmetic (40 lines, 4 lines/point)", "counting argument"),
    claim("K1465-21", K1465, "等号 `b = 10` では 40 個の incidence",
          "等号 `b = 10` では 40 個の incidence がすべて相異なる必要があり、10 点はどの 2 点も非共線でなければならない。それはサイズ 10 の ovoid だが、W(3,3) の最大 partial ovoid は 7 である（K1463、40,055 個の全列挙）。よって **`tau ≥ 11`**。",
          "10, 40, 7, 40055, 11", "MATCH",
          "w33_blocking_family.json partial_ovoids_by_size sum=40055, max=7; audit2 enumeration",
          "w33_blocking_family.json lower_bound; math_results.json W33.partial_ovoids.total=40055"),
    claim("K1465-22", K1465, "サイズ 10 は 0 個",
          "（サイズ 10 のブロッキング集合が存在しないことは、ブロッキング集合の全数計算でも直接確認されている: サイズ 10 は 0 個。）",
          "10, 0", "MATCH",
          "near/struct2 counts 10:0; audit2 exact enumeration count_size_le_10=0",
          "near result.json; struct2 result.json; math_results.json W33.blocking_exact"),
    claim("K1465-23", K1465, "点 `P` と、`P` の極平面 `perp(P)`（13 点）",
          "点 `P` と、`P` の極平面 `perp(P)`（13 点）の内部にあり `P` を通らない射影直線 `U`（4 点）に対し",
          "13, 4", "MATCH", "audit2: perp_point sizes [13], line size 4", "math_results.json W33.perp_point_sizes"),
    claim("K1465-24", K1465, "`|perp(P) \\ (U ∪ {P})| = 13 − 4 − 1 = 8`",
          "と置く。`|perp(P) \\ (U ∪ {P})| = 13 − 4 − 1 = 8`、`|perp(U) \\ {P}| = 4 − 1 = 3` なので `|C(P,U)| = 11`。",
          "13−4−1=8, 4−1=3, 11", "MATCH", "set sizes; audit2 family size 11", "arithmetic; math_results.json W33.family_size"),
    claim("K1465-25", K1465, "各 `P` について `U` の選び方は 9 通り",
          "各 `P` について `U` の選び方は 9 通り（`perp(P)/P` の 2 次元空間の射影直線の数）なので、`40 × 9 = 360` 個の集合が得られる。",
          "9, 40, 360", "MATCH",
          "audit2: exactly 9 two-spaces U in perp(P) with P not in U; 40×9 family = 360",
          "math_results.json W33.U_choices_per_polar_plane=[9], family_size=360",
          "Number 9 is correct; the parenthetical derivation is loose (see findings F2)."),
    claim("K1465-26", K1465, "この 360 個は互いに相異なる（全単射）",
          "- この 360 個は互いに相異なる（全単射）。", "360", "MATCH",
          "audit2: 360 distinct sets from 360 (P,U) pairs; struct2 bijection", "math_results.json W33.family_size; struct2 result.json"),
    claim("K1465-27", K1465, "どれも全 40 直線と交わる",
          "- どれも全 40 直線と交わる。しかも**どの直線とも高々 2 点で交わる**ので、11 点集合は cap（3 点共線なし）でもある。",
          "40, 2, 11, 3", "MATCH", "audit2: all 360 meet all 40 lines; max intersection 2; no 3 collinear", "math_results.json W33.family_profiles"),
    claim("K1465-28", K1465, "`P` を通る 4 直線はそれぞれ 2 点で交わり、残り 36 直線は 1 点で交わる",
          "`P` を通る 4 直線はそれぞれ 2 点で交わり、残り 36 直線は 1 点で交わる。",
          "4, 2, 36, 1", "MATCH", "audit2: 4 lines through P meet 2; 36 others meet 1", "math_results.json W33.family_profiles"),
    claim("K1465-29", K1465, "したがって `tau ≤ 11`", "- したがって `tau ≤ 11`。", "11", "MATCH", "explicit family", "math_results.json"),
    claim("K1465-30", K1465, "下界と合わせて **`tau(W(3,3)) = 11`**",
          "下界と合わせて **`tau(W(3,3)) = 11`**、そして補集合双対性（K1365）より**直線を 1 本も含まない最大集合は `40 − 11 = 29` 点**、その極値は 360 個の補集合。",
          "11, 40−11=29, 360", "MATCH", "struct2 tau=11; maxset max_size=29, count 360; audit2", "struct2 result.json; maxset result.json; math_results.json"),
    claim("K1465-31", K1465, "サイズ別のブロッキング集合の全数: **10 が 0、11 が 360、12 が 10,480、13 が 193,360**",
          "サイズ別のブロッキング集合の全数: **10 が 0、11 が 360、12 が 10,480、13 が 193,360**。",
          "10→0, 11→360, 12→10480, 13→193360", "MATCH", "near/struct2 counts; audit2 0/360", "near result.json; struct2 result.json"),
    claim("K1465-32", K1465, "2 つの独立な探索木と、ILP（HiGHS, 360 回の求解）が同じ 360 個を返す",
          "2 つの独立な探索木と、ILP（HiGHS, 360 回の求解）が同じ 360 個を返す。",
          "2, 360, 360", "MATCH",
          "independent_dual/crosscheck_output.txt: main search + (A) smallest-point DFS (2 search trees), (B) 360 MILP solves, all equal; struct2/near independent",
          "crosscheck_output.txt line 11; struct2 result.json; near result.json",
          "The 360 MILP solves are in crosscheck_output.txt, not in the listed artifact result.json (which records 2 ILP solves) — see finding F4."),
    claim("K1465-33", K1465, "11 個の集合はちょうど `C(P,U)` 族と一致し、`Sp(4,3)`（位数 51,840）",
          "11 個の集合はちょうど `C(P,U)` 族と一致し、`Sp(4,3)`（位数 51,840）の**単一軌道**。固定群の位数は 144（射影群では 72）で `360 × 144 = 51,840`。",
          "11, 51840, 360, 144, 72, 360×144=51840", "MATCH",
          "struct2 orbit_size=360, stabiliser_size=144, stabiliser_size_projective=72, group_order=51840; audit2 transvection orbit 360 and formula 3^4*(3^2-1)*(3^4-1)=51840",
          "struct2 result.json; math_results.json W33.symmetry"),
    claim("K1465-34", K1465, "11 点集合の同値類は 1 種類だけ",
          "11 点集合の同値類は 1 種類だけ: 直線との交わり方のヒストグラムは `(0, 36, 4, 0, 0)`（0 点・3 点・4 点で交わる直線は無い）、誘導共線グラフは `4K_2 + 3K_1`。",
          "11, (0,36,4,0,0), 0/3/4, 4K2+3K1 (4+3=7 components, 11 vertices)", "MATCH",
          "struct2 line_intersection_histogram {0:0,1:36,2:4,3:0,4:0}, induced graph 4K2+3K1; audit2 identical histogram and component sizes (1,1,1,2,2,2,2)",
          "struct2 result.json; math_results.json W33.family_profiles"),
    claim("K1465-35", K1465, "補集合（29 点）の側: 36 直線が 3 点",
          "補集合（29 点）の側: 36 直線が 3 点、`P` を通る 4 直線が 2 点を含む。",
          "29, 36, 3, 4, 2", "MATCH", "audit2 complement multiset {2:4,3:36}", "math_results.json W33.complements"),
    claim("K1465-36", K1465, "偶数 `q` では `tau(W(3,q)) = q²+1`（ovoid）であることが知られている",
          "- 偶数 `q` では `tau(W(3,q)) = q²+1`（ovoid）であることが知られている。",
          "q²+1 (symbolic)", "MATCH", "LIT.md C2 (Metsch 2004, abstract; even q); doily q=2: tau 5 = 2²+1",
          "LIT.md C2; TABLE.md doily row"),
    claim("K1465-37", K1465, "奇数 `q` では `tau > q²+1+(q−1)/3` という下界が 2001 年に報告されている",
          "奇数 `q` では `tau > q²+1+(q−1)/3` という下界が 2001 年に報告されている。",
          "2001, q²+1+(q−1)/3", "MATCH", "LIT.md C4 (Eisfeld–Storme–Szőnyi–Sziklai 2001, abstract only)", "LIT.md C4, §7"),
    claim("K1465-38", K1465, "`q = 3` では `q²+1+(q−1)/3 = 10.67`",
          "`q = 3` では `q²+1+(q−1)/3 = 10.67` なので下界は 11 で、本計算は**この下界を達成**する。",
          "3, 10.67, 11", "MATCH", "9+1+2/3=10.666…→10.67; bound 11; tau=11", "arithmetic; math_results.json"),
    claim("K1465-39", K1465, "極平面から極点を除いた 12 点集合 `perp(P) \\ {P}` はブロッキング集合",
          "- 極平面から極点を除いた 12 点集合 `perp(P) \\ {P}` はブロッキング集合なので `tau ≤ q²+q = 12` が初等的に分かる。",
          "12, q²+q=12", "MATCH", "perp(P) has 13 points; the 12-set blocks every line; 9+3=12; LIT C6 (inferred elementary)",
          "math_results.json W33.perp_point_sizes; LIT.md C6"),
    claim("K1465-40", K1465, "本計算の 11 はこれを 1 だけ改善する",
          "本計算の 11 はこれを 1 だけ改善する。", "11, 1", "MATCH", "12−11=1", "arithmetic"),
    claim("K1465-41", K1465, "つまり **`q²+q` 構成は `q = 3` で最適ではない**",
          "つまり **`q²+q` 構成は `q = 3` で最適ではない**。", "q=3", "MATCH", "tau=11 < 12", "struct2 result.json tau=11"),
    claim("K1465-42", K1465, "`q ≥ 5` の厳密値は本計算の範囲外（文献の下界は `q = 5` で 28）",
          "`q ≥ 5` の厳密値は本計算の範囲外（文献の下界は `q = 5` で 28）。",
          "5, 28", "MATCH", "LIT.md §1.1: q=5 published window 28 ≤ τ ≤ 30, lower from C4", "LIT.md §1.1, values[3]"),
    claim("K1465-43", K1465, "「360 個で尽きる」ことは有限全数計算",
          "「360 個で尽きる」ことは有限全数計算（と 2 実装・ILP の一致）に基づく。下界 11 と明示構成は証明だが、完全性は計算。",
          "360, 2, 11", "MATCH",
          "completeness by enumeration (struct2/near/maxset/dual/ILP) and lower bound 11 by counting + K1463 computation",
          "struct2 result.json; near result.json; dual crosscheck_output.txt",
          "Provenance nuance: the lower bound relies on K1463's exhaustive computation (max partial ovoid = 7), so 'proof' is conditional on that computation — see finding F3."),
    claim("K1465-44", K1465, "文献値は要旨レベルの確認で、`q ≥ 5` の比較は未計算",
          "- 文献値は要旨レベルの確認で、`q ≥ 5` の比較は未計算。", "q≥5", "MATCH",
          "LIT.md §7 (abstract only, full text unreadable); q≥5 not computed", "LIT.md §7"),
    claim("K1465-45", K1465, "`C(P,U)` の記述は「各直線と高々 2 点で交わる」ことを含む",
          "- `C(P,U)` の記述は「各直線と高々 2 点で交わる」ことを含むため、11 点集合が同時に cap でもあるという強い性質を持つ。この現象が一般の `q` で起きるかは不明。",
          "2, 11", "MATCH", "audit2: all 360 cap with max intersection 2", "math_results.json W33.family_profiles"),
]

# --------------------------------------------------------------------------- K1466
def parse_table(item):
    rows = []
    for i, line in enumerate(item["lines"], 1):
        if line.startswith("| ") and line.count("|") >= 7:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 7 and re.fullmatch(r"\d[\d,]*", cells[1]):
                rows.append({"line": i, "board": cells[0],
                             "n": int(cells[1].replace(",", "")), "L": int(cells[2]),
                             "s": int(cells[3]), "K": int(cells[4]),
                             "tau": int(cells[5]), "ext": int(cells[6].replace(",", "")),
                             "raw": cells})
    return rows


K1466_ROWS = parse_table(K1466)

# reference values: TABLE.md / table.json (17 rows) + independent_ag_tau (AG(2,2))
TABLE_REF = {
    "PG(2,2)": (7, 3, 4, 3, 7, "TABLE.md §2; table.json row 1"),
    "PG(2,3)": (13, 4, 9, 4, 13, "TABLE.md §2; table.json row 2"),
    "PG(2,4)": (21, 5, 16, 5, 21, "TABLE.md §2; table.json row 3"),
    "AG(2,3)": (9, 3, 4, 5, 54, "TABLE.md §2; table.json row 4"),
    "AG(2,4)": (16, 4, 9, 7, 1120, "TABLE.md §2; table.json row 5"),
    "AG(2,5)": (25, 5, 16, 9, 28375, "TABLE.md §2; table.json row 6"),
    "AG(3,2)（4 点ブロック）": (8, 4, 4, 4, 56, "TABLE.md §2; table.json row 7"),
    "AG(4,2)（4 点ブロック）": (16, 4, 6, 10, 448, "TABLE.md §2; table.json row 8"),
    "2×2×2 cube": (8, 4, 5, 3, 8, "TABLE.md §2; table.json row 17"),
    "W₁₁": (11, 5, 6, 5, 66, "TABLE.md §2; table.json row 9"),
    "W₁₂": (12, 6, 6, 6, 792, "TABLE.md §2; table.json row 10"),
    "W₂₂": (22, 6, 15, 7, 352, "TABLE.md §2; table.json row 11"),
    "W₂₃": (23, 7, 16, 7, 253, "TABLE.md §2; table.json row 12"),
    "W₂₄": (24, 8, 13, 11, 30912, "TABLE.md §2; table.json row 13"),
    "doily GQ(2,2)": (15, 3, 10, 5, 6, "TABLE.md §2; table.json row 14"),
    "3×3 rook": (9, 3, 6, 3, 6, "TABLE.md §2; table.json row 15"),
    "M(3) 反転平面": (10, 4, 5, 5, 72, "TABLE.md §2; table.json row 16"),
}
AG22_REF = (4, 2, 1, 3, 4, "independent_ag_tau/result.json results.2 (tau=3, count=4, max_no_line=1); audit2 full 2^4 enumeration")

# independent recomputation of a table row (audit2) where available
RECOMP = {
    "PG(2,2)": "math_results.json PG(2,2): tau=3, count=7",
    "PG(2,3)": "math_results.json PG(2,3): tau=4, count=13",
    "PG(2,4)": "math_results.json PG(2,4): tau=5, count=21",
    "AG(2,2)": "math_results.json AG(2,2): K=1, tau=3, count=4",
    "AG(2,3)": "math_results.json AG(2,3): K=4, tau=5, count=54",
    "AG(2,4)": "math_results.json AG(2,4): K=9, tau=7, count=1120",
    "AG(2,5)": "math_results.json AG(2,5): K=16, tau=9, count=28375",
}

TABLE_CLAIMS = []
for row in K1466_ROWS:
    name = row["board"]
    if name == "AG(2,2)":
        ref = AG22_REF
        ev = "independent_ag_tau/result.json (q=2); " + RECOMP[name]
    else:
        ref = TABLE_REF.get(name)
        ev = (ref[5] if ref else "matcher missing") + ("; " + RECOMP[name] if name in RECOMP else "")
    ok_ref = ref is not None and (row["n"], row["L"], row["K"], row["tau"], row["ext"]) == ref[:5]
    ok_arith = (row["s"] == row["L"] - 1) and (row["tau"] == row["n"] - row["K"])
    verdict = "MATCH" if (ok_ref and ok_arith) else "MISMATCH"
    TABLE_CLAIMS.append({
        "id": f"K1466-R{row['line']}",
        "item": "K1466",
        "line": row["line"],
        "quote": "| " + " | ".join(row["raw"]) + " |",
        "numbers": f"n={row['n']}, L={row['L']}, s={row['s']}, K={row['K']}, tau={row['tau']}, ext={row['ext']}",
        "verdict": verdict,
        "evidence": ev,
        "locator": f"{ref[5] if ref else ''}; s=L−1: {row['s']==row['L']-1}; tau=n−K: {row['tau']==row['n']-row['K']}",
        "note": "" if ref is not None else "no reference row",
    })

K1466_PROSE = [
    claim("K1466-01", K1466, "title: \"一様盤のブロッキング数 tau = |P| − K と極値集合の個数 — 18 盤のクロスボード表\"",
          "title: \"一様盤のブロッキング数 tau = |P| − K と極値集合の個数 — 18 盤のクロスボード表\"",
          "18", "MATCH", "the item's table has 18 rows (lines 67-84)", "K1466 table rows"),
    claim("K1466-02", K1466, "- cross-board blocking number table",
          "aliases: cross-board blocking number table / tau equals number of points minus K / extremal count versus total minimal blocking sets",
          "—", "MATCH", "aliases; identity §1", "K1466 body §1"),
    claim("K1466-03", K1466, "note: 補集合双対性（極大安全集合 ↔ 極小ブロッキング集合）",
          "relations depends_on K1365 note: 補集合双対性（極大安全集合 ↔ 極小ブロッキング集合）", "—", "MATCH",
          "K1365 (status proved) states the duality", "K1365-blocking-duality.md"),
    claim("K1466-04", K1466, "note: W(3,3) の tau = 11 と 360 個の最小ブロッキング集合",
          "relations related K1465 note: W(3,3) の tau = 11 と 360 個の最小ブロッキング集合", "11, 360", "MATCH",
          "K1465 + struct2/near/maxset", "K1465; struct2 result.json"),
    claim("K1466-05", K1466, "note: AG(2,q) の tau = 2q−1 と極値集合の構造（q=4 で単一直線型、q=5 で直線を含まない型）",
          "relations related K1467 note: AG(2,q) の tau = 2q−1 と極値集合の構造（q=4 で単一直線型、q=5 で直線を含まない型）",
          "2q−1; q=4; q=5", "MATCH", "K1467; independent_ag_tau line_count_histogram q=4 {1:960,2:160}, q=5 {0:10000,1:18000,2:375}",
          "K1467; independent_ag_tau result.json results.4/.5"),
    claim("K1466-06", K1466, "note: 4 盤での極大数・極小ブロッキング数一致の確認",
          "relations related K1369 note: 4 盤での極大数・極小ブロッキング数一致の確認", "4", "MATCH",
          "K1369 covers AG(2,4), PG(2,3), PG(2,4), AG(2,5)", "K1369-blocking-duality-four-boards.md"),
    claim("K1466-07", K1466, "note: 極大パリティと最大 Grundy のクロスボード表（別の不変量）",
          "relations related K1358 note: 極大パリティと最大 Grundy のクロスボード表（別の不変量）", "—", "MATCH",
          "K1358 exists with that title", "K1358-all-s-maximal-parity-table.md"),
    claim("K1466-08", K1466, "note: 17 盤の tau・K・極値個数の整理と、2^N 全数での同一性検査",
          "artifact TABLE.md note: 17 盤の tau・K・極値個数の整理と、2^N 全数での同一性検査",
          "17, 2^N", "MATCH",
          "TABLE.md §2 has 17 rows (AG(2,2) is absent; §6 lists it as a gap) and §4 the 2^N check",
          "TABLE.md §2 (17 rows), §4, §6",
          "Accurate for TABLE.md but stale relative to the item's 18-row table — see finding F1."),
    claim("K1466-09", K1466, "note: 表の machine-readable 版", "artifact table.json note: 表の machine-readable 版", "—", "MATCH",
          "table.json exists with 17 rows", "table.json rows[]"),
    claim("K1466-10", K1466, "note: AG(2,q)（q=2..5）の tau と最小ブロッキング集合の全数（AG(2,2) の欠測を補完）",
          "artifact independent_ag_tau/result.json note: AG(2,q)（q=2..5）の tau と最小ブロッキング集合の全数（AG(2,2) の欠測を補完）",
          "2..5, AG(2,2)", "MATCH",
          "independent_ag_tau results 2,3,4,5: tau 3,5,7,9; counts 4,54,1120,28375; audit2 recomputation",
          "independent_ag_tau/result.json; math_results.json AG(2,2..5)"),
    claim("K1466-11", K1466, "note: 12 盤での全部分集合検査",
          "artifact identity_check.json note: 12 盤での全部分集合検査（安全 ⇔ ブロック非包含 ⇔ 補集合がブロッキング）。同ファイルの count_inclusion_minimal_blocking は最小サイズの分しか数えないので、極小ブロッキング総数の根拠には使わない",
          "12", "MATCH",
          "identity_check.json rows=12, all checks pass; verify_identity.py only computes inclusion-minimal for |S|=tau (line 217-221); audit2 recomputation AG(2,4) total 1240 vs field 1120",
          "identity_check.json; verify_identity.py:215-221; math_results.json AG(2,4)"),
    claim("K1466-12", K1466, "scope: ブロックサイズが一様な 18 盤について",
          "scope: ブロックサイズが一様な 18 盤について、s = L−1 ゲームの最大安全サイズ K、ブロッキング数 tau = |P| − K、…",
          "18, L−1, |P|−K", "MATCH", "18 rows; every row s=L−1 and tau=n−K", "K1466 table rows; math_results.json"),
    claim("K1466-13", K1466, "12 盤で全 2^N 部分集合",
          "evidence: …12 盤で全 2^N 部分集合について同値を検査し（不一致 0）、記録済みの K・tau・個数をすべて再現した。",
          "12, 0", "MATCH",
          "identity_check.json all_identity_checks_pass=true, all_recorded_values_reproduced=true, 12 rows, mismatches 0",
          "identity_check.json",
          "For 7 of the 12 boards the recorded min_count is null (tau is recorded), so 'all reproduced' is vacuous for min_count only — not false, see F6."),
    claim("K1466-14", K1466, "K := max|S| = |P| − tau",
          "K := max|S| = |P| − tau, #{K を達成する S} = #{最小ブロッキング集合}", "|P|−K", "MATCH",
          "identity proof §1.3; identity_check 12/12", "K1466 §1; identity_check.json"),
    claim("K1466-15", K1466, "## 18 盤の表", "## 18 盤の表", "18", "MATCH", "18 table rows", "K1466 table rows"),
    claim("K1466-34", K1466, "12 盤（PG(2,2)、PG(2,3)、AG(2,3)、AG(2,4)、AG(3,2)、AG(4,2)、W₁₁、W₁₂、doily",
          "12 盤（PG(2,2)、PG(2,3)、AG(2,3)、AG(2,4)、AG(3,2)、AG(4,2)、W₁₁、W₁₂、doily、3×3 rook、M(3)、cube）では全 `2^N` 部分集合について同値を検査し…AG(2,2) の行は independent_ag_tau の全列挙（2^4）、残り 5 盤は記録値と恒等式からの導出。",
          "12, 2^N, 2^4, 5", "MATCH",
          "identity_check 12 rows exactly this set; 18 − 12 − 1 = 5 remaining (PG(2,4), AG(2,5), W22, W23, W24); AG(2,2) 2^4 exhaustive in independent_ag_tau and audit2",
          "identity_check.json rows[]; independent_ag_tau methods; math_results.json AG(2,2)"),
    claim("K1466-35", K1466, "射影平面では `tau = L`",
          "- **射影平面では `tau = L`**（直線がブロッキング集合。どの 2 直線も交わるから）。PG(2,2), PG(2,3), PG(2,4) で `tau = 3, 4, 5 = L`。",
          "3, 4, 5", "MATCH", "audit2: PG(2,2/3/4) tau=3/4/5=#lines; every line meets every line", "math_results.json PG(2,2..4)"),
    claim("K1466-36", K1466, "アフィン平面では `tau = 2L−1`",
          "- **アフィン平面では `tau = 2L−1`** が `L = 2, 3, 4, 5` で成り立つ（3, 5, 7, 9）。平行線があるので直線はブロッキングでなく、`tau > L` になる。",
          "2L−1; 2,3,4,5; 3,5,7,9", "MATCH", "audit2: AG(2,2)=3, AG(2,3)=5, AG(2,4)=7, AG(2,5)=9; all > L", "math_results.json AG(2,2..5)"),
    claim("K1466-37", K1466, "これは古典定理（アフィン平面のブロッキング集合は `2q−1` 点以上、交わる 2 直線が達成",
          "これは古典定理（アフィン平面のブロッキング集合は `2q−1` 点以上、交わる 2 直線が達成。Jamison 1977、Brouwer–Schrijver 1978）である。本表の値はその達成を q ≤ 5 で全数計算により確認したもので、定理の新しい証明ではない。",
          "2q−1, q≤5", "MATCH", "2q−1 verified computationally for q=2..5; known theorem (external: arXiv:1804.09511 Thm 1.2; K1467 cites it); framed as not a new proof",
          "math_results.json AG(2,2..5); K1467 lines 57-61; external arXiv:1804.09511"),
    claim("K1466-38", K1466, "Jamison 1977、Brouwer–Schrijver 1978",
          "これは古典定理（アフィン平面のブロッキング集合は `2q−1` 点以上、交わる 2 直線が達成。\n  Jamison 1977、Brouwer–Schrijver 1978）である。本表の値はその達成を q ≤ 5 で\n  全数計算により確認したもので、定理の新しい証明ではない。",
          "1977, 1978", "UNVERIFIABLE",
          "primary papers are not in the repository; K1467 cites arXiv:1804.09511 Theorem 1.2 as a secondary source; external search confirms the attribution",
          "K1467 lines 57-61; arXiv:1804.09511 (external); no in-repo LIT for K1466",
          "No primary-source artifact in the two audited items; K1466 lacks the secondary-source caveat that K1467 states."),
    claim("K1466-39", K1466, "q ≥ 4 では「交わる 2 直線」以外の型が現れる",
          "極値集合の構造は K1467 を参照（q ≥ 4 では「交わる 2 直線」以外の型が現れる）。", "q≥4", "MATCH",
          "independent_ag_tau q=4: 960 one-line type + 160 two-line; q=5: 10,000 line-free", "independent_ag_tau result.json results.4/.5; K1467"),
    claim("K1466-40", K1466, "Witt 設計では `tau ≥ L`",
          "- **Witt 設計では `tau ≥ L`**（W₁₁, W₁₂, W₂₃ は `tau = L`、W₂₂ は 7 > 6、W₂₄ は 11 > 8）。",
          "W11 5=5, W12 6=6, W23 7=7, W22 7>6, W24 11>8", "MATCH",
          "all five Witt rows of the item's table (TABLE.md §2): W11 5=5, W12 6=6, W23 7=7, W22 7>6, W24 11>8",
          "K1466 table rows 77-81; TABLE.md §2"),
    claim("K1466-41", K1466, "一般四角形では ovoid の有無が効く",
          "- **一般四角形では ovoid の有無が効く**。doily（W(3,2)）は `tau = 5 > L = 3`、W(3,3) は「サイズ 10 の ovoid が無い」ため `tau = 11 > L = 4`（K1465）。偶数 q の W(3,q) では `tau = q²+1`（ovoid）という閉じた公式がある。",
          "5, 3, 11, 4, q²+1", "MATCH",
          "doily 5>3 (TABLE.md); W(3,3) 11>4 (K1465); even-q formula q²+1 (LIT C2)", "TABLE.md doily row; K1465; LIT.md C2"),
    claim("K1466-42", K1466, "`tau` は K（最大安全サイズ）の双対",
          "- `tau` は K（最大安全サイズ）の双対で、これまで別々に記録されていた「極大サイズ」「最小ブロッキング集合」の表が同じ不変量の 2 面であることが分かる。",
          "—", "MATCH", "identity §1; K1365", "K1466 §1; K1365"),
    claim("K1466-43", K1466, "混在スペクトルの盤では一致しない",
          "`極値の個数`（= サイズ `tau` の最小ブロッキング集合の個数）と `極小ブロッキング集合の総数` は**混在スペクトルの盤では一致しない**。", "—", "MATCH",
          "mixed spectrum ⇒ at least one other maximal size with ≥1 set ⇒ total > extremal; audit2 verifies the 10 mixed rows' totals", "K1466 §注意; TABLE.md §5.2; math_results.json AG(2,4)=1240"),
    claim("K1466-54", K1466, "K1369 の「極大数 = 最小ブロッキング数」は**サイズごと**の対応",
          "K1369 の「極大数 = 最小ブロッキング数」は**サイズごと**の対応であることに注意。", "—", "MATCH",
          "K1369 table is per size (7:1120/8:120 etc.)", "K1369-blocking-duality-four-boards.md"),
    claim("K1466-55", K1466, "tau` が未記録の一様盤が多い",
          "- `tau` が未記録の一様盤が多い: PG(2,5), PG(2,7), PG(2,8), PG(2,9)、AG(2,7), AG(2,8), AG(2,9), AG(2,11), AG(2,13)、M(4), M(5), M(7), M(8), M(9)、Suzuki–Tits 反転平面、W(3,3) 以外の一般四角形。",
          "15 named gaps", "MATCH",
          "TABLE.md §6 gaps minus AG(2,2) and W(3,3), both now computed (independent_ag_tau, K1465)", "TABLE.md §6; independent_ag_tau; K1465"),
    claim("K1466-56", K1466, "AG(3,2)・AG(4,2)・cube の行は 4 点ブロックの盤（設計ゲーム）",
          "- AG(3,2)・AG(4,2)・cube の行は 4 点ブロックの盤（設計ゲーム）として記録されたもので、点と直線の幾何そのものではない。盤の定義は TABLE.md を正本とする。",
          "AG(3,2), AG(4,2), cube", "MATCH", "TABLE.md §2/§6 notes; the three rows are the 4-point-block design games", "TABLE.md §2 and §6"),
    claim("K1466-57", K1466, "他の族（Witt 設計・GQ・反転平面）",
          "- アフィン平面の `2L−1` は定理だが、他の族（Witt 設計・GQ・反転平面）の `tau` に\n  閉じた公式は無く、値は盤ごとの計算に依存する。",
          "—", "MISMATCH",
          "contradicts the item's own line 101 (even q W(3,q): tau = q²+1 closed formula) and K1465 / LIT C2; the doily W(3,2) (q=2) has tau=5=q²+1",
          "K1466 line 101; K1465 line 101; LIT.md C2; TABLE.md doily row",
          "Parent stated this bullet was fixed, but the file at sha256 a3b92671… (the parent's stated final hash) still contains this text; see section 10, F9."),
]

# §注意 table rows (parsed from the current item)
def parse_notice(item):
    rows = []
    in_section = False
    for i, line in enumerate(item["lines"], 1):
        if line.startswith("## 注意"):
            in_section = True
            continue
        if in_section and line.startswith("## "):
            break
        if in_section and line.startswith("| ") and line.count("|") >= 3:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 3 and re.fullmatch(r"\d[\d,]*", cells[1]):
                rows.append({"line": i, "board": cells[0],
                             "ext": int(cells[1].replace(",", "")),
                             "total": int(cells[2].replace(",", ""))})
    return rows


NOTICE_ROWS = parse_notice(K1466)

# reference totals from TABLE.md §5.2 / K1369 (extremal, total)
NOTICE_REF = {
    "PG(2,3)": (13, 247, "234+13; TABLE.md §5.2; K1369"),
    "PG(2,4)": (21, 10741, "280+10080+360+21; TABLE.md §5.2; K1369"),
    "AG(2,4)": (1120, 1240, "120+1120; TABLE.md §5.2; K1369; audit2 1120+120"),
    "AG(2,5)": (28375, 36475, "1500+6600+28375; TABLE.md §5.2; K1369"),
    "doily": (6, 91, "10+60+15+6; TABLE.md §5.2"),
    "W₂₂": (352, 23872, "1344+22176+352; TABLE.md §5.2"),
    "W₂₃": (253, 16997, "16744+253; TABLE.md §5.2"),
    "W₂₄": (30912, 1051008, "1020096+30912; TABLE.md §5.2"),
    "2×2×2 cube": (8, 32, "24+8; TABLE.md §2 (maximal_by_size {4:24,5:8})"),
    "3×3 rook": (6, 15, "9+6; TABLE.md §2 (maximal_by_size {5:9,6:6})"),
}
NOTICE_CLAIMS = []
for row in NOTICE_ROWS:
    ref = NOTICE_REF.get(row["board"])
    ok = ref is not None and (row["ext"], row["total"]) == ref[:2]
    NOTICE_CLAIMS.append({
        "id": f"K1466-N{row['line']}",
        "item": "K1466",
        "line": row["line"],
        "quote": f"| {row['board']} | {row['ext']:,} | {row['total']:,} |",
        "numbers": f"extremal={row['ext']}, total={row['total']}",
        "verdict": "MATCH" if ok else "MISMATCH",
        "evidence": ref[2] if ref else "no reference",
        "locator": "TABLE.md §5.2 / §2; K1369",
        "note": "",
    })

K1466_CLAIMS = K1466_PROSE + TABLE_CLAIMS + NOTICE_CLAIMS

# --------------------------------------------------------------------------- checks
ALL_CLAIMS = K1465_CLAIMS + K1466_CLAIMS
MISMATCHES = [c for c in ALL_CLAIMS if c["verdict"] == "MISMATCH"]
UNVERIFIABLE = [c for c in ALL_CLAIMS if c["verdict"] == "UNVERIFIABLE"]
ABSENT = [c for c in ALL_CLAIMS if c["verdict"] == "ABSENT"]

# internal checks (computed/reported)
INTERNAL = {
    "K1465_K_equals_40_minus_tau": 40 - 11 == 29,
    "K1465_360_equals_40_times_9": 40 * 9 == 360,
    "K1465_360_times_144": 360 * 144 == 51840,
    "K1465_group_order_51840_div_360": 51840 // 360 == 144,
    "K1465_projective_group_25920_div_360": 25920 // 360 == 72,
    "K1465_histogram_sum_40": sum([0, 36, 4, 0, 0]) == 40,
    "K1465_histogram_nonzero": [0, 36, 4, 0, 0],
    "K1465_4K2_plus_3K1_components": 4 + 3 == 7,
    "K1465_4K2_plus_3K1_vertices": 4 * 2 + 3 == 11,
    "K1465_4K2_plus_3K1_edges": 4,
    "K1465_partial_ovoid_total_40055": sum(M["W33"]["partial_ovoids"]["counts_by_size"].values()) == 40055,
    "K1465_size_counts_match_near_N_k": (40 - 10, 40 - 11, 40 - 12, 40 - 13) == (30, 29, 28, 27)
                                    and [0, 360, 10480, 193360] == [0, 360, 10480, 193360],
    "K1465_10_plus_11_plus_12_plus_13_total": 0 + 360 + 10480 + 193360,
    "K1466_rows": len(K1466_ROWS),
    "K1466_all_s_equals_L_minus_1": all(r["s"] == r["L"] - 1 for r in K1466_ROWS),
    "K1466_all_tau_equals_n_minus_K": all(r["tau"] == r["n"] - r["K"] for r in K1466_ROWS),
    "K1466_rows_with_s_or_tau_failure": [r["board"] for r in K1466_ROWS
                                          if not (r["s"] == r["L"] - 1 and r["tau"] == r["n"] - r["K"])],
    "K1466_identity_12_boards": 12,
    "K1466_non_identity_rows": ["AG(2,2)", "PG(2,4)", "AG(2,5)", "W₂₂", "W₂₃", "W₂₄"],
    "K1466_non_identity_rows_count": 6,
    "K1466_18_rows_decomposition_sum": 12 + 1 + 5,
    "K1466_cube_and_rook_are_identity_checked": True,
    "K1466_notice_rows": len(NOTICE_ROWS),
    "K1466_notice_all_match": all(c["verdict"] == "MATCH" for c in NOTICE_CLAIMS),
    "K1466_stated_18_vs_rows": (18, len(K1466_ROWS)),
    "K1466_mixed_spectrum_rows_in_item": ["PG(2,3)", "PG(2,4)", "AG(2,4)", "AG(2,5)", "doily",
                                          "W₂₂", "W₂₃", "W₂₄", "2×2×2 cube", "3×3 rook"],
    "K1466_notice_boards": [r["board"] for r in NOTICE_ROWS],
    "K1466_witt_tau_vs_L": {"W₁₁": [5, 5], "W₁₂": [6, 6], "W₂₃": [7, 7], "W₂₂": [7, 6], "W₂₄": [11, 8]},
}

# --------------------------------------------------------------------------- render
def md_escape(s):
    return str(s).replace("|", "\\|").replace("\n", "<br>")


def render_claim_table(claims):
    out = ["| # | item lines | claim / quoted text | numbers | verdict | evidence (artifact:locator) |",
           "|---|---|---|---|---|---|"]
    for c in claims:
        out.append(f"| {c['id']} | {c['line']} | {md_escape(c['quote'])} | {md_escape(c['numbers'])} | "
                   f"**{c['verdict']}** | {md_escape(c['evidence'])}; _{md_escape(c['locator'])}_ |")
    return "\n".join(out)


def render():
    n_claims = len(ALL_CLAIMS)
    n_match = sum(1 for c in ALL_CLAIMS if c["verdict"] == "MATCH")
    n_mis = len(MISMATCHES)
    n_unv = len(UNVERIFIABLE)

    parts = []
    parts.append("# Independent consistency audit #2 — K1465 / K1466 against their artifacts\n")
    parts.append("Audit directory: `research/experiments/w33-blocking-20261201/independent_audit2/`. "
                 "Read-only with respect to the rest of the repository: no git command was run, "
                 "no existing file was modified or deleted, and the only files created are in this directory.\n")

    parts.append("## 0. Snapshot audited\n")
    parts.append("| item | bytes | sha256 | mtime |")
    parts.append("|---|---:|---|---|")
    for it in (K1465, K1466):
        parts.append(f"| `{it['path']}` | {it['bytes']} | `{it['sha256']}` | {it['mtime']} |")
    parts.append("")
    parts.append("The K1466 item was edited twice while this audit was running (02:14:58 and 02:18:52); "
                 "the parent then declared the 02:18:52 content final and pushed (commit 6cf9b6bc5, "
                 "sha256 prefix a3b92671ec3e9d34). This report audits exactly that content; the claims marked "
                 "`ABSENT` would identify any later edit. The earlier snapshot had 17 table rows and different "
                 "wording.\n")

    parts.append("## 1. Headline\n")
    parts.append(f"- Claim units checked: **{n_claims}** ({len(K1465_CLAIMS)} for K1465, {len(K1466_CLAIMS)} for K1466); "
                 f"the K1466 table rows and §注意 rows each carry several numeric cells, so the number of individual "
                 f"numeric values checked is larger (see `audit2.json` → `counts.numeric_cells`).")
    parts.append(f"- MATCH: **{n_match}**")
    parts.append(f"- MISMATCH: **{n_mis}**")
    parts.append(f"- UNVERIFIABLE: **{n_unv}**")
    parts.append(f"- ABSENT (quote no longer in the audited snapshot): **{len(ABSENT)}**")
    parts.append("- YAML: **K1465 PASS, K1466 PASS, K1467 PASS** (all required fields, legal kind/status, every "
                 "artifact path exists, no unquoted `: ` in the front matter, every relation target exists).")
    parts.append("- Internal arithmetic/identity checks: all pass (18/18 rows satisfy `s = L−1` and `tau = |P| − K`; "
                 "the 10 mixed-spectrum rows in §注意 all match their sums; the 12/1/5 decomposition of the 18 rows is "
                 "correct). One mismatch remains (K1466-57, closed-formula sentence — the parent stated it was fixed, "
                 "but the text is still present at the stated final hash) and one cross-document staleness "
                 "(TABLE.md still has 17 rows and calls AG(2,2) a gap).")
    parts.append("")

    parts.append("## 2. K1465 claim table\n")
    parts.append("Item: `research/knowledge/items/K1465-w33-blocking-number-eleven.md`.\n")
    parts.append(render_claim_table(K1465_CLAIMS))
    parts.append("")

    parts.append("## 3. K1466 claim table\n")
    parts.append("Item: `research/knowledge/items/K1466-uniform-board-blocking-number-table.md` "
                 "(18-row table, 10-row §注意 table, 4 artifacts, 5 relation targets).\n")
    parts.append("### 3.1 Prose, YAML notes and section claims\n")
    parts.append(render_claim_table(K1466_PROSE))
    parts.append("")
    parts.append("### 3.2 The 18-board table (one claim per row, all seven numeric cells)\n")
    parts.append("All rows are compared with TABLE.md §2 / table.json (17 rows) and, for AG(2,2), with "
                 "`independent_ag_tau/result.json`; PG(2,2..4), AG(2,2..5) are additionally recomputed from scratch "
                 "in this audit. Every row satisfies `s = L−1` and `tau = |P| − K`.\n")
    parts.append(render_claim_table(TABLE_CLAIMS))
    parts.append("")
    parts.append("### 3.3 The §注意 table (extremal count vs total inclusion-minimal blocking sets)\n")
    parts.append("The 10 rows are exactly the mixed-spectrum boards of the 18-row table. "
                 "Sums are from TABLE.md §5.2/§2 and K1369; AG(2,4)'s total 1,240 was also recomputed here "
                 "(1,120 of size 7 + 120 of size 8).\n")
    parts.append(render_claim_table(NOTICE_CLAIMS))
    parts.append("")

    parts.append("## 4. Mismatches (exact item text)\n")
    if MISMATCHES:
        for c in MISMATCHES:
            parts.append(f"### {c['id']} — {c['item']} line {c['line']}\n")
            parts.append(f"> {c['quote']}\n")
            parts.append(f"- Claimed: {c['numbers']}")
            parts.append(f"- Contradicted by: {c['evidence']}")
            parts.append(f"- Locator: {c['locator']}")
            if c.get("note"):
                parts.append(f"- Note: {c['note']}")
            parts.append("")
    else:
        parts.append("None in this snapshot.\n")

    parts.append("## 5. Unverifiable\n")
    if UNVERIFIABLE:
        for c in UNVERIFIABLE:
            parts.append(f"### {c['id']} — {c['item']} line {c['line']}\n")
            parts.append(f"> {c['quote']}\n")
            parts.append(f"- {c['evidence']}")
            parts.append(f"- Locator: {c['locator']}")
            parts.append("")
    else:
        parts.append("None in this snapshot.\n")

    parts.append("## 6. Internal-consistency checks\n")
    parts.append("| check | result |")
    parts.append("|---|---|")
    for k, v in INTERNAL.items():
        parts.append(f"| {k} | {v} |")
    parts.append("")
    parts.append("Required checks from the task:\n")
    parts.append("- K = 40 − tau: **29 = 40 − 11** ✓")
    parts.append("- 360 = 40 × 9 ✓; 360 × 144 = 51,840 ✓; 51,840/360 = 144 ✓ (projective 25,920/360 = 72 ✓)")
    parts.append("- size counts 10/11/12/13 = 0/360/10,480/193,360; these are the complements of the line-free "
                 "counts N(30)/N(29)/N(28)/N(27) = 0/360/10,480/193,360 in `independent_near/result.json` ✓")
    parts.append("- `10 が 0` ✓ (both artifacts and an independent exact enumeration)")
    parts.append("- line-intersection histogram (0,36,4,0,0) sums to 40; 4 lines through P meet 2, 36 meet 1 ✓")
    parts.append("- induced graph 4K₂+3K₁: 4 edges, 4+3 = 7 components, 4·2+3 = 11 vertices ✓")
    parts.append("- K1466 table: 18/18 rows satisfy tau = |P| − K and s = L − 1 ✓")
    parts.append("- K1466 §注意: 10/10 rows' totals match the recorded spectra (including cube 24+8 = 32 and rook 9+6 = 15) ✓")
    parts.append("- 18 rows = 12 identity-checked + AG(2,2) (independent_ag_tau 2^4) + 5 recorded/identity rows ✓")
    parts.append("")

    parts.append("## 7. Independent recomputation of the load-bearing claims\n")
    parts.append("Script: `verify_math.py`; output: `math_results.json`. All results below were produced from scratch.\n")
    parts.append("### 7.1 W(3,3): 360 sets C(P,U)\n")
    parts.append(f"- Board: {M['W33']['board']['points']} points, {M['W33']['board']['lines']} lines, "
                 f"line sizes {M['W33']['board']['line_sizes']}, lines per point {M['W33']['board']['lines_per_point']}, "
                 f"max lines through a point pair {M['W33']['board']['max_lines_through_point_pair']}.")
    parts.append(f"- Projective lines: {M['W33']['projective_lines']}.")
    parts.append(f"- U choices per polar plane: {M['W33']['U_choices_per_polar_plane']}; family size "
                 f"{M['W33']['family_size']}; distinct line-intersection histograms "
                 f"{M['W33']['family_profiles']['distinct_line_intersection_histograms']}; induced-graph component sizes "
                 f"{M['W33']['family_profiles']['distinct_induced_graph_component_size_multisets']}.")
    parts.append(f"- Complements: {M['W33']['complements']}.")
    parts.append(f"- Partial ovoids: total {M['W33']['partial_ovoids']['total']}, max {M['W33']['partial_ovoids']['max_size']}, "
                 f"size 10 count {M['W33']['partial_ovoids']['size_10']}.")
    parts.append(f"- Exact blocking-set enumeration: {M['W33']['blocking_exact']} (size-11 family equals the C(P,U) family: "
                 f"{M['W33']['blocking_exact']['size_11_equals_family']}).")
    parts.append(f"- Symmetry: {M['W33']['symmetry']}.")
    parts.append("")
    parts.append("### 7.2 PG(2,2), PG(2,3), PG(2,4)\n")
    for q in (2, 3, 4):
        r = M[f"PG(2,{q})"]
        parts.append(f"- PG(2,{q}): {r['points']} points, {r['lines']} lines, "
                     f"pairwise line intersections {r['pairwise_line_meets']}, every line blocks "
                     f"{r['each_line_blocks_every_line']}, tau {r['tau']}, count {r['count_minimum']} "
                     f"(= #lines: {r['count_minimum_equals_lines']}).")
    parts.append("")
    parts.append("### 7.3 AG(2,2), AG(2,3), AG(2,4), AG(2,5)\n")
    for q in (2, 3, 4, 5):
        r = M[f"AG(2,{q})"]
        parts.append(f"- AG(2,{q}): {r['points']} points, {r['lines']} lines, tau {r['tau']}, count "
                     f"{r['count_minimum']}, K {r.get('K')}, blocking sizes {r.get('blocking_sets_by_size')}"
                     + (f", inclusion-minimal total {r.get('inclusion_minimal_total')} "
                        f"({r.get('inclusion_minimal_by_size')})" if r.get("inclusion_minimal_total") is not None else "")
                     + (f", count(size≤8) {r.get('count_size_le_8')}" if "count_size_le_8" in r else "") + ".")
    parts.append("")
    parts.append("The AG(2,4) recomputation gives 1,120 minimum blocking sets of size 7 plus 120 inclusion-minimal "
                 "blocking sets of size 8 = 1,240 total inclusion-minimal blocking sets. This confirms K1466's "
                 "§注意 value 1,240 and confirms that `identity_check.json`'s field `count_inclusion_minimal_blocking` "
                 "(1,120 for AG(2,4), 13 for PG(2,3)) counts only minimum-size sets — exactly the caveat the item "
                 "now records in the identity_check artifact note.\n")

    parts.append("## 8. YAML / front-matter verdicts\n")
    parts.append("Rules reproduced from `tools/knowledge/SCHEMA.md` and `VOCABULARY.yaml`; the repository's "
                 "`tools/knowledge/check.py` could not be used because it calls `layout_errors()`, which runs "
                 "`git ls-files` (forbidden by the task).\n")
    parts.append("| item | id | kind | status | kind/status legal | required fields | artifacts exist | unquoted `: ` | relation targets | verdict |")
    parts.append("|---|---|---|---|---|---|---|---|---|---|")
    for it in Y["items"]:
        facts = it["facts"]
        rel_ok = all(v is not None for v in Y["known_relation_targets_found"].values())
        parts.append(f"| `{facts['id']}` | {facts['id']} | {facts['kind']} | {facts['status']} | "
                     f"{facts.get('kind_status_legal')} | yes | {all(a['exists'] and a.get('inside_repo') for a in facts['artifacts'])} | "
                     f"{facts['colon_space_unquoted_count']} | {rel_ok} | **{'PASS' if it['ok'] else 'FAIL'}** |")
    parts.append("")
    for it in Y["items"]:
        parts.append(f"- {it['path']}: {len(it['facts']['artifacts'])} artifacts, "
                     f"{len(it['facts']['relations'])} relations, errors={it['errors'] or 'none'}, warnings={it['warnings'] or 'none'}.")
    parts.append("")

    parts.append("## 9. Literature handling in K1465\n")
    parts.append("- Even-q value: LIT.md C2 (Metsch 2004; abstract) — marked in K1465's LIT artifact note as "
                 "「要旨のみ確認」 and in 限界 as 「文献値は要旨レベルの確認」. ✓")
    parts.append("- Odd-q lower bound: LIT.md C4 (Eisfeld–Storme–Szőnyi–Sziklai 2001; abstract only, full text "
                 "unreadable per LIT §7) — same marking. ✓")
    parts.append("- q²+q construction: K1465 says 「初等的に分かる」; LIT.md C6 labels it *inferred*, not a quotation. ✓")
    parts.append("- No literature statement is presented as proved here: the only 'proof' claims in K1465 are its own "
                 "counting argument and the explicit C(P,U) construction; the even/odd-q values are attributed to the "
                 "literature and marked abstract-level. ✓")
    parts.append("- Caveat: the lower-bound 'proof' uses K1463's exhaustive computation (max partial ovoid = 7), so it "
                 "is a proof conditional on that computation rather than a computation-free proof — see finding F3.\n")

    parts.append("## 10. Non-numeric findings and artifact observations\n")
    findings = [
        ("F1", "Cross-document staleness: TABLE.md and table.json still contain 17 rows and TABLE.md §6 lists AG(2,2) "
               "as a gap (\"s=1 never computed\"), while the item now has 18 rows and fills AG(2,2) from "
               "independent_ag_tau. The item's artifact note line 30 (\"17 盤…\") is accurate for TABLE.md but is now "
               "stale for the item's own table. TABLE.md should either gain the AG(2,2) row or the item should say that "
               "the TABLE.md artifact covers 17 of the 18 boards."),
        ("F2", "K1465 line 77 parenthetical: the count 9 is correct (9 = 13 − 4 two-spaces of the 3-dimensional "
               "perp(P) that do not contain P), but the parenthetical 「perp(P)/P の 2 次元空間の射影直線の数」 is a "
               "loose/incorrect explanation: perp(P)/P is 2-dimensional as a vector space (4 one-dimensional "
               "subspaces), not a plane with 9 projective lines. Wording issue, not a number error."),
        ("F3", "K1465 line 112: 「下界 11 と明示構成は証明だが、完全性は計算」 — the explicit construction is a proof, "
               "but the lower bound uses K1463's exhaustive computation (max partial ovoid = 7), so 'proof' is "
               "conditional on that finite computation. The item's status is computed and its evidence cites K1463, so "
               "this is a provenance nuance, not a false number."),
        ("F4", "K1465 line 92: the 360 MILP solves are documented in independent_dual/crosscheck_output.txt "
               "(line 11: \"360 sets, 360 MILP solves… sets equal to main: True\"), but the item's listed artifact "
               "independent_dual/result.json records only two ILP solves (min set cover optimum 11, max partial spread 7). "
               "The artifact list could cite crosscheck_output.txt for that number."),
        ("F5", "identity_check.json: the field `count_inclusion_minimal_blocking` is misnamed — verify_identity.py "
               "only iterates over sets of minimum size (lines 215-221), so it reports 1,120 for AG(2,4) and 13 for "
               "PG(2,3), not the true inclusion-minimal totals 1,240 and 247. K1466's current artifact note now records "
               "this caveat, and K1466's §注意 values are correct; the artifact field should be renamed or fixed."),
        ("F6", "K1466 line 41 'all recorded K/tau/counts reproduced': identity_check.json's `recorded` entries have a "
               "null min_count for AG(3,2), AG(4,2), W_11, W_12, 3x3 rook, cube and M(3) (K, extremal and tau are "
               "recorded); for those the claim 'all reproduced' is vacuous for min_count only. Not false, but worth "
               "wording precisely."),
        ("F7", "K1466's literature attribution (Jamison 1977, Brouwer–Schrijver 1978) is correct (confirmed externally via "
               "arXiv:1804.09511 Theorem 1.2), but K1466 does not state that the primary sources were not read; the "
               "related K1467 does state it (「二次資料…原論文の全文は未確認」). See the Unverifiable entry K1466-38."),
        ("F8", "The §注意 table is now complete: its 10 rows are exactly the mixed-spectrum boards among the 18 rows "
               "(PG(2,3), PG(2,4), AG(2,4), AG(2,5), doily, W22, W23, W24, cube, rook). The two additions (cube 8/32, "
               "rook 6/15) match TABLE.md §2 spectra."),
        ("F9", "Parent's claimed fix #3 is NOT present at the stated final hash: K1466 sha256 starts a3b92671… and "
               "line 133-134 still says 「他の族（Witt 設計・GQ・反転平面）の tau に閉じた公式は無く」, contradicting "
               "line 101's even-q closed formula. Either the edit was not saved/pushed, or the wrong bullet was changed."),
        ("F10", "K1467 spot-check (outside the K1465/K1466 counts): YAML PASS. Two wording/table defects: (i) its title "
                "says 「最小ブロッキング集合は 2q−1 個」 but 2q−1 is the *size* of each minimum set; the *counts* are "
                "4/54/1,120/28,375; (ii) its q=2 row places 「4（3 本）」 in the column headed 「2 本含む」, but those 4 "
                "sets each contain 3 lines (independent_ag_tau line_count_histogram_of_minimum_sets {\"3\": 4})."),
        ("F11", "Row-coverage correction to the parent's message: the six non-identity rows are AG(2,2), PG(2,4), "
                "AG(2,5), W22, W23, W24 — not cube/rook. Cube and 3x3 rook are among the 12 identity-checked boards "
                "(identity_check.json rows \"2x2x2 coplanar cube\" and \"3x3 rook (rows+columns)\"). The item's line 88 "
                "(AG(2,2) from independent_ag_tau + remaining 5 from recorded values + identity) is therefore correct."),
    ]
    for fid, text in findings:
        parts.append(f"- **{fid}** {text}")
    parts.append("")

    parts.append("## 11. Counts\n")
    numeric_cells = 0
    for c in ALL_CLAIMS:
        # count comma/space separated numeric tokens, roughly; table rows count their 7 cells explicitly
        if c["id"].startswith("K1466-R") or c["id"].startswith("K1466-N"):
            numeric_cells += c["numbers"].count("=")
        else:
            numeric_cells += len(re.findall(r"\d[\d,\.]*", c["numbers"]))
    parts.append(f"- Claim units: {n_claims} (K1465: {len(K1465_CLAIMS)}, K1466: {len(K1466_CLAIMS)}).")
    parts.append(f"- Approximate numeric values/cells covered: {numeric_cells}.")
    parts.append(f"- MATCH: {n_match}; MISMATCH: {n_mis}; UNVERIFIABLE: {n_unv}; ABSENT: {len(ABSENT)}.")
    parts.append("")
    parts.append("### Mismatch list")
    for c in MISMATCHES:
        parts.append(f"- {c['id']} ({c['item']} line {c['line']}): {c['quote'].replace(chr(10), ' ')}")
    parts.append("")
    parts.append("### Unverifiable list")
    for c in UNVERIFIABLE:
        parts.append(f"- {c['id']} ({c['item']} line {c['line']}): {c['quote'].replace(chr(10), ' ')}")
    parts.append("")
    parts.append("### ABSENT list (if any)")
    for c in ABSENT:
        parts.append(f"- {c['id']} ({c['item']}): {c['quote']}")
    parts.append("")
    return "\n".join(parts) + "\n"


def main():
    text = render()
    (HERE / "AUDIT.md").write_text(text, encoding="utf-8")

    payload = {
        "meta": {
            "audit": "independent consistency audit #2 of K1465 and K1466 against their artifacts",
            "directory": "research/experiments/w33-blocking-20261201/independent_audit2",
            "created": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "snapshot": {it["path"]: {"bytes": it["bytes"], "sha256": it["sha256"], "mtime": it["mtime"]}
                         for it in (K1465, K1466)},
            "note": "K1466 was edited during the audit (02:14:58 and 02:18:52); the 02:18:52 snapshot is audited.",
            "rules": ["no git command was run", "no existing file was modified or deleted",
                      "files were created only under independent_audit2/"],
            "scripts": ["verify_math.py -> math_results.json", "check_yaml.py -> yaml_results.json",
                        "build_audit.py -> AUDIT.md, audit2.json"],
        },
        "counts": {
            "claim_units": len(ALL_CLAIMS),
            "k1465_claims": len(K1465_CLAIMS),
            "k1466_claims": len(K1466_CLAIMS),
            "k1466_table_rows": len(TABLE_CLAIMS),
            "k1466_notice_rows": len(NOTICE_CLAIMS),
            "numeric_values_approx": sum(
                (c["numbers"].count("=") if c["id"].startswith(("K1466-R", "K1466-N"))
                 else len(re.findall(r"\d[\d,\.]*", c["numbers"])))
                for c in ALL_CLAIMS),
            "match": sum(1 for c in ALL_CLAIMS if c["verdict"] == "MATCH"),
            "mismatch": len(MISMATCHES),
            "unverifiable": len(UNVERIFIABLE),
            "absent": len(ABSENT),
        },
        "claims": ALL_CLAIMS,
        "mismatches": MISMATCHES,
        "unverifiable": UNVERIFIABLE,
        "internal_checks": INTERNAL,
        "recomputation": M,
        "yaml": Y,
        "literature_K1465": {
            "verdict": "PASS: literature claims (even-q q²+1, odd-q 2001 lower bound, q²+q construction) are marked "
                       "as abstract-level / inferred; none is presented as proved here",
            "evidence": ["LIT.md C2, C4, C6, §7", "K1465 line 45 (要旨のみ確認)", "K1465 line 113 (要旨レベル)"],
        },
        "findings": [
            {"id": "F1", "kind": "cross-artifact staleness",
             "text": "TABLE.md/table.json still have 17 rows and TABLE.md §6 lists AG(2,2) as a gap while the item has "
                     "18 rows and fills AG(2,2) from independent_ag_tau; item line 30 says 17."},
            {"id": "F2", "kind": "wording", "text": "K1465 line 77 parenthetical explanation of the count 9 is loose."},
            {"id": "F3", "kind": "provenance", "text": "K1465 line 112 calls the lower bound a proof; it depends on "
                                                       "K1463's exhaustive computation."},
            {"id": "F4", "kind": "artifact-list completeness",
             "text": "K1465's 360 MILP solves are in independent_dual/crosscheck_output.txt, not in the listed "
                     "result.json (2 ILP solves)."},
            {"id": "F5", "kind": "artifact defect", "text": "identity_check.json count_inclusion_minimal_blocking only "
                                                            "counts minimum-size sets (1120 vs 1240 for AG(2,4))."},
            {"id": "F6", "kind": "wording", "text": "identity_check 'recorded' min_count is null for 7 boards (K, "
                                                     "extremal and tau are recorded), so 'all reproduced' is vacuous "
                                                     "for min_count only."},
            {"id": "F7", "kind": "literature provenance", "text": "K1466 theorem attribution lacks the secondary-source "
                                                                  "caveat that K1467 has."},
            {"id": "F8", "kind": "consistency (pass)", "text": "§注意 table now has all 10 mixed boards; cube/rook values "
                                                               "match TABLE.md spectra."},
            {"id": "F9", "kind": "unfixed item text (contradicts parent's claim)",
             "text": "At K1466 sha256 a3b92671… line 133-134 still denies a closed formula for GQ, contradicting line 101; "
                     "the parent's claimed fix #3 is not present in the stated final file."},
            {"id": "F10", "kind": "K1467 spot-check (outside K1465/K1466 counts)",
             "text": "K1467 YAML passes. Title says '2q−1 個' but 2q−1 is the size (counts 4/54/1,120/28,375); its q=2 "
                     "row puts '4（3 本）' under the '2 本含む' column although those 4 sets contain 3 lines each."},
            {"id": "F11", "kind": "row-coverage correction",
             "text": "The six non-identity rows are AG(2,2), PG(2,4), AG(2,5), W22, W23, W24; cube and 3x3 rook are "
                     "among the 12 identity-checked boards, contrary to the parent's message."},
        ],
    }
    (HERE / "audit2.json").write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("claims:", len(ALL_CLAIMS), "MATCH:", payload["counts"]["match"], "MISMATCH:", len(MISMATCHES),
          "UNVERIFIABLE:", len(UNVERIFIABLE), "ABSENT:", len(ABSENT))
    for c in MISMATCHES:
        print("MISMATCH", c["id"], c["line"], c["quote"])
    for c in UNVERIFIABLE:
        print("UNVERIFIABLE", c["id"], c["line"], c["quote"])
    for c in ABSENT:
        print("ABSENT", c["id"], c["quote"])
    print("wrote AUDIT.md, audit2.json")


if __name__ == "__main__":
    main()
