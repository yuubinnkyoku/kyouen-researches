import io, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
model = json.load(open(os.path.join(OUT, "model.json"), encoding="utf-8"))
mutants = json.load(open(os.path.join(OUT, "mutants.json"), encoding="utf-8"))
L = []
def add(s=""):
    L.append(s)
add("# 丸 138: sixer の安定化群は S₆、K2530 の則は文字等式")
add()
add("滑らかな三次曲面の 27 直線のうち「互いに交わらない 6 本」を sixer と呼ぶ。")
add("本実験は W(E₆)（位数 51840）の sixer と double six の安定化群を全列挙し、")
add("K2530 の sixer 則 `t = m + 1` を文字等式として導出し、25 類の実現性を数える。")
add()
add("## 結果")
add()
s = model["sixers"]
add("| 対象 | 数 |")
add("|---|---|")
add("| sixer | %d |" % s["count"])
add("| double six | %d |" % s["double_sixes"])
add("| sixer の軌道 | %d |" % s["orbit"])
add("| sixer の安定化群 | %d（%s） |" % (s["stabiliser_order"], s["stabiliser_kind"]))
add("| double six の安定化群 | %d |" % s["double_six_stabiliser_order"])
add("| 丸 131 の偶成群と一致 | %s |" % ("はい" if s["double_six_stabiliser_equals_round131_group"] else "いいえ"))
add()
c = model["character_identity"]
add("文字等式: %s" % c["statement"])
add()
add("例外 `%d` 個。`S₆` 上の跡の重複度は `%s`。" % (c["violations"], json.dumps(c["trace_multiplicities_on_S6"], sort_keys=True)))
add()
add("理由: %s（格子の指数は `%s`）。" % (c["why"], model["lattice"]["index"]))
add()
add("## 25 類（S₆ に入るかで分ける）")
add()
add("| 位数 | 周期型 | t | サイズ | 固定 sixer | S₆ |")
add("|---|---|---|---|---|---|")
for r in model["classes"]:
    ct = ",".join(str(x) for x in r["cycle_type"])
    add("| %d | `%s` | %d | %d | %d | %s |" % (r["order"], ct, r["trace"], r["size"],
                                                r["sixers_fixed"], "はい" if r["in_s6"] else ""))
add()
add("`S₆` に入るのは 11 類ちょうど。二重数え上げで `Σ サイズ × 固定 sixer 数 = 72 × 720 = 51840`。")
add()
add("## 周期型の衝突（周期型は類を決めない）")
add()
add("| 周期型 | 跡の値 |")
add("|---|---|")
for k, v in sorted(model["cycle_type_collisions"].items()):
    add("| `%s` | %s |" % (k, sorted(v)))
add()
add("## 明示的な曲面で類まで同定できたもの")
add()
add("| 曲面 | 位数 | t | サイズ | S₆ | 出典 |")
add("|---|---|---|---|---|---|")
for w in model["witnesses"]:
    add("| %s | %d | %d | %d | %s | %s |" % (w["name"], w["order"], w["trace"], w["size"],
                                             "はい" if w["in_s6"] else "いいえ", w["source"]))
add()
if "shapes" in model:
    add("## 6 点の一般位置の閾値")
    add()
    add("| q | PG(2,q) の点 | 6-arc | 一般位置 |")
    add("|---|---|---|---|")
    for q in ("2", "3", "4", "5"):
        r = model["shapes"][q]
        add("| %s | %d | %d | %d |" % (q, r["points"], r["six_arcs"], r["general_position"]))
    found = [q for q in ("7", "8", "9", "11", "13") if model["shapes"].get(q, {}).get("found")]
    add("| %s | — | — | 存在 |" % ", ".join(found))
    add()
    add("奇 q では最大 arc が q+1 点で (q+1)-arc はすべて円錐曲線なので、q=5 の 6-arc 3100 個は")
    add("すべて円錐曲線（個数 5⁵−5² と一致）で一般位置にならない。偶 q は最大 arc が q+2 点なので")
    add("q=4 で 6 点が取れる。よって一般位置の 6 点は q=4 か q≧7 のときに限る。")
    add()
if model.get("orbits"):
    add("## 11 類の証明書（F_7 上の 6 点配置）")
    add()
    add("| S₆ の周期型 | 27 直線上の周期型 | 位数 | t |")
    add("|---|---|---|---|")
    for r in model["orbits"]:
        add("| `%s` | `%s` | %d | %d |" % (r["s6_cycle_type"], r["cycle_type_on_27_lines"],
                                            r["order"], r["trace"]))
    add()
if model.get("determine"):
    d = model["determine"]
    add("## 何個の点数で類が決まるか")
    add()
    add("| k | 1 | 2 | 3 | 4 |")
    add("|---|---|---|---|---|")
    add("| 分離される類の数 | %s | %s | %s | %s |" % tuple(
        d["distinct_prefixes"][str(k)] for k in (1, 2, 3, 4)))
    add()
    add("4 個で 25 類が全部分かれる（3 個では 1 組残る）。有理直線の本数 `m` は 2 個で決まる。")
    add()
if model.get("incidence"):
    inc = model["incidence"]
    add("## 古典的な数え上げは類を決めない")
    add()
    add("| 使う数え上げ | 分離される類の数 |")
    add("|---|---|")
    for row in inc["separation"]:
        if row["separates"] >= 19 or len(row["fields"]) <= 1:
            add("| %s | %d |" % ("+".join(row["fields"]), row["separates"]))
    add()
    add("4 つ全部でも 24/25。残る 1 対は両方 (直線, 平面, sixer, double six) = (0, 1, 0, 0) で、")
    add("位数 6 の `t=2` と位数 12 の `t=0`。点数では区別できるのに古典的な数え上げでは区別できない。")
    add()
    add("固定個数を捨てて 45 平面上の置換の周期型を取ると、これも 24/25 だが残る対は別")
    add("（位数 4 の `t=3` と `t=−1`）。2 つの残る対は互いに素なので、周期型に有理直線の本数を")
    add("足すと 25 類すべてが分かれる（有理 double six 数でも同じ、有理平面の数では 24 のまま）。")
    add()
if model.get("census"):
    ce = model["census"]
    add("## 位数 8 の類は F_2 で実現する")
    add()
    add("証人: `x³+x²y+x²z+x²w+xyz+xw²+y²z+y²w+yz²+yzw+yw²+z³+zw²`（`F_2`、13 項）")
    add()
    add("| q | %s |" % " | ".join(sorted(ce["counts"], key=int)))
    add("|---|%s|" % "---|" * len(ce["counts"]))
    add("| #X | %s |" % " | ".join(str(ce["counts"][q]) for q in sorted(ce["counts"], key=int)))
    add("| t | %s |" % " | ".join(str(x) for x in ce["t_sequence"]))
    add()
    add("`t = 1,3,1,−1,1` は `t₅ = t₃` で `U⁸ = 1`、`t₄ = −1` で位数が 4 でも 2 でもないことを示す。")
    add("特異点は `F_2..F_16` の全数走査で無し。類は位数 8・周期型 `(8,8,8,2,1)`・`t₁ = 1`。")
    add()
if model.get("singularity"):
    sg = model["singularity"]
    add("## 特異点走査は 4 段で足りる")
    add()
    add("三次曲面の特異点集合は Galois 安定な直線か高々 4 点なので、F_q..F_{q^4} の 4 段で全部見つかる。")
    add("q=3 の実測（%d 標本）: level 1 が %d、level 2 が %d（F_q だけでは %d 個を取り逃す）。"
        % (sg["samples"], sg["first_level"].get("1", 0), sg["first_level"].get("2", 0),
           sg["first_level"].get("2", 0)))
    add("F_2 の国勢調査で見つかった『F_16 でのみ特異』は段 4 の実例で、bound が tight である。")
    add()
if model.get("sweep"):
    sw = model["sweep"]
    add("## 全数掃査: 残る 3 類は F_2 に不在")
    add()
    add("F_2 上の三次形式は 2^20 − 1 = %d 個。点数の安い順に枝刈りして全数を走査した:"
        % sw["total_forms"])
    add()
    add("| 段 | 通過 |")
    add("|---|---|")
    add("| `#X(F_2)` が目標値 | %d |" % sw["reached_f4"])
    add("| `#X(F_4)` も一致 | %d |" % sw["reached_f8"])
    add("| `#X(F_8)` も一致 | %d |" % len(sw["hits"]))
    add()
    add("三つ組が一致する形式が無いので、3 類は `F_2` 上の滑らかな三次曲面の Frobenius 類として")
    add("**存在しない**（所要 %d 秒）。" % sw["seconds"])
    add()
if model.get("ledger"):
    lg = model["ledger"]
    add("## 25 類の台帳")
    add()
    add("`F_2` で明示的に実現: **%d 類**。欠けている %d 類のうち 4 類は `S_6` で `q=3` か `q=4` に"
        "存在し（明示式はない）、残る **%d 類はどこにも実現がない**。"
        % (lg["realised_over_f2"], lg["missing_over_f2"], len(lg["unrealised_anywhere"])))
    add()
    add("| 位数 | t | 類のサイズ | 一様分布なら 654 標本で期待される数 |")
    add("|---|---|---|---|")
    for r in lg["unrealised_anywhere"]:
        add("| %d | %d | %d | %.1f |" % (r["order"], r["trace"], r["size"],
                                         r["size"] / 51840.0 * 654))
    add()
    add("いずれも `S_6` の外（sixer 構成で絶対に出ない）。サイズ比例の期待に対して 0 個なので、")
    add("`F_2` の分布はサイズ比例からも大きくずれている。")
    add()
if model.get("constructed"):
    add("## sixer から三次方程式へ（F_2 の 2 類）")
    add()
    add("| 型 | 項数 | #X(F_2), #X(F_4), #X(F_8), #X(F_16) | 類 |")
    add("|---|---|---|---|")
    for key, rec in model["constructed"].items():
        if not rec.get("ok"):
            continue
        add("| `%s` | %d | %s | %s |" % (key, len(rec["terms"]),
                                         ", ".join(str(x) for x in rec["counts"]),
                                         "`t` 列から"))
    add()
    add("国勢調査に出なかった 2 類を、6 点配置から反標準写像で構成した。関係式は PG(2,F_16) の全点で")
    add("課す（配置の体 F_4 の 21 点では足りず核が 6 次元になる）。")
    add()
if model.get("class_census"):
    cc = model["class_census"]
    add("## F_2 の Frobenius 類の国勢調査")
    add()
    add("標本 %d（滑らか %d）で **%d 類**を観測。S₆ の中が %d 類、外が %d 類。"
        % (cc["samples"], cc["smooth"], cc["classes"], cc["inside_s6"], cc["outside_s6"]))
    add("点数が類に一致しない曲面が %d 個あり、それらは F_16 などで特異（点数は滑らかさの鋭い判定）。"
        % cc["inconsistent"])
    add()
    add("| 位数・周期型・t | 標本数 |")
    add("|---|---|")
    for k, v in list(cc["distribution"].items())[:18]:
        add("| `%s` | %d |" % (k, v))
    add()
if model.get("census", {}).get("minimal_field"):
    mf = model["census"]["minimal_field"]
    add("## 最小の体（S₆ の 11 型）")
    add()
    add("| 最小 q | 型 | 型数 |")
    add("|---|---|---|")
    for q in (2, 3, 4):
        types = [k for k, v in mf["minimal_q"].items() if v == q]
        add("| %d | %s | %d |" % (q, ", ".join("`%s`" % x for x in types), len(types)))
    add()
    add("F_2 は全数、F_4 は witness、F_3 は全数（`(2,2,1,1)` と `(1^6)` が 0 個）に支えられている。")
    add()
if model.get("census", {}).get("f2_sixer_table_full"):
    ft = model["census"]["f2_sixer_table_full"]
    add("## F_2 上の sixer 実現（S₆ の 11 型すべて全数）")
    add()
    add("| 軌道型 | 6 点集合 | 3 点共線なし | 一般位置 |")
    add("|---|---|---|---|")
    for lam, r in ft.items():
        add("| `%s` | %d | %d | %d |" % (lam, r["sets"], r["no_three_collinear"],
                                         r["general_position"]))
    add()
    add("実現するのは 7 型、(4,2)・(3,3)・(2,2,1,1)・(1^6) の 4 型だけが落ちる。")
    add()
if model.get("census", {}).get("f2_sixer_table"):
    tab = model["census"]["f2_sixer_table"]["types"]
    add("## F_2 で sixer 実現できる軌道型（全数）")
    add()
    add("| 軌道型 | 6 点集合 | 3 点共線なし | 一般位置 |")
    add("|---|---|---|---|")
    for lam in ("(4, 2)", "(2, 2, 1, 1)", "(1, 1, 1, 1, 1, 1)",
                "(4, 1, 1)", "(2, 2, 2)", "(2, 1, 1, 1, 1)"):
        r = tab[lam]
        add("| `%s` | %d | %d | %d |" % (lam, r["sets"], r["no_three_collinear"],
                                         r["general_position"]))
    add()
    add("`(4,2)` の 84 個はすべて円錐曲線上にあるので一般位置が 0。したがって位数 4 の `(4,2)` の類は")
    add("`F_2` 上に存在せず、K2591 の 3 個衝突対は `F_2` では実現しない。")
    add()
add("## 検証")
add()
add("- ゲート %d 個、失敗 %d 個（`run.py`）。" % (model["gates_total"], model["gates_failed"]))
add("- テスト 16 個（`python -m unittest test_sixer`）。")
add("- 変異 %d 個中 %d 個が kill、生存 %d、時間切れ %d（無変異の対照を通した上で）。"
    % (mutants["count"], mutants["killed"], mutants["survived"],
       mutants.get("timeout", 0)))
add()
add("## 使い方")
add()
add("```sh")
add("uv run --locked python run.py          # ゲートと output/model.json")
add("uv run --locked python -m unittest test_sixer")
add("uv run --locked python mutate.py      # 変異テスト（無変異の対照を含む）")
add("uv run --locked python make_readme.py # この README を model.json から再生成")
add("```")
add()
add("## 前提")
add()
add("モデル・群の列挙・跡 oracle は `research/experiments/w3q-e6-trace-set-20261217/e6.py`")
add("（丸 131）をそのまま使う。標数 3 は除く。")
io.open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
print("README written:", len(L), "lines")
