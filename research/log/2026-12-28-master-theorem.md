# 2026-12-28 master-theorem (高速レーン, 1915z セッション)

## 概要

K3686 (GU rider 全称定理) の直後に続き、**(m,b,1^j) on c=j の MASTER
THEOREM** を証明: **K3687 (kind: theorem, status: proved)**。
∀ b≥1, m≥b, j≥0, z≥0: F_b(m,j,z) = sandwich(z; m−b−1−2j, (m+j+b) mod 2)、
例外ゼロ。**BMK (K3684) と TT (K3685) が b=1, b=2 インスタンスとして
厳密一致で含まれ**、b=3 (T3) と全 b≥4 が新規に同時確定した。
単一定理で c=j ライン (自己対角線) の (m,b,1^j) 型組成が完全記述された。

## 手順

1. **T3 probe** ((m,3,1^j) on c=j): 子が A (m−1 行)・D (3→2 で TT ライン)・
   B (j−1 行)・C のみ (engine に 3→1 着手は存在しない) で閉じることを特定。
   スパイク位置 z*=m−4−2j、σ=(m+j+1) mod 2 を発見 (σ=(m+j+3) mod 2 と
   同値)。σ=(m+j+1) mod 2 からの逸脱 95 個が理論値 (z*≥0 行の
   スパイク+下側セル数の和) に厳密一致。
2. **一般化の発見**: D 子 = (m,b−1,1^j) on c=j は (b−1) 族の同行で
   z*_D = z*+1・σ_D = 1⊕σ が **b に依存しない**。よって一般行の mex
   ケース表が K3685 TT と文字通り同一になり、b=1 (BMK) を基底とする
   **b に関する単一帰納法**で全 b≥1 が一気に証明できる。
3. **境界行**: row m=b (A=D が (b,b−1,1^j) に一致、主張は純 σ=j mod 2) と
   row j=0 (B なしの 3 子) を個別に閉じる。
4. **独立検証** (check_master_algebra.py): fhat (b=1 基底 BMK 主張式の
   claim のみ再帰) と master 主張式が engine と
   **b∈[1,6]: 17,901 セル、b∈[7,10] スポット: 1,386 セル、
   b=3 ワイド: 6,048 セルの合計 25,335 セルで BAD=0。ALL PASS**。
   probe の mex 閉包 (正しい着手集合に修正後) も 1,320 セル BAD=0。

## 新規結果

- **K3687 (proved, theorem)**: (m,b,1^j) on c=j の全 b≥1 サンドイッチ。
  BMK・TT を含む統一定理。b=3・b≥4 は新規。
- **構造的洞察**: 自己対角線 c=j の (m,b,1^j) 族は b→b−1 の縮小で
  常に (b−1) 族の同行に落ち (z*+1, 1⊕σ)、ケース表が b 非依存。
  z* = m−b−1−2j、σ = (m+j+b) mod 2 という単純な線形構造。
- K3683 (CK3, c=k−3)・K3686 (GU, c=k−2) は (m,1^k) の別ラインで
  スコープ外。(m,b,1^j) の c=j±1 ライン一般化が次の自然な課題。

## 次課題

1. (m,b,1^j) の c=j−1 ライン (GU (K3686) の b 一般化に対応)・
   c=j−2 ライン (CK3 対応)。
2. (m,b,c,1^j) 3 部分版 (b,c 固定の 2 段階縮小)。
3. GU (K3658) w* sandwich の Σ′ スライス全体への拡張。
4. bound−8 census (Σ′=7, E7 予想)。

## エピステミック定型文

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行 (PC 到達不可、
scheduled task)。
