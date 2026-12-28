---
id: K3687
title: "MASTER THEOREM — (m,b,1^j) on c=j の全 b≥1 サンドイッチ z*=m−b−1−2j の証明 (BMK と TT を b=1,2 インスタンスとして含む)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [master theorem, (m,b,1^j) family, self-diagonal c=j universal, T3 theorem, b-general sandwich]
relations:
- type: extends
  target: K3684
  note: "**b=1 インスタンスが BMK 全称定理と厳密一致**: (m,1^{j+1}) on c=j は k=j+1 の BMK (z*=m−2k=m−2j−2, σ=(m+k) mod 2)。本定理の帰納法の基底でもある"
- type: extends
  target: K3685
  note: "**b=2 インスタンスが TT 全称定理と厳密一致** (z*=m−3−2j, σ=(m+j+2) mod 2)。TT のケース表が b 非依存であることが本定理の帰帰納法の核"
- type: related
  target: K3686
  note: "GU (c=k−2) と CK3 (K3683, c=k−3) は (m,1^k) の別ラインで本定理のスコープ外。c=j ラインから 1〜2 下のラインに相当する (m,b,1^j) 一般化は次課題"
- type: extends
  target: K3679
  note: "rider パターン (GU/BMK/TT) のうち BMK・TT を含む単一の b 一般定理。c=j ラインの (m,b,1^j) 型組成が b に依らず単一法則で完全記述された"
artifacts:
- path: research/experiments/master-theorem-1915z-20261228/NOTES-masterthm.md
  role: proof
  note: b に関する単一帰納法 (b=1 基底 = BMK) + b 非依存ケース表 + 境界行 (m=b, j=0) の補題体系和証明
- path: research/experiments/master-theorem-1915z-20261228/check_master_algebra.py
  role: verifier
  note: fhat (b=1 基底 BMK 主張式の claim のみ再帰) と master 主張式が engine と b∈[1,6]×m∈[b,16]×j∈[0,12]×z∈[0,16] の 17,901 セル、b∈[7,10] スポット 1,386 セル、b=3 ワイド 6,048 セルで完全一致 (合計 25,335 セル BAD=0)
- path: research/experiments/master-theorem-1915z-20261228/probe_t3.py
  role: probe
  note: T3 (b=3) の構造 probe: スパイク位置 z*=m−4−2j、σ=(m+j+1) mod 2 からの逸脱 95 個が理論値に厳密一致、mex 閉包 (正しい着手集合) 1,320 セル BAD=0
- path: research/experiments/master-theorem-1915z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/master-theorem-1915z-20261228/output/check_master_algebra.txt
  role: output
  note: master check 全結果 (ALL PASS)
- path: research/experiments/master-theorem-1915z-20261228/output/probe_t3.txt
  role: output
  note: T3 probe 全結果 (表・スパイク・mex 閉包 BAD=0)
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,b,1^j) on c=j の全 b≥1, m≥b (m=b は double-b), j≥0, z≥0 (d=j+z, R=m+b+2j+z)"
evidence: "閉包: 着手は A (m−1 行)・D ((b−1) 族の同行、z*+1)・B (j−1 行、z*+2)・C のみ (engine に b→1 着手は存在しない)。b=1 基底 = BMK 定理 (K3684)。一般行のケース表は b 非依存 (K3685 TT と同一)、境界行 m=b (A=D が F_{b−1}(b,j,z) に一致、純 σ=j mod 2) と j=0 を個別に閉じる。数値検証 25,335 セル ALL PASS"
---

# MASTER THEOREM: (m,b,1^j) on c=j

## 主定理

∀ b≥1, m≥b, j≥0, z≥0:

F_b(m,j,z) := H(m+b+2j+z, (m,b,1^j), z)  (対角線 c=d−z=j、m=b は (b,b,1^j))

**F_b(m,j,z) = sandwich(z; m−b−1−2j, (m+j+b) mod 2)**  — 例外ゼロ。

- sandwich(z; z*, σ) := 2 (z=z*)、1⊕σ (z<z*)、σ (z>z*)。
- z* = m−b−1−2j: m に +1 → z* +1、b に +1 → z* −1、j に +1 → z* −2。
- σ = (m+j+b) mod 2 (全パラメータの和の parity)。

## インスタンス

| b | 組成 | z* | σ | 既知定理 |
|---|---|---|---|---|
| 1 | (m,1^{j+1}) on c=j | m−2j−2 | (m+j+1) mod 2 | **BMK (K3684)** 厳密一致 |
| 2 | (m,2,1^j) on c=j | m−3−2j | (m+j+2) mod 2 | **TT (K3685)** 厳密一致 |
| 3 | (m,3,1^j) on c=j | m−4−2j | (m+j+1) mod 2 | 新規 (T3) |
| ≥4 | (m,b,1^j) on c=j | m−b−1−2j | (m+j+b) mod 2 | 新規 |

## 証明の骨子 (b に関する単一帰納法)

1. **閉包**: 着手は A (m−1 行、z*−1 スパイク)・D (b→b−1 で (b−1) 族の
   同行、z*+1 スパイク)・B (j−1 行、z*+2 スパイク)・C (同行)。engine の
   着手は x→x−1 のみで b→1 は存在しない。
2. **基底 b=1**: BMK 全称定理 (K3684)。
3. **一般行 (m≥b+1, j≥1)**: 4 子のケース表は K3685 TT と**文字通り同一**
   (b 非依存)。
4. **境界行 m=b**: A と D が同一子 (b,b−1,1^j) = F_{b−1}(b,j,z) になり、
   主張は z*=−1−2j<0 の純 σ=j mod 2。j≥1 は全子 1⊕σ、j=0 は明示計算。
5. **境界行 j=0**: B がなくなり 3 子で閉じる (エッジ z=0 含め全ケース)。

## 数値検証

- fhat (claim のみ再帰、b=1 基底 BMK 式) vs engine: 17,901 + 1,386 セル BAD=0。
- master 主張式 vs engine: 同範囲 + b=3 ワイド 6,048 セル BAD=0。
- **合計 25,335 セル ALL PASS**。

## エピステミック定型文

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行 (PC 到達不可、
scheduled task)。本定理の検証は engine 再帰 H (pin 447f639d) の数値照合と
補題体系和証明のみ。
