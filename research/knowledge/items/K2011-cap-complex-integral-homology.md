---
id: K2011
title: "キャップ複体 8 複体の整ホモロジー — 全 8 複体で β_Z が F_2 の Betti 数（K1900）と一致し、p=2,3,5,7,11 に torsion なし。RP² を正例の対照として同じ実装が Z/2 を検出することを確認。最小セル数下界 β_i の達成は doily のみ"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- integral homology of the cap complex
- the cap complex has no 2-torsion
- the Morse differential realises the Betti numbers in the only possible way
- minimal cell count of the cap complex
- キャップ複体の整ホモロジー
- 圧縮微分の階数は c と β から強制される
relations:
- type: depends_on
  target: K2010
  note: "圧縮した Morse 複体の上で階数を計算する。整 rank は有理数体上の消去で厳密に取り、mod p の階数と比較する"
- type: depends_on
  target: K1900
  note: "F_2 の Betti 数（4 盤・Δ/M・相対）を照合対象として使う。本項目はその整化であり、全 8 複体で一致した"
- type: extends
  target: K1900
  note: "F_2 の Betti 数から整ホモロジー・torsion・微分の階数へ強化する"
artifacts:
- path: research/experiments/cap-complex-morse-compression-20261210/output/morse-complex.json
  role: data
  note: "8 複体の f-vector・critical 数・d²・nnz・支持不変量・mod p 階数・整階数・Betti 数・torsion 階数・Euler 数。canonical JSON、sha256 d2dc4909fd45c93e83d8fd4183ba160629323c34ee704fcdb71cfadfa62058ac、2 回連続実行で byte 一致"
- path: research/experiments/cap-complex-morse-compression-20261210/run.py
  role: solver
  note: "全複体にゲートを課すドライバ（critical 数 = K1990、doily は pair 列も 1 対 1、d²=0、F_2 Betti = K1900、β(F_p)=β_Z、Euler 一致）"
- path: research/experiments/cap-complex-morse-compression-20261210/test_compression.py
  role: verifier
  note: "35 テスト。artifact の内部整合（β = 階数の交代和、Euler 一致、mod p と整の一致）を含む"
- path: research/experiments/cap-complex-morse-compression-20261210/README.md
  role: proof
  note: "整ホモロジーの論法（普遍係数）・結果表・限界"
---

## 計算

`K2010` の圧縮で得た Morse 複体の上で、整 rank（有理数体上の消去、厳密）と
mod `p` rank（`p = 2,3,5,7,11`、疎消去）を全次数で計算した。`c_i` は
critical 数、`r_i` は圧縮微分 `d_i` の整階数、`β` は整 Betti 数。

| 盤 | 複体 | 面数 | セル数 | `c` | `r` | `β_Z` |
|---|---|---|---|---|---|---|
| doily | `Δ` | 191 | 11 | (1,0,10,0,0) | (0,0,0,0,0) | (1,0,10,0,0) |
| doily | `M` | 171 | 11 | (1,10,0,0,0) | (0,0,0,0,0) | (1,10,0,0,0) |
| GQ(2,4) | `Δ` | 2,763 | 55 | (1,2,12,12,28,0) | (0,0,2,10,2,0) | (1,0,0,0,26,0) |
| GQ(2,4) | `M` | 2,547 | 205 | (1,1,7,196,0,0) | (0,0,1,6,0,0) | (1,0,0,190,0,0) |
| W(3,3) | `Δ` | 40,054 | 1,216 | (1,0,43,297,405,354,116) | (0,0,0,43,165,239,115) | (1,0,0,89,1,0,1) |
| W(3,3) | `M` | 39,964 | 1,132 | (1,0,48,205,396,359,123) | (0,0,0,47,158,237,122) | (1,0,1,0,1,0,1) |
| H(3,4) | `Δ` | 102,125 | 13,383 | (1,31,422,2334,5310,4144,1141,0,0) | (0,0,31,391,1943,2980,1140,0,0) | (1,0,0,0,387,24,1,0,0) |
| H(3,4) | `M` | 71,885 | 5,993 | (1,31,474,3281,1527,582,97,0,0) | (0,0,31,443,1042,485,97,0,0) | (1,0,0,1796,0,0,0,0,0) |

## 主張

1. **整 Betti 数は `F_2` の値と一致する。** 8 複体すべてで `β_Z` が `K1900` の
   `F_2` Betti 数と全次数で一致した。普遍係数定理より
   `β_i(F_p) = β_i(Z) + t_i(p) + t_{i-1}(p)`（`t_i(p)` は `H_i` の直和因子のうち
   位数が `p` で割れるものの個数）で、`β(F_2) = β_Z` は
   `t_i(2) + t_{i-1}(2) = 0`、すなわち **2-torsion が無い**ことを意味する。
   同じ等式を `p = 3,5,7,11` でも確認したので、これらの素数には torsion が無い。
   この等式は「torsion を検出できない実装」でも成立してしまうので、正例の
   対照を置いた：6 頂点の `RP²` 三角形分割に 14 対の acyclic matching があり、
   圧縮微分は `Z --0--> Z --2--> Z`。同じ実装が `β_Z = (1,0,0)`、
   `β(F_2) = (1,1,1)`、`t(2) = (0,1,0)` を返す（`test_compression.py` が固定）。
2. **整 rank は厳密に取った。** `β_Z` は mod `p` の外挿ではなく有理数体上の消去で
   求めた（最大ブロックは 5,310 × 2,334、46 秒）。従って上の表の `β_Z` と `r` は
   素数集合に依存しない。
3. **微分の階数は新しい情報ではない.** `β_i = c_i − r_i − r_{i+1}` と `r_0 = 0`
   から `r_{i+1} = c_i − β_i − r_i` が従い、`r` は `c` と `β` だけで決まる。
   表の `r` は「計算した微分が Betti 数を唯一の仕方で実現している」ことの
   整合性検査であって、独立な測定ではない。独立なのは非零成分の個数
   （artifact の `nnz`）で、これが 0 かどうかが微分の消滅を分ける。
4. **最小セル数下界.** `m_i` 個の `i`-セルを持つ任意の CW 複体で
   `β_i = rank H_i ≤ m_i`。よって `K` に homotopy 同値な CW 複体は各次数で
   少なくとも `β_i` セルを要する。Morse 模型は `c_i` セルを持つので、この下界を
   達成するのは `c_i = β_i` のときに限り、**doily の `Δ` と `M` が達成**、他の
   6 複体は `c_i − β_i > 0` で未達成である。下界が一般に達成可能かは本項目の
   範囲外（古典的な minimal CW 模型の問題）。

## 検証

- 全 8 複体で `d² = 0`、critical 数が `K1990` の記録と一致（doily は pair 列も
  1 対 1）、`F_2` Betti 数が `K1900` と一致、`β(F_p) = β_Z`、面の Euler 数と
  Betti 数の Euler 数が一致。run.py のゲートはすべて明示的に例外を投げる。
  圧縮微分が critical 面に収まることは漸化式の構成から自動なので、ゲートでは
  なく不変量として記録している（`K2010`）。
- `β = c − r − r_{shift}` を artifact から再計算して一致を確認（テスト）。
- artifact は canonical JSON で、再実行により byte 一致（sha256 は
  `README.md` に記録。artifact 自身はタイミングを持たないので
  2 回連続実行で同じ digest になる）。

## 限界

- 対象は 4 盤 8 複体のみ。`W(3,4)`（面数 249 万）と `H(3,9)` は予算外。
- torsion は `{2,3,5,7,11}` の外では排除していない。Euler 数は torsion を
  見ないので、この残りは計算で潰すしかない。
- 微分の階数は「この matching の」圧縮模型のもので、最適な matching の
  階数を主張しない。`c_i − β_i` は残った探索の大きさの指標である。
- wedge 型（`∨ S^d`）は本項目では結論しない。`K1990` の単一次数条件を満たす
  のは doily の 2 複体だけで、他は homotopy type 未定。
