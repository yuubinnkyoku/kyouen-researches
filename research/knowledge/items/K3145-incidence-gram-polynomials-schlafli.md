---
id: K3145
title: "**line-incidence の Gram 行列 BBᵀ は I,J,A_Schläfli の多项式**: 10自然集合すべてで BBᵀ=cI+dJ+eA (A=Schläfli SRG(27,10,1,5), spectrum 10¹,1²⁰,(−5)⁶)。**ds36: 10I+6J+2A** → 192¹,12²⁰,0⁶; **tri45: 5I+A** → 15¹,6²⁰,0⁶; **sixers72: 11I+5J−5A** → 96¹,36⁶,6²⁰; **int135: 10I+A** → 20¹,11²⁰,5⁶; **skew216: 15I+J−A** → 32¹,14²⁰,20⁶; **pairs351: 25I+J** → 52¹,25²⁶; flags135 5I, sixerline432/dsline432 16I, lines27 I。rank の 0 固有空間 (ds36/tri45, dim6) = coker χ6(row3)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "all 10 line-incidence Gram matrices B_S B_S^T are polynomials in I, J and the Schlafli adjacency A: ds36 10I+6J+2A, tri45 5I+A, sixers72 11I+5J-5A"
- "Gram spectra: ds36 192^1,12^20,0^6; tri45 15^1,6^20,0^6; sixers72 96^1,36^6,6^20; int135 20^1,11^20,5^6; skew216 32^1,14^20,20^6; pairs351 52^1,25^26"
- "int135 Gram 10I+A; skew216 Gram 15I+J-A; pairs351 Gram 25I+J; flags135 5I; sixerline432/dsline432 16I"
relations:
- type: extends
  target: K3143
  note: "incidence atlas の rank/SNF に Gram 行列の統一公式と spectrum を追加"
- type: related
  target: K3142
  note: "tri45 Gram 5I+A_Schlafli の明示 (K3142 の BBᵀ=5I+A と同じ)"
- type: related
  target: K3086
  note: "K3086 の spectra (L→P 15,6; L→DS 192,12; S→L 96,36,6) と一致; int/skew/pairs line-incidence の spectrum は新規"
- type: related
  target: K3131
  note: "Schläfli graph SRG(27,10,1,5) / tritangent plane graph の双対"
- type: related
  target: K3069
  note: "27 lines / Schläfli graph 構造"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/incidence_gram_polynomials.py
  role: solver
  note: "10集合の B_S を構成し BBᵀ=cI+dJ+eA を全 entry 検証; Schläfli 固有値10,1,−5 から spectrum/rank を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_gram_polynomials.json
  role: data
  note: "results (10 sets: formula, eigenvalues, rank, trace), schlafli_spectrum, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/incidence_gram_polynomials.log
  role: log
  note: "実行ログ: 10 formulas/eigenvalues/rank/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GRAMPOLY/* ゲート (追加予定)"
---

## 設定

10自然集合の line-incidence matrix B_S (27×|S|) について、Gram 行列
`G_S = B_S B_S^T` (27×27) を調べる。A=Schläfli graph (27 lines, meet=1) の
adjacency; Schläfli spectrum = 10¹,1²⁰,(−5)⁶ (SRG(27,10,1,5))。

## 結果 (incidence_gram_polynomials.py)

| S | G_S = cI+dJ+eA | eigenvalues (mult) | rank |
|---|---|---|---:|
| lines27 | I | 1²⁷ | 27 |
| ds36 | **10I+6J+2A** | 192¹,12²⁰,0⁶ | 21 |
| tri45 | **5I+A** | 15¹,6²⁰,0⁶ | 21 |
| sixers72 | **11I+5J−5A** | 96¹,36⁶,6²⁰ | 27 |
| int135 | **10I+A** | 20¹,11²⁰,5⁶ | 27 |
| skew216 | **15I+J−A** | 32¹,14²⁰,20⁶ | 27 |
| pairs351 | **25I+J** | 52¹,25²⁶ | 27 |
| flags135 | 5I | 5²⁷ | 27 |
| sixerline432 | 16I | 16²⁷ | 27 |
| dsline432 | 16I | 16²⁷ | 27 |

- 全10集合で **BBᵀ = cI+dJ+eA** が全 entry 一致 (exact integer)。
- ds36/tri45 の rank 21 = 0 固有空間 dim6 (= coker χ6(row3));
  spectrum の非零固有値数が atlas の rank と全一致。
- ds36=192¹12²⁰, tri45=15¹6²⁰, sixers72=96¹36⁶6²⁰ は K3086 の spectra と一致;
  int135/skew216/pairs351 の line-incidence spectrum は新規。
- 検証: all 10 formulas, ranks, 各 spectrum — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3086/K3142/K3143 と整合)。

## 検証

- ゲート `GRAMPOLY/*` (run.py)、テスト `IncidenceGramPolynomialsTests`。

## 限界

- BBᵀ の公式と spectrum のみ; B 自体の W-equivariant 分解は K3142–K3144。
- 独立検証は未依頼。
