---
id: K3028
title: "**既知 W(E6) クラス関数の内積表 (9×9)**: 1, t, χ₆, π, χ₂₀, f(sixers_fixed), χ₂, χ₃, χ₄ の Gram 行列は全整数・対称: 行 χ₂₀ = [0,0,0,1,1,1,1,1,1], 行 f = [1,2,1,3,1,5,2,2,3], 行 χ₄ = [1,2,1,3,1,3,2,0,8]。含意: ⟨χ₂₀,χ_k⟩=1 (k=2,3,4), ⟨χ₂₀,f⟩=1, ⟨χ₂₀,π⟩=1; ⟨f,χ₂⟩=⟨f,χ₃⟩=2, ⟨f,χ₄⟩=3。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "9x9 Gram matrix of known W(E6) class functions {1,t,chi6,pi,chi20,f,chi2,chi3,chi4}"
- "chi20 row [0,0,0,1,1,1,1,1,1]; f row [1,2,1,3,1,5,2,2,3]"
relations:
- type: extends
  target: K3026
  note: "sixers_fixed f と他の既知クラス関数 (1,t,χ₆,π,χ₂₀,χ_k) の全内積"
- type: extends
  target: K3024
  note: "χ_k の Gram 部分行列 (k=1..4) を 9 関数に拡張"
- type: related
  target: K3025
  note: "π, χ₂₀ の行・列を含む"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_function_inner_product_table.py
  role: solver
  note: "9 クラス関数の 9×9 Gram 行列 (1/|W|)Σ|C|g h を計算; 対称性・整数性・スポット値のチェック"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_function_inner_product_table.json
  role: data
  note: "names 9, gram 9×9 (整数), checks 3 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_function_inner_product_table.log
  role: log
  note: "実行ログ: 9×9 表と checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CFTABLE/* 1 ゲート"
---

## 結果 (class_function_inner_product_table.py)

関数: 1, t, χ₆ (=t−1), π (固定直線数), χ₂₀ (=π−t), f (sixers_fixed),
χ₂, χ₃, χ₄ (=χ₆(g^k), k=2,3,4)。

Gram 行列 ⟨g,h⟩ = (1/|W|)Σ|C|g(C)h(C) (全整数・対称):

```
          1   t  χ6  π χ20   f  χ2 χ3 χ4
1        [1,  1,  0, 1,  0,  1,  1, 0, 1]
t        [1,  2,  1, 2,  0,  2,  1, 0, 2]
chi6     [0,  1,  1, 1,  0,  1,  0, 0, 1]
pi       [1,  2,  1, 3,  1,  3,  2, 1, 3]
chi20    [0,  0,  0, 1,  1,  1,  1, 1, 1]
f        [1,  2,  1, 3,  1,  5,  2, 2, 3]
chi2     [1,  1,  0, 2,  1,  2,  3, 1, 2]
chi3     [0,  0,  0, 1,  1,  2,  1, 4, 0]
chi4     [1,  2,  1, 3,  1,  3,  2, 0, 8]
```

- ⟨χ₂₀, χ_k⟩ = 1 (k=2,3,4); ⟨χ₂₀, f⟩ = 1; ⟨χ₂₀, π⟩ = 1; ⟨χ₂₀, 1⟩ = 0。
- ⟨f,χ₂⟩=⟨f,χ₃⟩=2, ⟨f,χ₄⟩=3; ⟨f,π⟩=3; ⟨f,t⟩=2。
- すべて整数 (checks all True)。既知の全内積 (K3022–K3026) と整合。

## 検証

- ゲート `CFTABLE/*` 1 個、テスト ClassFunctionInnerProductTableTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 既知の 9 関数のみ。W(E6) の 25 既約全部の表ではない。


## 訂正 (round 83, K3029): χ_k の行は virtual 関数

- χ₂,χ₃,χ₄ は virtual クラス関数 (Adams) であり実キャラクタではない。
  この表の内積はクラス関数の内積 (非負重複度の分解ではない)。


## 追記 (round 84, K3030): ψ₁₅ の発見

- ψ₁₅ = 1+χ₂₀−χ₂ は degree 15 の既約キャラクタ; χ₂ = 1+χ₂₀−ψ₁₅。
- 9 関数の span の norm-1 整数結合は 1, χ₆, χ₂₀, ψ₁₅ の 4 種のみ。


## 追記 (round 85, K3031): abcd 係数を加えた 13 関数 span

- a,b は norm 1 の既約 (χ₁₅'=−a, χ₈₁=b); χ₃₀=f−π+a も既約; 既約 7 個 (degrees 1,6,15,15,20,30,81)。
