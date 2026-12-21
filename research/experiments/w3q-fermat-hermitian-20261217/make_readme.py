"""Generate README.md from output/model.json.  Never edit README.md by hand."""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name="model.json"):
    with open(os.path.join(HERE, "output", name), encoding="utf-8") as f:
        return json.load(f)


def main():
    m = load()
    t = m["tritangent"]
    s = m["split"]
    w = m["witness"]

    sweep_rows = m["sweep"]
    rows = []
    for r in sweep_rows:
        identity = {True: "成り立つ", False: "成り立たない", None: "未検査"}[
            r["jmi_identity_holds"]]
        cross = str(r["crossings"]) if r["jmi_identity_holds"] else "—"
        rows.append("| %s | %d | %d | %d | %s | %s | %s |" % (
            r["label"], r["q"], r["tritangent_planes"], r["triangles"],
            r["weight_split"].get("2", 0), identity, cross))

    mat = w["matrix"]
    mat_txt = "\n".join("  " + " ".join(str(x) for x in row) for row in mat)

    text = f"""# 標数 2 の Fermat 三次の余分な自己同型 — 45 三接平面の 18+27 分裂は標数 2 では内在的でない

丸 128。Fermat 三次 `x0^3+x1^3+x2^3+x3^3 = 0` を `PG(3,q)` で扱う。
生成は `python run.py`（{m["gates_total"]} ゲート、失敗 {m["gates_failed"]}）、
`model.json` の digest は `{m["digest"]}`、テストは `python -m unittest test_herm`（38 件）。

## 主結果

`S = sum_j x_j`、`y_i = S + x_i` とすると `y = (J − I)x`（`J` は全 1 行列）で、標数 2 では

```
F(y) = sum_i (S + x_i)^3
     = sum_i (S^3 + S^2 x_i + S x_i^2 + x_i^3)      （3 = 1 mod 2）
     = 4S^3 + S^2 S + S S^2 + F(x)
     = 0    + S^3   + S^3   + F(x)
     = F(x)
```

（`sum x_i = S`、標数 2 で `sum x_i^2 = S^2`。）つまり **`J − I` は標数 2 のすべての
`F_q`（`q = 2^m`）で `X` の自己同型**である。`J − I` は対合（`(J−I)^2 = J^2 + I = I`、
`J^2 = 4J = 0`）で対称なので、平面の共変数にはそのまま `u -> (J−I)u` として作用する。

これが効くのは、45 三接平面の 18+27 分裂（丸 126 の K2524）が

- **奇標数**では「18 = 共点（星）、27 = 三角形」という内在的な区別そのもの
- **標数 2**では 45 すべてが共点になり、区別は対角座標の重み（2 か 4 か）にしか残らない

からである。そして `J − I` は 45 平面を保ったまま **24 平面を分裂の反対側へ移す**:

- 同一 pairing -> 3 つの pairing: {w["moves_across_split"] // 2} 平面
- 3 つの pairing -> 同一 pairing: {w["moves_across_split"] // 2} 平面

したがって標数 2 では 18 と 27 は内在的な部分集合ではない。`F_4` に限った話ではなく、
**標数そのもの**が効いている。

## 体ごとの結果

| 体 | q | 三接平面 | 三角形 | 重み 2 | `J − I` は自己同型か | 分裂をまたぐ平面 |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

読み方: 標数 2 の 3 体（`F_4`, `F_16`, `F_64`）はどれも 45 平面・三角形 0・重み 2 が 18 で、
`J − I` が自己同型として働き 24 平面を移す。奇標数の 2 体（`F_7`, `F_13`）は 45 平面・
三角形 27 で、`J − I` は自己同型でない（`F_7` で {m["sweep"][3]["identity_violations"]} 個の
ベクトルで恒等式が破れる）。重み 2 が 18 個という点は**全 5 体で共通**で、これは共変数の
性質だから体によらない。

## q=4 では Hermitian 曲面そのもの

`F_4` では `x^3 = x^(q+1)`（`q = 2`）なので `X` は Hermitian 曲面 `H(3,4)` と一致する。
この場合に限り、45 三接平面は 45 点の極平面と一対一に対応し（極性
`u -> (u0^2,u1^2,u2^2,u3^2)`）、各点を通る 3 直線はその点の極平面に載る 3 直線と一致する。
`H(3,4)` の点グラフと平面共有グラフはどちらも `srg(45,12,3,3)` で、極性はその間の
グラフ同型になる。

ただし **`q = 4` は特別ではない。** 上の `J − I` は `F_2` 成分しか持たないので
`F_16` でも `F_64` でも同じように働く。`q = 4` が特別なのは Hermitian 極性で
45 平面と 45 点が全単射になる点だけで、分裂の崩壊は標数 2 全体で起きている。

```
{mat_txt}
```

これが `q = 4` での反証行列 `J − I` で、`(g^2)^T g = I`（ユニタリ）でもある。

## 較正

- `PG(3,4)` の 85 点・85 平面・357 直線、各直線 5 点、各点 21 直線を全探索で確認。
- 曲面上の直線は閉形式の 27 本と全探索結果が一致（他に載らない）。
- 極性の対合性を 85 平面すべてで、像が曲面全体と一致することを集合比較で確認。
- `srg` 判定器自体を完全グラフと単一辺グラフで較正してから 45 点に適用。
- 負の較正: 非ユニタリ行列 `x0 -> x0+x1` は `unitary_part` と `preserves_surface` の
  両方で棄却される。奇標数では `J − I` が両方で棄却される。
- `F_16` では 65535 個の全ベクトルで恒等式を確認、`F_64` は先頭 4096 本の標本。
- `model.json` は 2 回実行して byte 同一（`elapsed` は `timing.json` に分離）。

## 途中で見つけた自分の誤り

- 三接平面の共変数を「2 点を消すベクトル」で作っていたが、2 直線が点 `p` で交わるとき
  平面は `p, q, r` の 3 点が張る。`p ∉ span(q,r)` なので 2 行では別の平面が出る。
  135 交差対のうち 65 対で「直線を 1 本も含まない平面」が出て発覚した。
- 奇標数で `z^3 = 1` を使っていたが正しくは `z^3 = −1`。標数 2 では両者が一致するので
  `q = 4` では見えず、`F_7` で三接平面が 45 ではなく 18 になって発覚した。

## 限界

- 群の位数 51840 と 45 平面への推移性は**生成した群**（monomial + Frobenius + `J − I`）
  についての計算で、`Aut(X)` 全体を列挙したものではない。位数が `|PΓU(4,2)|` と一致し、
  `PΓU(4,2)` が `H(3,4)` の自己同型群なので一致する。
- 標数 2 で `Aut(X)` が monomial 群と `J − I` よりさらに大きいかは決めていない。
- 重みの偶奇が接する条件になるのは `F_4` だけで（`F_4^*` の位数が 3 のため）、
  他の体では別の判定になる。本項はその判定を主張しない。
- cap 多項式はこの層を見ない（K2519/K2524）。本ラウンドでも再計算していない。
"""

    path = os.path.join(HERE, "README.md")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", path, len(text), "bytes")


if __name__ == "__main__":
    main()
