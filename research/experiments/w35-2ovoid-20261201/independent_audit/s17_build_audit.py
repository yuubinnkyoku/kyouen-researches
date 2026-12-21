"""Assemble audit.json from the individual check outputs.

Inputs (all produced by this audit):
  recompute_result.json, extra_checks.json, text_claims.json, table_check.json,
  yaml_check.json, dfs_replication.json, w33_hemisystem_census.json
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
ITEMS = {
    "K1472": REPO / "research/knowledge/items/K1472-constant-intersection-spectrum.md",
    "K1473": REPO / "research/knowledge/items/K1473-w35-two-ovoid.md",
}
OUT = HERE / "audit.json"

JST = timezone(timedelta(hours=9))


def load(name):
    return json.load(open(HERE / name, encoding="utf8"))


def pin(path):
    raw = path.read_bytes()
    return {"path": str(path.relative_to(REPO)).replace("\\", "/"),
            "sha256": hashlib.sha256(raw).hexdigest().upper(),
            "bytes": len(raw),
            "lines": raw.decode("utf8").count("\n") + 1,
            "mtime": datetime.fromtimestamp(path.stat().st_mtime, JST).isoformat()}


def main():
    rec = load("recompute_result.json")
    extra = load("extra_checks.json")
    txt = load("text_claims.json")
    tab = load("table_check.json")
    yml = load("yaml_check.json")
    dfs = load("dfs_replication.json")
    census = load("w33_hemisystem_census.json")

    claims = []

    # ---------------- K1472 front matter / prose ----------------
    K = "K1472"
    src_item = "research/knowledge/items/K1472-constant-intersection-spectrum.md"
    src = {
        "csm": "research/experiments/cis-constant-intersection-20261201/output/cis_small_boards.json",
        "ranks": "research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json",
        "planes": "research/experiments/cis-constant-intersection-20261201/independent_planes/result.json",
        "sd": "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
        "w24": "research/experiments/cis-constant-intersection-20261201/independent_w24/result.json",
        "w2223": "research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json",
        "gq": "research/experiments/cis-constant-intersection-20261201/independent_gq/result.json",
        "misc": "research/experiments/cis-constant-intersection-20261201/independent_misc/result.json",
        "theory": "research/experiments/cis-constant-intersection-20261201/independent_theory/theory_check.json",
        "lit": "research/experiments/cis-constant-intersection-20261201/independent_lit/LIT.md",
        "blp": "research/experiments/w35-2ovoid-20261201/independent_lit/scratch/blt2009.txt",
        "w37": "research/experiments/w35-2ovoid-20261201/independent_w37/result.json",
        "recomp": "research/experiments/w35-2ovoid-20261201/independent_audit/recompute_result.json",
        "extra": "research/experiments/w35-2ovoid-20261201/independent_audit/extra_checks.json",
        "text": "research/experiments/w35-2ovoid-20261201/independent_audit/text_claims.json",
        "dfs": "research/experiments/w35-2ovoid-20261201/independent_audit/dfs_replication.json",
        "census": "research/experiments/w35-2ovoid-20261201/independent_audit/w33_hemisystem_census.json",
    }

    def add(item, loc, quote, claim, verdict, evidence, note=""):
        claims.append({"id": f"{item}-{len(claims)+1:03d}", "item": item, "locator": loc,
                       "quote": quote, "claim": claim, "verdict": verdict,
                       "evidence": evidence, "note": note})

    add(K, "L61 scope", "および 18 盤での計算", "18 boards are computed in this item.", "MATCH",
        [src["recomp"]],
        "table has 18 rows (17 complete + W(3,7) partial): computed from the item text")
    add(K, "L62 evidence", "PG(2,2)/(2,3)、AG(2,2)/(2,3)、AG(3,2)、AG(4,2)、W_11、W_12、W_22、W_23、W_24 の 11 盤と M(3)・M(5) が CIS = {0, k}（計 13 盤、すべて 2-設計）",
        "13 boards have CIS={0,k} (11 listed + M(3), M(5)); all are 2-designs.", "MATCH",
        [src["csm"], src["sd"], src["w24"], src["w2223"], src["misc"], src["planes"], src["recomp"]],
        "11 + 2 = 13 = number of trivial table rows")
    add(K, "L62 evidence", "2-設計でない doily（余階数 5）・W(3,3)（15）・3x3 rook（4）・2x2x2 cube（1）が非自明",
        "coranks 5, 15, 4, 1 for the four non-2-design boards.", "MATCH",
        [src["ranks"], src["gq"], src["misc"], src["recomp"]])
    add(K, "L62 evidence", "W(3,7) は rank 225・余階数 175", "W(3,7) has rank 225, corank 175.",
        "MATCH", [src["w37"], src["extra"], src["text"]],
        "closed forms 1+7*8^2/2=225, 7*(7^2+1)/2=175; srg(400,56,6,8) gives mult(-8)=175")
    add(K, "L62 evidence", "W(3,3) の余階数 15 は共線グラフの固有値 −4 の重複度に一致する",
        "corank(A)=15 equals the multiplicity of eigenvalue -4 of the collinearity graph.", "MATCH",
        [src["gq"], src["text"]], "numpy spectrum: 12^1, 2^24, (-4)^15")
    add(K, "L80-86 §天井", "K(s) = s·b/r が達成される  ⟺  s ∈ CIS(盤)",
        "ceiling attainment iff s in CIS.", "MATCH", [src["theory"]],
        "double count t*b = sum |S cap B| = r|S|")
    add(K, "L92-101 §主定理", "A^T A = (r − λ) I + λ J", "Gram identity for 2-designs.", "MATCH",
        [src["sd"], src["planes"]], "verified on every 2-design board (gram_certificate fields)")
    add(K, "L99-101 §主定理", "右辺は固有値 r − λ > 0 と r − λ + λv = rk > 0 を持つ正定値行列なので rank(A) = v",
        "rank(A)=v for 2-designs with lambda<r.", "MATCH",
        [src["sd"], src["planes"], src["w24"], src["recomp"]],
        "rank=v found for all 13 trivial boards")
    add(K, "L109-110 §主定理", "`λ` が一定でない構造（共線対だけが 1 本のブロックに含まれる一般四角形など）だけが接続行列を特異にし、核の中に 0/1 ベクトルを持ちうる。",
        "Only structures with non-constant lambda can make A singular.", "MISMATCH",
        [src["recomp"]],
        "counterexample: the uniform board with b=1 block = all v points has constant lambda=r=1 "
        "and incidence rank 1 < v; the item's own L180 admits the lambda=r degenerate case")
    add(K, "L120 §モーメント", "射影平面は `q+1 | t` から", "for PG(2,q), integrality forces q+1 | t.",
        "MATCH", [src["text"]], "admissible t = {0,k} for q=2,3,5 (gcd(b,r)=1)")
    add(K, "L121 §モーメント", "アフィン平面は 2 点モーメントから `t = q` が出る",
        "for AG(2,q) the j=2 moment forces t=q.", "MATCH", [src["text"]],
        "j2 roots {0,q} for q=2,3")
    add(K, "L122 §モーメント", "`j=2` が `66t = 528`", "W_24 j=2 moment reduces to 66t=528.",
        "MATCH", [src["text"]], "lambda2*C(3t,2)-b*C(t,2) = -(t/2)(66t-528)")
    add(K, "L122 §モーメント", "`j=3` が `32t² − 285t + 232 = 0` を与え、解は `t = 0, 8` のみ",
        "W_24 j=3 moment is 32t^2-285t+232=0 with integer solutions t=0,8 only.", "MATCH",
        [src["text"]], "j3 = -t(32t^2-285t+232); roots 8 and 29/32")
    add(K, "L123-124 §モーメント", "W_22 では `j=1` が t=1,2,4,5 を落とし、`t=3` を落とすには `j=2` が要る（`77·C(3,2) = 231 ≠ 5·C(11,2) = 275`）",
        "W_22: j=1 kills t=1,2,4,5; j=2 kills t=3 (231 != 275).", "MATCH", [src["text"]],
        "|S| = 11t/3 integral iff 3|t; 77*C(3,2)=231, 5*C(11,2)=275")
    add(K, "L149 §実測", "CIS が自明な 13 盤はすべて 2-設計。非自明な 5 盤（doily・W(3,3)・3x3 rook・cube・W(3,7)）はすべて 2-設計でない。",
        "13 trivial rows all 2-designs; 5 nontrivial rows all non-2-designs.", "MATCH",
        [src["csm"], src["ranks"], src["gq"], src["misc"], src["recomp"], src["extra"]],
        "computed split exactly 13/5")
    add(K, "L151 §実測", "立方体盤（面と対角面の 12 枚）の t=2 はちょうど 2 個で、**立方体に内接する 2 個の正四面体**である",
        "cube board: exactly 2 constant-intersection sets at t=2, the two inscribed tetrahedra.",
        "MATCH", [src["misc"], src["recomp"]], "counts {0:1,2:2,4:1}; sets [0,3,5,6] and [1,2,4,7]")
    add(K, "L152 §実測", "AG(3,2) の 14 枚（アフィン平面）に増やすと rank が 7 から 8 に上がり、この 2 個が消えて CIS = {0,4} になる",
        "cube subset of the 14 AG(3,2) planes: rank 7->8 and the two t=2 sets disappear.", "MATCH",
        [src["misc"], src["recomp"]], "cube subset of AG(3,2); extra blocks are exactly the 2 tetrahedra; rank 8")
    add(K, "L153 §実測", "非自明側でも全 t が入るとは限らない（W(3,3) は t=1 と t=3 が落ちる）",
        "W(3,3) misses t=1 and t=3.", "MATCH", [src["ranks"], src["gq"]],
        "counts {0:1,2:432,4:1}")
    add(K, "L165-166 §GQ", "閉じた形は `rank(A) = 1 + q(q+1)²/2`、`余階数 = q(q²+1)/2`",
        "closed forms for GQ(q,q).", "MATCH", [src["ranks"], src["gq"], src["extra"], src["text"]],
        "q=2: 10/5; q=3: 25/15; q=5: 91/65; q=7: 225/175 - all equal to the computed ranks")
    add(K, "L167 §GQ", "doily（srg(15,6,1,3)、固有値 6, 1⁹, (−3)⁵）で 5", "doily corank 5 = mult(-3).",
        "MATCH", [src["text"], src["ranks"]], "numpy: 6^1, 1^9, (-3)^5; corank 5")
    add(K, "L168 §GQ", "W(3,3)（srg(40,12,2,4)、固有値 12, 2²⁴, (−4)¹⁵）で 15",
        "W(3,3) corank 15 = mult(-4).", "MATCH", [src["text"], src["ranks"]],
        "numpy: 12^1, 2^24, (-4)^15; corank 15")
    add(K, "L169 §GQ", "W(3,3) の 15 次元核が 432 個のヘミシステムを運んでいる",
        "W(3,3) has 432 hemisystems (2-ovoids) in a 15-dimensional kernel.", "MATCH",
        [src["census"], src["ranks"], src["gq"]],
        "independent DFS enumeration: exactly 432 distinct 2-ovoids, 5994 nodes")
    add(K, "L174 §限界", "（本項は 18 盤の計算で確定させた）",
        "the item's determinations rest on 18 boards.", "PARTIAL",
        [src["w37"], src["extra"], tab["summary"]["text_claims"]],
        "17 boards fully determined; W(3,7) row is explicitly partial (CIS >= {0,4,8}), so '18 盤 ... 確定' overstates by one board")
    add(K, "L175 §限界", "W(3,5) は CIS = {0,2,3,4,6}（t=1,5 が空）。偶数 m は Bamberg–Law–Penttila 2009 定理 5.1、m=3 は CCE-M 2008 の hemisystem による。",
        "CIS(W(3,5))={0,2,3,4,6}; even m from BLP 2009 Thm 5.1, m=3 from CCE-M hemisystem.",
        "MATCH", [src["gq"], src["recomp"], src["blp"], src["lit"]],
        "BLP Thm 5.1 (2-ovoids for odd q) and Cor 5.2 (partition, all even m) quoted at blt2009.txt L285-332; CCE-M 2008 gives (q+1)/2=3 ovoids")
    add(K, "L176 §限界", "W(3,7) は m=4（200 点）を構成済みで CIS ⊇ {0,4,8}。m=2,3,5,6 は未決。",
        "for W(3,7) only m=4 is known and m=2,3,5,6 are undetermined.", "MISMATCH",
        [src["w37"], src["extra"], src["blp"]],
        "m=2 is known to exist for every odd q by BLP 2009 Thm 5.1 (cited at L175), and m=6=q+1 is the trivial full set; "
        "only m=3 and m=5 are open (and they are equivalent by complementation)")
    add(K, "L176 §限界", "175 次元の (−8) 固有空間", "W(3,7) kernel dimension 175 = mult(-8).", "MATCH",
        [src["extra"], src["text"]], "numpy: 56^1, 6^224, (-8)^175")
    add(K, "L177-178 §限界", "ペナルティ `Σ_L (Σ z_p + 8−2m)²` の最小化（m=4 では最大カット相当）",
        "z=2x-1 turns the m-ovoid condition into this penalty; m=4 is a max-cut instance.", "MATCH",
        [src["w37"]], "sum_{p in L} z_p = 2|L cap S| - 8, so the penalty is 0 iff |L cap S| = m; for m=4 the shift vanishes")
    add(K, "L180 §限界", "2-設計の障害定理は `λ < r` を仮定する（自明な設計では `λ = r` で CIS は `{0,k}` のまま）",
        "the obstruction theorem needs lambda<r; the trivial design still has CIS={0,k}.", "MATCH",
        [src["recomp"]], "k=v implies CIS={0,v}")

    # ---------------- K1472 table rows ----------------
    for row in tab["rows"]:
        f = row["fields"]
        verdicts = {k: v.get("verdict") for k, v in f.items()}
        add(K, f"L{row['line']} table row", row["raw"],
            f"table row {row['name']} matches the recorded data cell by cell.",
            "MATCH" if all(x in ("MATCH", "N/A (partial row)") for x in verdicts.values()) else "MISMATCH",
            sorted({s for v in f.values() for s in (v.get("artifact_sources") or [])}) or [src["extra"]],
            f"field verdicts: {verdicts}")

    # ---------------- K1473 ----------------
    K = "K1473"
    add(K, "L40 scope", "W(3,5) = GQ(5,5)（156 点、156 直線、各直線 6 点）", "W(3,5) has 156 points, 156 lines, 6 points per line.",
        "MATCH", [src["gq"], src["recomp"]], "rebuilt board: 156/156, line sizes {6}, 6 lines per point")
    add(K, "L41 evidence", "t=1 は 1,253 ノードで 0 解（W(3,5) に ovoid は無い）",
        "t=1 search: 1,253 nodes, 0 solutions.", "MATCH",
        [src["dfs"], src["gq"], src["recomp"]],
        "replication with the parent's own algorithm and ordering: 1,253 nodes / 0 solutions; independent_gq exact count 0; my own DFS also 0")
    add(K, "L41 evidence", "t=2 は 375,389 ノードで解を 1 個見つけ", "t=2 search finds one solution in 375,389 nodes.",
        "MATCH", [src["dfs"]], "replication: 375,389 nodes / 1 solution / 117.3 s")
    add(K, "L41 evidence", "（サイズ 52 = 2(q²+1)）", "the set has size 52 = 2(q^2+1).", "MATCH",
        [src["recomp"], src["extra"]], "stored set has 52 distinct points")
    add(K, "L41 evidence", "補集合はサイズ 104 で各直線とちょうど 4 点で交わるので 4-ovoid でもある",
        "the complement is a 4-ovoid of size 104.", "MATCH", [src["recomp"]],
        "complement 104 points, all 156 lines meet it in exactly 4")
    add(K, "L41 evidence", "t=3 はサイズ 78 の 3-ovoid が既に MILP で構成済み（independent_q5）",
        "a 78-point 3-ovoid exists (independent_q5).", "MATCH",
        ["research/experiments/w33-hemisystem-20261201/independent_q5/result.json", src["recomp"]],
        "verified against my rebuilt W(3,5): all 400... all 156 lines meet it in exactly 3")
    add(K, "L41 evidence", "CIS(W(3,5)) ⊇ {0,2,3,4,6} で、t=1,5 は空なので CIS = {0,2,3,4,6}",
        "CIS(W(3,5)) = {0,2,3,4,6}.", "MATCH", [src["gq"], src["recomp"]],
        "independent_gq exact for t=0,1,5,6 and existence for t=2,3,4; complement bijection gives t=5 <=> t=1")
    add(K, "L51 結果", "サイズ: `52 = 2·(5²+1)`（天井 `m(q²+1)` の `m=2`）", "size 52 = 2*(5^2+1).", "MATCH",
        [src["recomp"]], "52 = 2*26")
    add(K, "L52 結果", "直線交差のヒストグラム: `{2: 156}`", "every one of the 156 lines meets S in exactly 2 points.",
        "MATCH", [src["recomp"], "research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json"],
        "recomputed 2:156")
    add(K, "L54 結果", "探索: 単位伝播つき DFS、375,389 ノード、約 114 秒",
        "the DFS used 375,389 nodes and about 114 s.", "MATCH", [src["dfs"]],
        "replication 117.3 s (2.9% above); wall clock is machine dependent")
    add(K, "L63 結果", "（`t=5` は `t=1` の補集合なので空、`t=0,6` は自明。）",
        "t=5 empty because it is the complement of t=1.", "MATCH", [src["recomp"], src["gq"]],
        "complement of an m-ovoid is a (q+1-m)-ovoid; verified on the stored set")
    add(K, "L67-69 構造", "PG(3,5) の 156 平面（= 極性で点と双対）のうち 52 平面が 7 点、104 平面が 12 点を含む",
        "plane intersections are two-valued: 52 planes with 7 points, 104 with 12.", "MATCH",
        [src["extra"], "research/experiments/w35-2ovoid-20261201/output/w35_2ovoid_characterisation.json"],
        "recomputed {7:52, 12:104} over the 156 polar planes")
    add(K, "L69 構造", "合計は `52·31 = 1,612 = 52·7 + 104·12` で整合", "52*31 = 1612 = 52*7+104*12.", "MATCH",
        [src["text"], src["extra"]], "1612 both ways")
    add(K, "L70-71 構造", "`|S ∩ p^⊥| = 1 + (q+1)(m−1) = 1 + 6·1 = 7`、`p ∉ S` のとき `m(q+1) = 12`",
        "the 7/12 split is explained by the polarity formula.", "MATCH", [src["extra"]],
        "for p in S: 1+6*1=7; for p not in S: 2*6=12")
    add(K, "L72 構造", "`q=3` の hemisystem（`m=2`）では同じ式が `{5, 8}` を与え、実測と一致する",
        "for a q=3 hemisystem the same formula gives {5,8}.", "MATCH",
        [src["extra"], "research/experiments/w35-2ovoid-20261201/independent_audit/extra_checks.json"],
        "explicit hemisystem found; plane intersections {5:20, 8:20}, and 20*13 = 260 = 20*5+20*8")
    add(K, "L74-76 構造", "`S` の各点は `S` 内にちょうど 6 個の共線相手を持つ…誘導共線グラフは 52 頂点 156 辺・三角形なし（辺数は `52·6/2`）",
        "each point has 6 collinear partners in S; induced graph 52 vertices, 156 edges, triangle-free.",
        "MATCH", [src["extra"]], "collinear partner histogram {6:52}; edges 156; triangles 0")
    add(K, "L81 位置づけ", "**この 52 点集合は新発見ではない。**", "the 52-point set is not new.",
        "MATCH", [src["blp"], src["lit"]],
        "BLP 2009 Thm 5.1 constructs 2-ovoids of W(3,q) for every odd q; Cor 5.2 partitions W(3,q) into 2-ovoids")
    add(K, "L83 位置づけ", "`q` 偶数: `1 <= m <= q` のすべてが存在（Cossidente–Culbert–Ebert–Marino 2008。`m = q+1` は全体集合で自明）",
        "for q even all m with 1<=m<=q exist (CCE-M 2008); m=q+1 trivial.", "MATCH",
        ["research/experiments/cis-constant-intersection-20261201/independent_lit/LIT.md",
         "research/experiments/w35-2ovoid-20261201/independent_lit/lit.json"],
        "source abstract: 'for q even ... m-ovoids for all integers m, 1 <= m <= q'")
    add(K, "L84-86 位置づけ", "**`q` 奇数: `m = 2` が存在し、したがってすべての偶数 `m` が存在する**（Bamberg–Law–Penttila, Combinatorica 29 (2009) 定理 5.1・系 5.2。楕円二次曲面 `O` とその極性となull極性の積による像 `O^{ρσ}` の和が `W(3,q)` の 2-ovoid になる）",
        "odd q: m=2 exists, hence all even m; construction from an elliptic quadric O and O^{rho sigma}.",
        "MATCH", [src["blp"], src["lit"]],
        "verbatim: 'O^rs is an ovoid of PG(3,q) disjoint from O, and O u O^rs is a 2-ovoid of W(3,q)'")
    add(K, "L87-89 位置づけ", "系 5.2 は「`q` 奇数では `W(3,q)` が 2-ovoid に分割され、したがってすべての偶数 `m` の `m`-ovoid が存在する」と述べている。`q = 5` では 156 点が 3 個の互いに素な 52 点 2-ovoid に分割される。",
        "Cor 5.2 gives a partition into 2-ovoids; for q=5 three disjoint 52-point 2-ovoids partition the 156 points.",
        "UNVERIFIABLE", [src["blp"], src["lit"]],
        "the corollary is quoted correctly and LIT.md states the q=5 instance, but no local certificate "
        "partitions the 156 points; the item itself defers this at L96/L102")
    add(K, "L90-91 位置づけ", "奇数 `m` のうち `(q+1)/2` 以外は、`m = 1` と `m = q`（ともに存在しない。Thas の ovoid 非存在とその補集合）を除いて未解決（Bamberg–Law–Penttila 2009 の問い 9.3(a)）",
        "for odd q, odd m other than (q+1)/2, m=1, m=q are open.", "MATCH", [src["blp"], src["lit"]],
        "BLP Q 9.3(a); no 1-ovoids for odd q; m=q is the complement of m=1")
    add(K, "L93-95 位置づけ", "**(c) 双対側 2-cover の明示的検証**",
        "the item contributes an explicit verification of the dual 2-cover.", "UNVERIFIABLE",
        [src["recomp"]],
        "no artifact records a 2-cover computation; the same incidence data (52 points meeting every line "
        "in 2) is what the dual 2-cover requires, but there is no separate certificate")
    add(K, "L100 限界", "`t = 3` の全数（何個の 3-ovoid があるか）は未確定（探索は下限のみ）",
        "the number of 3-ovoids is not determined.", "MATCH", [src["gq"]],
        "independent_gq t=3 count 4804 is marked count_status lower_bound_only")
    add(K, "L102 限界", "BLP 2009 の系 5.2 が予言する「3 個の互いに素な 2-ovoid への分割」の明示的確認は未了",
        "explicit confirmation of the 3-way partition is pending.", "MATCH", [], "consistent with the absence of such an artifact")
    add(K, "L17 relations", "W(3,3) の m=2（一意な m-ovoid）と、奇 q で偶数 m がすべて存在するという事実の関係",
        "W(3,3) has m=2 (a unique m-ovoid).", "MISMATCH", [src["census"], src["ranks"], src["gq"]],
        "there are 432 distinct m=2 ovoids of W(3,3) (cis_ranks.json counts {2:432}; independent_gq the same; "
        "this audit enumerated exactly 432). '一意な m-ovoid' is only true as 'the unique nontrivial m', not as set uniqueness")
    add(K, "L10 aliases", "m-ovoids of W(3,5) beyond the hemisystem",
        "the alias advertises m-ovoids of W(3,5) beyond the hemisystem.", "MISMATCH", [src["blp"]],
        "the body states the set is not new (m=2,4 are the BLP 2009 values), so the alias asserts a novelty the body denies")

    # ---------------- mismatches ----------------
    mism = [c for c in claims if c["verdict"] in ("MISMATCH", "PARTIAL", "UNVERIFIABLE")]
    unverifiable = [c for c in claims if c["verdict"] == "UNVERIFIABLE"]

    audit = {
        "audit": {
            "title": "Consistency audit of K1472 and K1473 against their artifacts and against independent recomputation",
            "generated_at": datetime.now(JST).isoformat(),
            "directory": "research/experiments/w35-2ovoid-20261201/independent_audit",
            "pinned_items": [pin(p) for p in ITEMS.values()],
            "edit_history_note": "both items were edited by another agent while this audit ran; the pinned "
                                 "sha256 values above are the versions audited. Observed K1472 hashes during "
                                 "the audit: 62A8AB3F… (17-row table), 2F74300F… (W(3,7) row added, lone CR "
                                 "in 'ank(A)'), 64031923… (final). Observed K1473 hashes: (80-line version), "
                                 "44258FC6…, BA95E367… (final).",
            "claims_checked": len(claims),
            "mismatches": len([c for c in claims if c["verdict"] == "MISMATCH"]),
            "partial": len([c for c in claims if c["verdict"] == "PARTIAL"]),
            "unverifiable": len(unverifiable),
            "method": "boards rebuilt from F_q definitions in s10_recompute.py / s14_extra.py; exhaustive "
                      "2^v enumeration for v<=15; exact rational rank; numpy spectra of the collinearity "
                      "graphs; DFS replication of the parent's own algorithm in s11_replicate_dfs.py",
        },
        "claims": claims,
        "mismatches": [
            {"id": c["id"], "item": c["item"], "locator": c["locator"], "quote": c["quote"],
             "verdict": c["verdict"], "problem": c["note"], "evidence": c["evidence"]}
            for c in mism
        ],
        "internal_checks": {
            "table_rows": tab["summary"]["rows"],
            "table_full_rows": tab["summary"]["full_rows"],
            "table_partial_rows": tab["summary"]["partial_rows"],
            "trivial_rows": tab["summary"]["n_trivial"],
            "nontrivial_rows": tab["summary"]["n_nontrivial"],
            "every_row_rank_plus_corank_eq_v": tab["summary"]["every_row_rank_plus_corank_eq_v"],
            "trivial_rows_all_2_designs": tab["summary"]["trivial_all_2design"],
            "nontrivial_rows_all_non_2_designs": tab["summary"]["nontrivial_none_2design"],
            "text_counts": tab["summary"]["text_claims"],
            "table_field_mismatches": tab["summary"]["mismatch_fields"],
            "table_fields_without_evidence": tab["summary"]["no_evidence_fields"],
            "gq_closed_forms": tab["gq_closed_forms"],
            "counts_per_t_verified_against": {
                name: rec["small_boards"][name]["cis_counts"]
                for name in ("PG(2,2)", "PG(2,3)", "AG(2,2)", "AG(2,3)", "3x3 rook", "2x2x2 cube", "doily")
            },
            "srg_spectra_recomputed": txt["srg_spectra"],
            "w35": {"v": rec["w35"]["v"], "b": rec["w35"]["b"],
                    "rank": rec["w35"]["rank_from_srg"], "corank": rec["w35"]["corank_from_srg"],
                    "stored_ovoid_two_ovoid": rec["w35"]["stored_ovoid"]["two_ovoid"],
                    "complement_four_ovoid": rec["w35"]["stored_ovoid_complement"]["four_ovoid"]},
            "w37": {"v": extra["w37"]["v"], "b": extra["w37"]["b"],
                    "rank": extra["w37"]["rank_from_srg"], "corank": extra["w37"]["corank_from_srg"],
                    "four_ovoid": extra["w37"]["ovoid_is_4_ovoid"]},
            "w33_hemisystem_census": census,
            "dfs_replication": dfs,
        },
        "recomputation": {
            "boards": {k: {"v": v["v"], "b": v["b"], "k": v["k"], "rank": v["rank_q"],
                           "corank": v["corank"], "counts": v["cis_counts"],
                           "two_design": v["pairs"]["constant"]}
                       for k, v in rec["small_boards"].items()},
            "gq_small": {k: {"v": v["v"], "b": v["b"], "rank": v["rank_q"], "corank": v["corank"],
                             "closed_form": [v["closed_form_rank"], v["closed_form_corank"]]}
                         for k, v in rec["gq_small"].items()},
            "w35": {k: rec["w35"][k] for k in
                    ("v", "b", "line_sizes", "point_degrees", "gq_axiom_iii_ok",
                     "max_lines_per_point_pair", "collinearity_graph", "srg_spectrum",
                     "AAT_equals_collinearity_plus_q1I", "rank_mod_1000003", "rank_gf2",
                     "rank_from_srg", "corank_from_srg", "closed_form_rank", "closed_form_corank",
                     "t1_search")},
            "w35_stored_ovoid": rec["w35"]["stored_ovoid"],
            "w35_complement": rec["w35"]["stored_ovoid_complement"],
            "w35_3ovoid_independent_q5": rec["w35"]["q5_3ovoid"],
            "w35_characterisation": extra["w35_characterisation"],
            "w33_hemisystem": extra["w33_hemisystem"],
            "w37": {k: extra["w37"][k] for k in
                    ("v", "b", "line_size_set", "point_degree_set", "srg", "spectrum",
                     "rank_from_srg", "corank_from_srg", "closed_form_rank", "closed_form_corank",
                     "ovoid_size", "ovoid_line_histogram", "ovoid_is_4_ovoid",
                     "complement_size", "complement_line_histogram")},
            "text_claims": {"w24_moments": txt["w24_moments"], "w22_moments": txt["w22_moments"],
                            "plane_moments": txt["plane_moments"],
                            "k1473_arithmetic_all_true": not txt["k1473_arithmetic_failures"]},
        },
        "yaml": {"items": yml["items"], "vocabulary": yml["vocabulary"],
                 "verdict": "PASS" if all(not i["problems"] for i in yml["items"]) else "FAIL"},
        "literature_hedging": {
            "K1473": {
                "prior_version_hedge": "the earlier version said the 'known or not' status was unconfirmed "
                                       "(文献の全文は入手できておらず…「既知かどうか」は未確認)",
                "current_version": "the hedge was removed; L81 asserts '**この 52 点集合は新発見ではない。**'",
                "supported_by_artifact": True,
                "evidence": [src["blp"], src["lit"]],
                "verdict": "asserted, not hedged; the assertion is supported by the cited source (BLP 2009 "
                           "Thm 5.1/Cor 5.2 verbatim in independent_lit/LIT.md and the full text in "
                           "independent_lit/scratch/blt2009.txt), so it is not an unsupported novelty claim",
            },
            "K1472": {
                "L175": "偶数 m は Bamberg–Law–Penttila 2009 定理 5.1、m=3 は CCE-M 2008 の hemisystem による",
                "supported_by_artifact": True,
                "evidence": [src["blp"], src["lit"]],
            },
        },
        "artifact_coverage": {
            "missing": [
                {"item": "K1472",
                 "path": "research/experiments/cis-constant-intersection-20261201/independent_planes/result.json",
                 "why": "the only artifact that records rank_A for PG(2,2)=7, PG(2,3)=13, AG(2,2)=4, "
                        "AG(2,3)=9; cis_small_boards.json has no rank field and cis_ranks.json covers only "
                        "doily / W(3,3) / rook"},
            ],
        },
    }
    OUT.write_text(json.dumps(audit, indent=1, ensure_ascii=False) + "\n", encoding="utf8")
    print("claims:", len(claims), "mismatch/partial/unverifiable:",
          audit["audit"]["mismatches"], audit["audit"]["partial"], audit["audit"]["unverifiable"])
    print("wrote", OUT)


if __name__ == "__main__":
    main()
