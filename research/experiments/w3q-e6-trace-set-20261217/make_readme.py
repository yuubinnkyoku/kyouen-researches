"""Regenerate README.md from output/model.json.  Never hand-edit the README."""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(HERE, "output", name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    model = load("model.json")
    mutants = load("mutants.json")
    traces = model["trace_multiplicities"]
    lines = []
    add = lines.append
    add("# W(E6) の跡と滑らかな三次曲面の点数和の 9 値")
    add("")
    add("丸 131。`output/model.json` から自動生成している（この README を手で編集しない）。")
    add("再生成は `python run.py && python make_readme.py`。")
    add("")
    add("## 何を計算したか")
    add("")
    add("滑らかな三次曲面の 27 直線が張る Neron–Severi 格子")
    add("`NS = Z^7 = <H, e_1..e_6>`（形式 `diag(1,−1,−1,−1,−1,−1,−1)`、超平面類 `h = 3H − Σe_i`、")
    add("`h·h = 3`）を取り、27 直線の置換が誘導する等長写像 `U` の跡を全 51840 元で求めた。")
    add("")
    add("- 27 直線類は `srg(27,10,1,5)`、階数 7、`Σ[L_i] = 9h`")
    add("- `h^⊥` の根は 72 個（形状 %s）" % json.dumps(model["lattice"]["root_shapes"],
                                                   ensure_ascii=False, sort_keys=True))
    add("- 生成系 6 元の閉包の位数 = %d" % model["group"]["order"])
    add("")
    add("## 跡の値域")
    add("")
    add("| `t` | 重複度 |")
    add("|---|---|")
    for key in sorted(traces, key=lambda k: int(k)):
        add("| %s | %d |" % (key, traces[key]))
    add("")
    add("和 = %d、`t = 6` は 0 回。" % sum(traces.values()))
    add("")
    add("## 指標の分解（文字表を使わない）")
    add("")
    ch = model["characters"]
    add("```")
    add("⟨χ27,χ27⟩ = %d   ⟨χNS,χNS⟩ = %d   ⟨χ27,χNS⟩ = %d" % (
        ch["norm_chi27"], ch["norm_chiNS"], ch["pairing"]))
    add("⟨χNS,1⟩ = %d   ⟨χ27−χNS,χ27−χNS⟩ = %d   ⟨χNS−1,χNS−1⟩ = %d" % (
        ch["trivial_parts_are_one"], ch["norm_chi20"], ch["norm_reflection"]))
    add("```")
    add("")
    add("次元 27 = 1+6+20、7 = 1+6 と合わせて `27 点置換指標 = 1+6+20`、`NS 指標 = 1+6`。")
    add("")
    add("## 25 類")
    add("")
    add("`(位数, 周期型, 跡)` で分けた 25 群。サイズは既存の `characters.json` の GQ(2,4) の類サイズと一致する。")
    add("")
    add("| 位数 | 周期型 | `t` | 固定直線 | 類サイズ |")
    add("|---|---|---|---|---|")
    for row in model["classes"]:
        ctype = " ".join(str(x) for x in row["cycle_type"])
        add("| %d | %s | %d | %d | %d |" % (row["order"], ctype, row["trace"],
                                            row["cycle_type"].count(1), row["size"]))
    add("")
    add("周期型が `t` を決めない例: %s" % ", ".join(
        "·".join(str(x) for x in k) for k in model["class_info"]["ambiguous_cycle_types"]))
    add("")
    add("## 点数和の 9 値")
    add("")
    add("| `q` | 取り得る `#X(F_q)` |")
    add("|---|---|")
    for q in sorted(model["spectrum_by_q"], key=int):
        add("| %s | %s |" % (q, ", ".join(str(x) for x in model["spectrum_by_q"][q])))
    add("")
    add("`q²+6q+1` はどの `q` でも現れない。最小値は `(q−1)²`（`t = −2`）、最大値は `q²+7q+1`（`t = 7`）。")
    add("")
    add("## 明示的な曲面")
    add("")
    geo = model["geometry"]
    add("| 曲面 | 点数 | `t` |")
    add("|---|---|---|")
    for name, key in (("Fermat", "fermat"), ("F_5 の 16 項曲面", "witness5"), ("F_4 の 9 点曲面", "min4")):
        for Q in sorted(geo[key], key=int):
            row = geo[key][Q]
            add("| %s, `F_%s` | %d | %s |" % (name, Q, row["points"], row["trace"]))
    add("")
    add("9 点曲面は `t_1 = −2` から `U` の位数が 3 と決まるので、`F_16` で `t_2 = −2`・`F_64` で `t_3 = 7` は予測。")
    add("")
    add("## 罠")
    add("")
    trap = geo["embedding_trap"]
    add("同じ整数係数リストを体の埋め込みを経ずに `GF(16)` で読むと `#X = %d`（正しい base change は %d）になる。"
        % (trap["naive_points"], trap["correct_points"]))
    add("`fields.py` の符号化は体ごとに選んだ剰余多項式の根を基底にするので、それは別の曲面を数えている。")
    add("")
    add("## ゲート・テスト・変異")
    add("")
    add("- ゲート %d 個、失敗 %d 個" % (model["gates_total"], model["gates_failed"]))
    add("- テスト 25 個（`python -m unittest test_trace`）")
    add("- 変異 %d 個中 %d 個が kill、生存 %d 個（無変異の対照を通した上で）"
        % (mutants["count"], mutants["killed"], mutants["survived"]))
    add("")
    add("生存した 1 個は**等価な変異体**: `GF(4)` の剰余多項式 `x²+x+1` は回文なので、")
    add("Horner を逆順にしても同じ根が見つかる。等価であることは、桁を落とす変異")
    add("（`digits` → `digits[:1]`）が埋め込みのテストを落とすことで確かめた（`321 != 225`）。")
    add("")
    add("## 限界")
    add("")
    add("- 9 値すべてが実際の Frobenius として実現することは主張しない。")
    add("- 標数 3 は除く（Fermat が三重平面に崩壊する）。")
    add("- `t ≠ 6` は群の全列挙に依拠する。1 の冪根の和による軟らかい議論は 5 = 1+1+1+1+ζ₆+ζ̄₆ で破れる。")
    add("")
    with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    print("README.md written (%d lines)" % len(lines))


if __name__ == "__main__":
    main()
