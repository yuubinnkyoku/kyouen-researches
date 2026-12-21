---
id: K2097
title: "リンクの PL 球面性を elementary collapse の証明書で判定する計算: M(W(3,3)) の 37,084 リンクを dim 5 から降順に 1 パスで処理し、collapse 693,320 回・facet 候補は最大 13 回。3×3 grid torus が球面証明書に落ちることを負の制御にし、artifact は 2 回の実行で byte 一致する"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "collapse certificate for PL sphere recognition on the cap complex"
- "the links of M(W(3,3)) certified PL spheres one by one"
- "693,320 elementary collapses"
- "collapse 証明書による PL 球面判定"
relations:
- type: depends_on
  target: K2096
  note: "本項の判定結果（37,084 個すべて成功）が K2096 の定理の入力。K2096 は命題、本項は算法とデータを持つ"
- type: related
  target: K2090
  note: "同じ 37,084 個を整数 homology で判定した版。あちらは SNF、こちらは collapse で、使う数学も計算も別"
- type: related
  target: K2011
  note: "`board_complexes` による facet の供給。本項は圧縮も SNF も使わない"
artifacts:
- path: research/experiments/w33-pl-manifold-20261211/pl.py
  role: solver
  note: "coface index（face → その面を含む facet）でリンクを O(1) 回の辞書引きで出し、collapse は free face の worklist で行う。順序はすべて辞書順に固定してあるので digest が再現する"
- path: research/experiments/w33-pl-manifold-20261211/run.py
  role: solver
  note: "`--write` で output/pl.json。timings を入れない canonical JSON。多重度・χ・pure・連結・未判定のどれが崩れても raise する"
- path: research/experiments/w33-pl-manifold-20261211/output/pl.json
  role: data
  note: "sha256 6e5d37e3624143a01fc88ee87d104a63a6490e0e78156c6757dbbe06d63d0dcd、2 回の独立実行で一致。型ごとの digest は『どの面を判定したか・何回目で成功したか・何 step か』を並べた sha256 で、判定の取り違えを検出する"
- path: research/experiments/w33-pl-manifold-20261211/test_pl.py
  role: verifier
  note: "17 tests。engine の較正 6 個、負の制御 1 個、頂点リンク 1 個の走り直し、artifact hash の pin、gate が raise することの確認"
---

# 算法

1. `M(W(3,3))` の 2,880 facet（7-cap）から coface index を作る。面 → その面を
   含む facet のリストで、2,880 × 127 = 365,760 エントリ。
2. 面を**次元の降順**（dim 5 から dim 0）に 1 回だけ走査する。リンク
   `lk(σ) = { F \\ σ : F ⊇ σ }` は index 引きで作る。次元降順なので、リンクの
   頂点リンク（= 次元の 1 つ上の面のリンク）は既に判定済みで、帰納が 1 パスで閉じる。
3. `dim 0` は「2 点」、`dim 1` は「連結かつ 2-正則」で判定する。
4. `dim ≥ 2` は (a) pure・連結、(b) すべての頂点リンクが 1 次元下の球面、
   (c) **facet を 1 枚落として 1 点まで collapse する**、の 3 つを要求する。
   (c) は候補 facet を辞書順に試し、成功した時点で打ち切る。

collapse は free pair（1 枚の面にしか含まれない面と、その面）を worklist で
落とすだけ。1 回の collapse は面の数にほぼ線形で、小さいリンクは数 ms、5 次元の
頂点リンク（4,950 面）は候補を最大 13 回試すので 1 個あたり 1 秒弱である。

# 数値

| 項目 | 値 |
|:--|--:|
| リンク | 37,084 |
| facet | 2,880 |
| 面の総数 | 39,964 |
| collapse の総回数 | 693,320 |
| facet 候補の最大数 | 13 |
| 5 次元リンクで 1 回目が当たった数 | 11/40 |
| 4 次元リンクで 1 回目が当たった数 | 512/540 |
| 3 次元リンクで 1 回目が当たった数 | 2,871/2,880 |

上の 3 行が「探索が効いている」ことの証拠である。2 次元以下は全リンクで 1 回目に
当たるので、探索の必要性は 3 次元以上でしか現れない。

# 制御

期待値はすべて手計算から置いた（実行結果から写していない）。

- `Δ³` は collapse する（7 step）。単体が collapse することの確認。
- `∂Δ³`・`∂Δ⁴` は collapse しない。閉多様体には free face が存在しないので、
  これは engine が「何でも collapse する」わけではないことの確認。
- 3×3 grid torus は collapse しない。閉曲面の非球面の制御。
- `∂Δ⁵` から facet を 1 枚落とした**本物の 4-ball** は collapse する（30 step）。
  次元 4 での陽性の制御。
- **負の制御**: 同じ grid torus に球面証明書を適用すると失敗する（18 facet を
  試して残り > 1）。これが無いと「全リンクが通った」は「常に True を返す関数が
  通った」と区別できない。
- **走り直し**: 頂点リンク 1 個（4,950 面）を artifact とは独立に組み直し、
  証明書が通ることと step 数 > 2,000 を要求する。

# 再現性

`output/pl.json` は timings を含まない canonical JSON で、2 回の独立実行で
sha256 が一致する（`6e5d37e3…`）。型ごとの digest は面のラベル・候補数・step 数を
並べたものなので、どの面をどの順で判定したかまで固定される。artifact は digest を自分の中に持たない
（自己参照のフィールドはファイルを hash して検査できない）。pin はファイル自身の
sha256 で、test が `sha256sum output/pl.json` と同じ計算をする。

# 限界

- 証明書は**十分条件**である。collapse しない PL 球面は存在する（Bing の house は
  collapse しない 3-ball）ので、失敗は「球面でない」を意味しない。今回は全個成功。
- 「facet 候補は最大 13」は**この順序での**上限で、下限でも最適性でもない。
- 順序を固定しているので digest は再現するが、別の順序なら別の digest になる。
  判定結果そのもの（成功・失敗）は順序に依存しうる。
- 本項は homology を計算しない。K2090 の SNF とは独立な経路で、共有するのは
  facet と χ の値だけである。
