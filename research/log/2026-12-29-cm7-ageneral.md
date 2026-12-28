# 2026-12-29 cm7 ageneral master theorem (高速レーン 2230z セッション続き)

## やったこと

K3716 (S 側マスター定理) 出版の直後、A 側 (全 1 族スライス A_t)
全体のマスター定理を t について一様に全称証明した。

1. probe_a_series.py: 行分類 probe (t=0..14)。階段幅・FIT 頭・
   alive 行の系列構造から一般形を発見。
2. probe_a_general.py: 一般形を t=0..20 で engine 直接照合
   (44,395 セル BAD=0)。
3. prove_a_general.py: 記号 case 列挙 99 恒等式 (A0..A11 ×
   z 地域 × パリティ、R=0 基底値チェック含む) + 代表点機械検証 62
   (手導出スリップ 0 件 — A8 w' 偶数・A10 head 偶数の z=0 境界を
   事前処理) + closure 28,508 セル + engine 28,908 セル (空族 400
   含む) + far spots 2,023 (z≤300)、ALL PASS。

## 成果

- **A 側マスター定理**: H(2k+z−t, (1^k), z) の閉形式 (全 t≥0)。
  t 偶数: 階段 + k=t−1 FIT@1 + k≥t 純パリティ。t≡1(4): 階段 +
  k≥(t+1)/2 純パリティ。t≡3(4): 階段 + k≥(t+1)/2 の
  **FIT@(t+1)/2 alive 半直線**。
- alive の完全記述: t≡3 の半直線 + 普遍の k=1 FIT 行 + t 偶数の
  k=t−1 FIT@1 単独行。死の閾値: t 偶数 k≥t、t≡1 k≥(t+1)/2、
  t≡3 は死なない。
- **corrigendum**: 旧記録 (K3712 NOTES) の「A6 は k≥7 で純パリティ」
  は不正確、正しくは k≥6 (t=6, k=6 全 0 を engine 直接確認)。
- S 側 (K3716) と合わせスライス系列は両側完全閉包。任意のライン
  (c=j−8, −9, …) の死条件分類器に両境界 oracle が常備された。

## 出版

- research/experiments/cm7-ageneral-2230z-20261228/
  (NOTES, probe_a_series, probe_a_general, prove_a_general,
  outputs 3, engine pin 447f639d, MANIFEST)
- research/knowledge/items/K3717-at-slices-master-theorem.md
- 本 log

## 次タスク

- c=j−8 死条件分類器 (K3713 の cm7 版、oracle A10/S9 が
  K3716/K3717 で常備された)。
- c=j−7 master theorem の本丸 (fast 移行 j_f、F/E 交互、
  child model 帰納 — K3713 §5)。
- 両境界 oracle を使った c=j−8 ラインの構造 probe。

## エピステミック定型

11×11 空盤 UNKNOWN 不変。verdicts 不消費。全行 adoption-pending
scratch。WIN/LOSS 判定は chain-owner 専権。check.py / build.py
未実行 (PC 到達不可、scheduled task)。
