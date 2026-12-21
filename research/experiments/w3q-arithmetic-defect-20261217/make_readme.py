"""Generate README.md from output/model.json, so no number is typed twice."""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "output", "model.json"), encoding="utf-8") as fh:
        m = json.load(fh)
    lines = []
    add = lines.append
    add("# 三次曲面の有理点数の算術欠損則")
    add("")
    add("`X ⊂ PG(3,q)` を滑らかな三次曲面とし、互いに交わらない 6 直線の集合が")
    add("Frobenius で保たれている（Galois 安定な sixer を持つ）とする。`m` をそのうち")
    add("`F_q` 有理な直線の本数とすると")
    add("")
    add("```")
    add("  #X(F_q) = q² + q + 1 + m q,      t := (#X − 1 − q²)/q = m + 1")
    add("```")
    add("")
    add("`6 − m` は 2 以上の Galois 軌道の和なので `m ∈ {%s}`、`t ∈ {%s}`。"
        % (",".join(map(str, m["law"]["rational_counts"])), ",".join(map(str, m["law"]["traces"]))))
    add("とくに `t = 6` は起こらず `#X = q² + 6q + 1` は現れない。")
    add("")
    add("## Fermat 三次 `x₀³+x₁³+x₂³+x₃³ = 0`")
    add("")
    add("| `q` | `#X(F_q)` | `q²+q+1` | `q²+7q+1` | `t` |")
    add("|---|---|---|---|---|")
    for q in sorted(int(k) for k in m["fermat"]):
        n = m["fermat"][str(q)]
        add("| %d | %d | %d | %d | %+d |" % (q, n, q * q + q + 1,
                                            q * q + 7 * q + 1, (n - 1 - q * q) // q))
    add("")
    add("`t = 7` は `3 | q−1`（27 直線がすべて有理）のとき、`t = 1` は `m = 0`、")
    add("すなわち族の最小値である。`3 ∤ q−1` なら `x ↦ x³` が `F_q` の全単射なので")
    add("解の個数が非零線形形式のそれに等しく、射影点は `q²+q+1` になる。")
    add("")
    add("## sixer を指定した構成")
    add("")
    add("平面上の Galois 安定 6 点集合（`m` 個の有理点＋残りを 2 次・3 次軌道）から")
    add("`|3H − S|` の 4 次元系で `PG(2) → PG(3)` を作り、消去で方程式を出して数えた。")
    add("")
    add("| `q` | `m=0` | `m=1` | `m=2` | `m=3` | `m=4` |")
    add("|---|---|---|---|---|---|")
    for q in sorted({row["q"] for row in m["constructions"]}):
        cells = []
        for mm in range(5):
            hit = [r for r in m["constructions"]
                   if r["q"] == q and r["m"] == mm]
            cells.append(str(hit[0]["points"]) if hit else "-")
        add("| %d | %s |" % (q, " | ".join(cells)))
    add("")
    add("`m = 6`（有理 sixer）は `q²+7q+1` で、上の Fermat の `3 | q−1` の欄がそれを与える。")
    add("")
    add("## sixer 仮定の外側")
    add("")
    add("| `q` | 観測された点数 | `t` |")
    add("|---|---|---|")
    for q in sorted(int(k) for k in m["random_census"]):
        vals = m["random_census"][str(q)]
        ts = sorted({(n - 1 - q * q) // q for n in vals})
        add("| %d | %s | %s |" % (q, ", ".join(map(str, vals)),
                                  ", ".join("%+d" % t for t in ts)))
    add("")
    add("全曲面で `#X ≡ 1 (mod q)`。しかし `%d` 件が `q²+q+1` を下回る"
        % len(m["random_below_lower_bound"]))
    add("（最小は `F_4` の %d 点、`t = %d`）。したがって `q²+q+1` は"
        % (min(r["points"] for r in m["random_below_lower_bound"]),
           min(r["trace"] for r in m["random_below_lower_bound"])))
    add("曲面一般の下界ではなく、sixer 仮定の下でのみ成り立つ。")
    w = m["t_minus_2_witness"]
    add("")
    add("下側の端は `q²+q+1` ではなく `(q−1)²` である。`F_%d` の 16 項の三次形式"
        % w["q"])
    add("（16 項、`run.py` の `TMINUS2`）が滑らかで `#X = %d = (q−1)²`、`t = %d` を"
        % (w["points"], w["trace"]))
    add("与える。これは `t = −2` の明示的な証人であり、`q²+q+1` が下界でないことの")
    add("直接の反例でもある。")
    add("")
    add("## ゲート")
    add("")
    gates = m["gates"]
    failed = [g for g in gates if not g["ok"]]
    add("`run.py` は %d ゲートを実行し、失敗は %d。`model.json` は byte 同一で"
        % (len(gates), len(failed)))
    add("再生成できる（`timing.json` は別ファイル）。")
    add("")
    add("```")
    add("uv run --locked python run.py")
    add("uv run --locked python -m unittest discover -s . -p 'test_*.py'")
    add("```")
    add("")
    with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8",
              newline="\n") as fh:
        fh.write("\n".join(lines))
    print("wrote README.md, %d lines" % len(lines))


if __name__ == "__main__":
    main()
