"""Generate README.md from output/model.json.  Never edit the README by hand.

Run:  python run.py && python lines25.py && python mutate.py && python make_readme.py
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    path = os.path.join(OUT, name)
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def main():
    model = load("model.json")
    lines = load("lines25.json")
    mutants = load("mutants.json")
    if model is None:
        raise SystemExit("run.py has not been run")

    L = []
    add = L.append

    add("# 三次曲面のゼータ関数は Frobenius の共役類で決まり、点数では決まらない")
    add("")
    add("丸 132。`output/model.json` から自動生成している（この README を手で編集しない）。")
    add("再生成は `python run.py && python lines25.py && python mutate.py && python make_readme.py`。")
    add("")
    add("## 何を計算したか")
    add("")
    add("滑らかな三次曲面 `X ⊂ PG(3,q)`（`p ≠ 3`）の 27 直線が誘導する")
    add("Neron–Severi 格子 `NS = Z^7` の等長写像 `U` を取る。`K2537` の跡公式")
    add("")
    add("```")
    add("#X(F_{q^n}) = 1 + q^{2n} + q^n · tr(U^n | NS)      (n ≥ 1)")
    add("```")
    add("")
    add("の `n = 1` だけを見るのが点数 `t = tr(U)` で、これは 9 値しか取らない（`K2537`）。")
    add("本項は `n` を全部見る。ゼータ関数は")
    add("")
    add("```")
    add("Z(X,T) = 1 / ((1−T)(1−q²T)·Q(qT)),    Q(z) = det(I − zU) = Σ c_k z^k")
    add("```")
    add("")
    add("で、`Q` は `χ_U(x) = Σ c_k x^{7−k}` の係数をそのまま並べた整数 7 次多項式。")
    add("つまり**ゼータ関数は `U` の特性多項式そのもの**で、`q` には代入でしか依存しない。")
    add("")
    add("## 主結果: 25 類が 25 個の異なるゼータ関数を与える")
    add("")
    add("`W(E₆)` の**真の共役類**を生成系による共役 BFS で分解すると 25 類（サイズの和 51840）。")
    add("各類の代表元で `χ_U` を厳密に計算すると **25 個すべてが相異なる**。したがって")
    add("")
    add("```")
    add("ゼータ関数 ↔ Frobenius の W(E₆) 共役類      は全単射")
    add("```")
    add("")
    add("で、**同スペクトルな 2 類は存在しない**。`K2500` の SRG 同スペクトル対の類似は")
    add("三次曲面では起こらない、というのが計算の答え。")
    add("")
    amb = model["ambiguity_table"]
    add("## 点数だけでは何が決まらないか")
    add("")
    add("同じ `t` を持つ類の個数（曖昧さの表）。")
    add("")
    add("| `t` | 類の個数 |")
    add("|---|---|")
    for k in sorted(amb, key=lambda x: int(x)):
        add("| %s | %d |" % (k, amb[k]))
    add("")
    add("`Σ = %d`。**`t` が類を決めるのは `t ∈ {−2, 4, 5, 7}` のときだけ**で、")
    add("`t = 1` では 6 類が同じ点数 `1 + q² + q` を与える。")
    add("")
    add("## 7 個の拡大体の点数で類が決まる")
    add("")
    add("`t_1, ..., t_7` から Newton の恒等式で `χ_U` が復元できる（全 25 類で直接計算と一致）。")
    add("つまり `F_q, F_{q^2}, ..., F_{q^7}` での点数を数えれば Frobenius の共役類が決まる。")
    add("")
    orders = model["order_distribution"]
    add("位数の分布: " + "、".join("`%s` → %d" % (k, orders[k])
                                  for k in sorted(orders, key=lambda x: int(x))) + "。")
    add("各元の位数は 12 以下なので、点数列の周期は 12 以下（実測では最小周期 = 位数）。")
    add("")
    add("## 幾何: Fermat 三次曲面の Frobenius は対合")
    add("")
    add("Fermat 三次曲面 `x³+y³+z³+w³ = 0` を `F_2` 上で取り、同じ曲面を")
    add("`F_2, F_4, F_8, F_16` で数えると")
    add("")
    add("| 体 | 点数 | `t` |")
    add("|---|---|---|")
    for r in model["fermat_sequence"]:
        add("| `F_%d` | %d | %d |" % (r["q"], r["points"], r["t"]))
    add("")
    add("`t = 1, 7, 1, 7`。`t_2 = 7 = dim NS` は `U² = I` を意味するので、Fermat の")
    add("Frobenius は位数 2 の対合（類サイズ 540、周期型 `2¹² 1³`、固定直線 3 本）。")
    add("有理直線を直接数えると `F_5` で **3 本**、`F_25` で **27 本** で予測どおり。")
    add("")
    add("## 主結果 2: `F_q` の点数は算術を決めない")
    add("")
    add("`F_5` 上の 2 曲面。")
    add("")
    add("| 曲面 | 方程式 | `#X(F_5)` | `#X(F_25)` | `t_1` | `t_2` | 有理直線 (`F_5`) |")
    add("|---|---|---|---|---|---|---|")
    names = {"X_fermat": "`x³+y³+z³+w³`", "Y_cross_term": "`x³+y³+z³+w³+x²y`"}
    for r in model["witness"]:
        add("| %s | %s | %d | %d | %d | %d | %d |"
            % (r["surface"], names.get(r["surface"], "?"), r["points_F5"], r["points_F25"],
               r["t_F5"], r["t_F25"], r["lines_F5"]))
    add("")
    add("`#X(F_5) = 31` が一致するのに `#X(F_25)` は 801 と 651 で違う。両方とも")
    add("`F_5` と `F_25` で特異点なし（三次曲面の特異点集合は線形空間で、Galois 安定な")
    add("線形空間は基礎体上定義されるので `F_5` 上の検査で十分）。")
    add("")
    add("`Y` は位数 6・周期型 `6 6 6 6 3` の類で、点数列は `1,1,1,1,1,7,...`（周期 6）。")
    add("`t_1..t_3` は幾何で確認済み、`t_4..t_6` は予測。")
    add("")
    add("## 罠: 対角三次曲面では証人が作れない")
    add("")
    add("`F_5` 上の対角三次曲面 `Σ a_i x_i³`（全 `a_i ≠ 0`）は 64 個あるが、")
    add("`F_5*` の全元が `F_25` で立方になるので、どれも `F_25` 上で Fermat と同型。")
    add("実測でも 64 個すべて `(t_1, t_2) = (1, 7)`。**証人には交差項が必要**。")
    add("")
    if lines is not None:
        add("## `F_25` の有理直線（重いゲートは別ファイル）")
        add("")
        for s in lines["surfaces"]:
            add("- `%s`: `F_25` 上の有理直線 %d 本（予測 %d）"
                % (s["surface"], s["rational_lines_over_F25"], s["predicted"]))
        c = lines["control_fermat_over_F4"]
        add("- 対照: `F_4` 上の Fermat は %d 本（予測 %d、`PG(3,4)` の直線は %d 本）"
            % (c["rational_lines"], c["predicted"], c["lines_in_PG3"]))
        add("")
        add("`F_{5^n}` 有理直線の本数 = `U^n` の 27 直線上の固定点数。`X` は `U² = I` なので")
        add("`F_25` で全 27 本、`Y` は `U²` が 3-サイクルなので 0 本。")
        add("")
    add("## ゲート・テスト・変異")
    add("")
    add("- ゲート %d 個、失敗 %d 個" % (model["gates_total"], model["gates_failed"]))
    if lines is not None:
        add("- `lines25.py` のゲート %d 個、失敗 %d 個"
            % (lines["gates_total"], lines["gates_failed"]))
    add("- テスト 26 個（`python -m unittest test_zeta`）")
    if mutants is not None:
        add("- 変異 %d 個中 %d 個 kill、生存 %d 個（無変異の対照を通した上で）"
            % (mutants["count"], mutants["killed"], mutants["survived"]))
    add("")
    add("## 罠（回帰として固定したもの）")
    add("")
    add("- **多項式の割り算は除数を monic にしないと止まらない。** 定数除数のとき")
    add("  被除数の最高次が消えず、非零剰余を巡回して Rabin 判定が無限ループする（実測）。")
    add("- **整除判定の向き。** `chi | big` は `big mod chi == 0`。逆に書くと次数の都合で")
    add("  `chi` 自身が返り、25 類すべてが「非整除」になった（実測）。")
    add("- **`chi | x^o − 1` は誤り。** 固有値が重複するので `chi` は `x^o − 1` を割らない。")
    add("  正しい判定は `chi | (x^o − 1)^7`。")
    add("- **等長写像の転置。** 幾何的な `U` は `G⁻¹CᵀPC` の**転置**。跡と特性多項式は")
    add("  転置不変なので `K2537` の数値は影響を受けないが、`U h = h` は転置でないと壊れる。")
    add("- **`det(I − xU)` の係数は `chi` の係数をそのまま並べたもの**（逆順ではない）。")
    add("")
    add("## 限界")
    add("")
    add("- 25 類のうちどれが実際に Frobenius として実現するかは、本項では対合類と位数 6 類")
    add("  くらいしか確定していない。全 25 類の実現性は未解決。")
    add("- 標数 3 は除く（Fermat が三重平面に崩れる）。")
    add("- 滑らかさは `F_q` と `F_{q²}` で確認した。特異点集合が線形空間であることを使って")
    add("  おり、これは三次曲面の分類に依る。")
    add("- `Y` の `t_4, t_5, t_6` は群論からの予測で、幾何では `t_3` まで確認した。")
    add("")

    with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L))
    print("wrote README.md (%d lines)" % len(L))


if __name__ == "__main__":
    main()
