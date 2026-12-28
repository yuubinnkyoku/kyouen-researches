# 2026-12-28 cm7 slicesgeneral master theorem (高速レーン 2230z セッション続き)

## やったこと

K3715 出版 (S9/A10 全称定理) の直後、その証明中の観察
(closure 方程式の値は行型・z 地域・パリティのみで決まり、c の
大きさに非依存 — 分岐点は echo 頭 {c−1,c} と FIT 頭 {m−1,m} のみ)
を一般化し、**単トークンスライス族 S_c 全体 (c≥0) のマスター定理を
c について一様に全称証明した**。

1. probe_slices_general.py: 一般形を c=0..15 で事前確認
   (112,690 セル engine 直接照合 BAD=0)。c=0..3 は新領域。
2. prove_slices_general.py: 記号パリティ case 列挙 42 恒等式
   (行型 B0/B1/B2/B3/T1/T2/D1/D1'/D2 × 地域 × パリティ) が
   全 c を同時検証。代表点機械検証 40 個が手導出スリップ 2 件を
   捕捉 (B3c opts 誤り、T2d 地域分割漏れ — いずれも claim は
   正しく、証明記述のみ修正)。closure 3,375,336 セル +
   engine 961,760 セル + far spots 1,326、すべて BAD=0。
3. **境界交互法則 (alive ⟺ s 偶) が全 s≥−1 の定理に昇格**。
   S4..S9 の個別証明を包含し S10/S11/… を一挙に証明。
   スライス系列 S 側は完全閉包。

## 成果

- マスター定理: H(m+z−c, (m,), z) の閉形式 (全 c≥0, m≥1, z≥0)。
- 今後任意のラインの死条件分類器に単トークン境界 oracle が常備。

## 出版

- research/experiments/cm7-slicesgeneral-2230z-20261228/
  (NOTES, probe, prove, outputs, engine pin 447f639d, MANIFEST)
- research/knowledge/items/K3716-sc-slices-master-theorem.md
- 本 log

## 次タスク

- A 側 (全 1 族) の一般形: 非交互・閾値不規則 (k≥7/8/5/10)、
  alive は A7 (半直線型) と A10 k=9 (単独行型)。A11 (c=k−11)
  の probe から。A 側も c 一様 case 列挙でいけるかは未定
  (階段 w(k) の c 依存性が鍵)。
- c=j−8 死条件分類器 (K3713 の cm7 版)。
- c=j−7 master theorem の本丸 (fast 移行 j_f、F/E 交互、
  child model 帰納)。

## エピステミック定型

11×11 空盤 UNKNOWN 不変。verdicts 不消費。全行 adoption-pending
scratch。WIN/LOSS 判定は chain-owner 専権。check.py / build.py
未実行 (PC 到達不可、scheduled task)。
