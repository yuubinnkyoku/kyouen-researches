# 2026-12-28 gu-theorem (高速レーン, 1854z セッション)

## 概要

K3685 (TT 全称定理) の直後に続き、**GU rider の全称化** を完了:
**K3686 (kind: proposition, status: proved)**。
K3679 GU7 の GU rider 観察 ((B,1^k) on bound−B の w*=3−m サンドイッチ) を
**m≥2・k≥1・z≥0 全域・例外ゼロ**で全称定理化した。
z*=3−m は GU (K3658) の w* sandwich の (m,1^k) 族インスタンスそのもので、
**K3658 の rider 部分が全称証明された**。これで **K3679 rider パターン
(GU/BMK/TT) の 3 rider がすべて全称定理化完了**。

## 手順

1. **閉包の特定**: (m,1^k) on c=k−2 の着手は A (m−1 行、m=2 は all-ones
   c=n−3)・B (k−1 行 = **自己閉包**、c=k−3=(k−1)−2。CK3 ライン k−4 でも
   BMK ライン k−1 でもない)・C (同行) の 3 種。外部定理への依存なし。
2. **境界族の決定** (probe): singles c=−2 は m≥3 で m mod 2 (m=1,2 は
   明示行)、all-ones c=n−3 は **全 n≥2 で sandwich(z; 2, n mod 2)**
   (スパイク z*=2 が一様)。
3. **probe の発見**: 純 σ からの逸脱は m=2 (z0=1⊕σ, z1=2) と m=3 (z0=2)
   のみ → **sandwich z*=3−m** (m のみ依存、=w*)。m∈[2,14]×k∈[1,14]×z∈[0,15]
   で完全成立、mex 閉包 2,688 セル BAD=0。
4. **補題体系和証明**: S2・A3 境界補題 (帰納法)、row m=2 (z*=1、A3 の
   スパイクが A 子に入る個別ケース)、row k=1・一般行 (m≥3, k≥2) は
   B 子が常に z+1>z* で 1⊕σ になるため K3684/K3685 と同一ケース表。
5. **独立検証** (check_gu_algebra.py): claim のみの再帰 Ghat が engine と
   **11,780 セル (m∈[2,20]×k∈[1,20]×z∈[0,30]) で完全一致 (BAD=0)**、
   GU 主張式・境界補題も BAD=0。**ALL PASS**。

## 新規結果

- **K3686 (proved)**: G(m,k,z) = sandwich(z; 3−m, (m+k) mod 2)、例外ゼロ。
  z*=w* で GU (K3658) rider 部分の全称証明。GU7 は m=7 インスタンス。
- **rider パターン全完了**: GU (K3686) / BMK (K3684) / TT (K3685) の
  3 rider がすべて例外ゼロの全称定理に。GU が唯一の k 非依存 z*。
- **4 定理構造表** (NOTES §5): singles 境界族は c が下がるほど乱れる
  (c=−1 全 m 綺麗 → c=−2 m≤2 乱れ → c=−3 m≤3 乱れ)、all-ones は
  c=n−2 (自明) → c=n−3 (sandwich z*=2 一様) → c=n−4 (n≤3 乱れ)。

## 次課題

1. GU (K3658) w* sandwich の Σ′ スライス全体への拡張 ((m,1^k) 以外の
   組成。族が閉じないため難しい)。
2. (m,3,1^j) 系・(m,2,1^j) の他ラインへの拡張。
3. bound−8 census (Σ′=7, E7 予想)。
4. CK3 k≥2 の +2 オフセット (z*=m+2−2k) の構造的説明 (4 定理が揃った)。

## エピステミック定型文

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行 (PC 到達不可、
scheduled task)。
