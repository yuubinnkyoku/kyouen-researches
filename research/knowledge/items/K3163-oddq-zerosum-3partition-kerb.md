---
id: K3163
title: ker Bのサポートは零和3分割の2ブロック和 (q=11,17,41で確認、一意性はq=41で崩壊)
kind: proposition
status: computed
topics: oddq, cprime, shadow, kernel, zero-sum
aliases: [零和3分割対応, zerosum 3-partition kernel correspondence]
relations:
  - type: related
    target: K3138
    note: "Theorem SR: 影可解性 ⟺ 1_S ∈ ker2 B(E)。本項目は ker B のサポートの組合せ構造を特定"
  - type: related
    target: K3114
    note: "影例外のサポートが零和 3 分割の 2 ブロック和であることの特定 (q=41 は新しい例外素数)"
  - type: depends_on
    target: K3162
    note: "mod 4 行和判定は B の構成 (K3138) から従う初等補題。dim ker B = v2(det C) と整合"
  - type: related
    target: K3164
    note: "q=41 の全データ (det E, ker B, T) は K3164 のキット出力"
artifacts:
  - path: research/experiments/oddq-cprime-core-0400z-20261224/scripts/cprime_blocks.py
    role: verifier
    note: "A5 零和 3 分割全列挙 + ker B サポートとの照合 (0400z に型不一致バグを修正済み)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/blocks_all.json
    role: output
    note: "修正後の ker_from_3part (q=11,17 で True)、分割数、MC 基準線 (q<=37)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/ext_seq.json
    role: output
    note: "q=41 の ker サポート・T (3 分割構造の検証データ)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/notes/notes-0400z.md
    role: notes
date: 2026-12-24
---

# 零和 3 分割と ker B (有限計算、q ≤ 41)

## 補題 (proved、B の構成から直接)

v ∈ ker2 B(E) ⟺ |supp v| が偶数 かつ supp 上の E の全行和が
mod 4 で互いに合同。
(証明: B の行は全 1 行と (E[i][c]−E[0][c])/2 mod 2 の行。
Σv_c(E[i][c]−E[0][c]) = 2·Σ v_c ε_c [E[i][c]≠E[0][c]] の mod 4
での消滅は Σ v_c [≠] の偶奇と同値。∎)

## 観測 (computed、3 | h の q ≤ 41、すなわち q ≡ 5 mod 6)

dim ker2 B(E_q) = 2 となるのは q ∈ {11, 17, 41} (q=23,29 は 0)。
ker B ≠ 0 のとき、基底 2 ベクトルのサポートはいずれもサイズ 2h/3、
共通部分は h/3 で、T を 3 つの零和ブロック (和 ≡ 0 mod q、サイズ h/3)
に分割する:

- **q=11** (h=6): 一意分割 {1,10}, {3,8}, {2,9}。ker 基底は
  {1,3,8,10} と {2,3,8,9}。第 3 の非零ベクトルは {1,2,9,10}。
- **q=17** (h=9): 一意分割 {5,13,16}, {0,2,15}, {1,4,12}。ker 基底は
  {0,2,5,13,15,16} と {1,4,5,12,13,16}。
- **q=41** (h=21): 分割 A={3,4,18,20,22,25,31},
  B={0,5,14,15,26,27,36}, C={10,16,19,21,23,37,38} (t 値)。
  ker 基底は A∪B, A∪C (pair ラベル [0,1,2,5,6,7,8,11,12,26,29,30,31,32]
  と [0,1,3,4,6,7,9,10,12,27,28,30,31,33])。

いずれも第 3 の非零カーネルベクトルは残りの 2 ブロック和。

## 一意性の崩壊 (q=41、computed)

- q=11, 17: 零和 3 分割は一意。
- q=23: 7 個、q=29: 53 個 (いずれも ker B = 0)。
- **q=41: 零和 7-部分集合 2844 個、3 分割は 500 個以上 (cap 打ち切り)
  で一意ではないのに ker B = 2。**
→ q ≤ 37 で見えた「分割が一意 ⟺ ker B ≠ 0」は q=41 で反例。
正しい不変量は方向 (i): ker B ≠ 0 ⟹ カーネルは零和 3 分割の
2 ブロック和で張られる (3/3 で確認)。どの分割が lift するかは
mod 4 行和合同性が選ぶ (上の補題)。

## 補助データ (computed)

- 3|h (⟺ q ≡ 5 mod 6) は ker B ≠ 0 の必要条件 (q ≤ 41 の全データ
  で矛盾なし)。十分ではない (q=23,29)。
- q=47 (h=24), q=53 (h=27) が次の 3|h テスト (K3164)。

## 限界

- q ≤ 41 の有限計算。一般 q への外挿はしない。
- 方向 (i) (ker B ≠ 0 ⟹ 零和 3 分割構造) は 3 例のみ。証明課題:
  dim ker B = 2 のとき非零ベクトルのサポートが 2h/3 になる理由。
- 0400z 以前の blocks 出力の ker_from_3part=False は pair ラベルと
  t 値の型不一致バグによる誤り (修正済み、本項目が正しい)。
