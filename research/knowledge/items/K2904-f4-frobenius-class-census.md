---
id: K2904
title: "F_4 上の滑らかな三次曲面の Frobenius 類分布 — 600 標本で 406 滑らか、14/19 の (t_1,t_2) 接頭辞（20/25 類）を観測。TV 0.121・χ² 34.6 で q=3 から横ばい、t_2=7 の対合類は 0→1→3 と増える"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the Frobenius class distribution of smooth cubic surfaces over F_4
- the involution classes start to appear at q=4
- the class census is roughly flat between q=3 and q=4
relations:
- type: depends_on
  target: K2902
  note: "F_3 の census（N=674, TV 0.119, χ² 54.1）。同じ 19 接頭辞で比べる"
- type: depends_on
  target: K2900
  note: "F_2 の census（N=654, TV 0.144, χ² 73.5）"
- type: depends_on
  target: K2601
  note: "厳密な滑らかさ判定。F_4 では prime field 用の exact_smooth は使えないので GF(4) 版 gf4_smooth を書いた"
- type: related
  target: K2602
  note: "標数 3 の判定器の注意。GF(4) 版の実装では線形代数エンジンの切り詰めバグ (K2905) も見つかった"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gf4_smooth.py
  role: verifier
  note: "GF(4) 版の線形代数単位イデアル判定。F2 係数の 20 形式で F2 判定と 20/20 一致"
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_f4.py
  role: solver
  note: "600 標本。#X(F_4)=85 点と #X(F_16)=4369 点から (t_1,t_2) 接頭辞（19 通り）"
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_compare.py
  role: analysis
  note: "q=2,3,4 の 19 接頭辞の比較（TV・χ²・t_2=7 の小計）。output/census_compare.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/census_f4.json
  role: data
  note: "tried 600, smooth 406, unexpected 0, 14/19 接頭辞"
- path: research/experiments/w3q-sixer-stabilizer-20261218/gf4_certificate.py
  role: verifier
  note: "単位イデアルの証明書 1 = Σ c·(m·Q) を明示的に再構成して直接検証する"
- path: research/experiments/w3q-sixer-stabilizer-20261218/gf4_validation.py
  role: verifier
  note: "Fermat・F2 係数 20/20 一致・証明書の記録 (output/gf4_validation.json)"
---

## 方法

- `F_4` では `exact_smooth`（整数を mod p する prime field 用）は使えない。
  `F_4 = F_2[w]/(w^2+w+1)` の要素 `{0,1,w,w+1}` を 2-bit で表し、`0,1,2,3` のラベルで
  GF(4) の乗算表（`2·2=3, 2·3=1, 3·3=2`）を入れ、単位イデアル判定を線形代数で行う
  **`gf4_smooth.py`** を書いた。系は 4 本の部分多項式と曲面の式 `F`（標数 2 では Euler の関係
  `Σ x_i ∂_i F = F` で F は partial のイデアルに属するが、そのまま入れている）。
- 検証: Fermat は滑らか; **F_2 係数の 20 形式で F_2 判定（Buchberger）と 20/20 一致**;
  単位イデアルと言う判定については **証明書 `1 = Σ c·(m·Q)`** を再構成して直接多項式計算で
  確認した（`gf4_certificate.py`、4 チャートとも deg 4 で verified）。
- 点数: `#X(F_4)`（85 点）→ `t_1=(#X(F_4)−17)/4`、`#X(F_16)`（4369 点）→
  `t_2=(#X(F_16)−257)/16`。25 類の `(t_1,t_2)` 接頭辞は 19 通り（`K2902` と同じ分割）。

### 落とし穴（F_4 ⊂ F_16 の埋め込み）

`F_16` の `F_4` 部分体は整数 `{0,1,2,3}` ではなく **`{0,1,6,7}`**（`w = 7`）。
最初 `F.mul(F.one, c)` で `F_4` の係数をそのまま `F_16` の要素にしたところ、点数は
`257` になり（正しくは `289`）、`(t_1,t_2)=(0,0)` という 25 類に存在しない接頭辞が出た。
部分体の `w` を探して埋め込み `0→0, 1→1, 2→7, 3→6` に直したら `289`、`t_2=2` で
`(0,2)`（既知の接頭辞）に一致した。

## 結果

600 標本 → **406 が滑らか**（67.7%）; 接頭辞の不一致 0。**14/19 接頭辞**、**20/25 類**。

| q | 標本 N | TV 距離 | χ² (df 18) | 接頭辞 | `t_2=7` 観測 / 期待 |
|---|---|---|---|---|---|
| 2 | 654 | 0.144 | 73.5 | 13/19 | 0 / 11.3 |
| 3 | 674 | 0.119 | 54.1 | 15/19 | 1 / 11.6 |
| **4** | **406** | **0.121** | **34.6** | **14/19** | **3 / 7.0** |

- χ²/N は 0.112 → 0.080 → **0.085**。**q=3 から q=4 で一様への近づきは横ばい**（TV は 0.119 と
  0.121）。q=2→3 でははっきり近づいたが、それ以降は N の差もあり「わずかに近い」以上は
  言えない。
- **`t_2=7`（`U²=1`、対合類）は 0 → 1 → 3 と増え、期待に近づいていく**。
  `F_4` では内訳は `(1,7)` が 3（期待 4.2）＝ サイズ 540 の対合類 `(2, t_1=1)` が初めて
  明瞭に出た。残り 3 つの対合（サイズ 36, 270, 45）と恒等類はまだ 0。
- 欠けた 5 接頭辞: `(7,7),(5,7),(3,7),(-1,7)`（すべて `t_2=7`）と `(-1,3)`（期待 4.2、偶然のゼロ）。
- 過剰・不足（q=4）: `(1,3)` 98 対 76.1（1.29）、`(0,2)` 90 対 74.4（1.21）、
  `(3,3)` 17 対 12.7（1.34）。不足: `(1,1)` 53 対 82.7（**0.64**）。
  **`(1,1)` の不足（F_2 0.75, F_3 0.68）と `(1,3)` の過剰（1.21 → 1.06 → 1.29）は 3 つの体で
  一貫**しており、標本誤差だけではなさそうに見える。
- `F_4` の `(3,3)` は 17/12.7 = 1.34（F_2 1.32, F_3 1.61）: この接頭辞はサイズ 540 の
  `(4, 4^6 1^3) t=3` で、`F_3` で見つけた witness の類（`K2594`）と整合。

## 検証

- `gf4_validation.py` → `output/gf4_validation.json`: Fermat smooth, F2 係数 20/20 一致,
  論争になった形式の証明書 4/4 verified。
- ゲート `CENSUS4/*`（`run.py`）: 406/600・14/19 接頭辞・20/25 類・TV と χ² の表・
  `t_2=7` の 0→1→3・欠けた 4 接頭辞が `t_2=7`。

## 限界

- 標本（600、滑らか 406）であって全数ではない。`F_4` の三次形式は 4^20 個。
- `(t_1,t_2)` 接頭辞までしか使っていない（19 バケット）。`t_3` は `F_64` の 266,305 点が
  必要で、今の環境では 1 形式あたり数分かかるので使っていない。
- χ² は 18 自由度で 34.6（p ~ 0.01）。N が小さいので TV の差は有意とは言えない。
- 「q=4 で横ばい」「対合類が増える」は観測であって定理ではない。
