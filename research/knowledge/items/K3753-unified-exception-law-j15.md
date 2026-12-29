---
id: K3753
title: K3749 統一例外族則の j=15 検証 (17パイル族): 例外表 95 点の正確再生成、STEP0 の復帰確認、NEG 境界検査 (benign 一致点ゼロ)、2j+3 帰属パリティ則の確定
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - seventeen-pile-family
  - unified-exception-family-law
  - line-family-reference-rows
aliases:
  - unified exception law j=15
  - K3749 law verification at j=15
relations:
  - type: extends
    target: K3751
  - type: extends
    target: K3749
  - type: extends
    target: K3750
  - type: related
    target: K3752
artifacts:
  - research/experiments/cm7-seventeenpile-0448z-20261229/verify_law15.py
  - research/experiments/cm7-seventeenpile-0448z-20261229/output/verify_law15.txt
experiment: research/experiments/cm7-seventeenpile-0448z-20261229/
---

# K3753: K3749 統一例外族則の j=15 検証

**スコープ**: pinned engine model 447f639d のセマンティクス内の有限族価値命題
(j=15・engine 直接検証)。j≥16 への拡張は予想 (未証明)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 主張

K3749 が j=1..13 で確立し K3751 が j=14 で検証した統一例外族則
(FAM/CROW/SATB/STEP0 の 4 条項 + generic 句) を j=15 (17パイル族 (n,1^16))
に適用したとき:

1. **例外表の正確再生成**: 則の領域計算は 68 FAM + 19 CROW + 4 SATB + 4 STEP0
   = **95 例外行** を予測し、engine の例外表 (n≤22, −4≤w≤70, y≤100・
   セルレベル比較) と正確一致 (K3752 の 95 点と同一・法則集合と発見集合の
   集合としても完全一致)。j≥4 で例外表が則から完全再現されるという
   K3749 の観察が 6 点連続 (j=10..15) で成立。
2. **FAM (j=15)**: w≡n+2(4) [j奇]・2n≤w≤2j+3=33・
   2k+w=2j+4+[n奇]−2[n≡0,3(4)] の Zeros(k,1) (n奇・n≡j(2)) /
   Ones(k,0) (n偶)。全 68 行 engine 直接検証 BAD=0。
3. **CROW (j=15)**: w≡n(4) [j奇]・w≥2n+1 の定数行 C([n奇])。
   w≤4j+8=68 の 279 行 engine 直接検証 BAD=0
   (例外表の 19 行は可視 SAT ランプ帯・非縮退特殊 w と重なる行のみ)。
4. **SATB (j=15)**: n≡3(4)・w=2n−1<B(n)=n+16+[n奇] の SAT(B(n)) 行。
   (3,5),(7,13),(11,21),(15,29) の 4 行 engine 直接検証 BAD=0
   (j=14 と同一の 4 行・n=19 以降は w=2n−1≥B(n) で消滅)。
5. **STEP0 の復帰 (j奇)**: n偶・n≡−j−1(4)=0(4)・n≤j+1=16・
   w=n+j+2=n+17 (特殊帯 k=0) → C(0)。
   (4,21),(8,25),(12,29),(16,33) の 4 行 engine 直接検証 BAD=0。
   各行で generic (B) 値 Ones(0,0)=2@y=0 が engine と**一致しないこと**
   (= (B) 条項の破れ・STEP0 行であること) も確認。
   j=14 (K3751) での不出現とあわせ、**STEP0 の出現は j パリティで完全制御**
   (j奇: 出現・j偶: FAM 吸収) が j=13,14,15 の 3 点で確定。
6. **NEG 境界検査**: FAM 領域外の同残差 139 候補行・CROW 下界未満の
   同残差 105 非定数行が族パターンに従わないことを確認 FAIL=0。
   **benign 一致点ゼロ** (j=14 にあった (B) 特殊値と族値の偶発一致は
   j=15 では発生しない: FAM 残差 n+2(4) と特殊残差 1(4) の一致は
   n≡3(4) のみで、そこは FAM 行自体が正しい)。
7. **2j+3 帰属パリティ則**: j偶 → 2j+3≡3(4) で SAT 帯入り
   (j=8:19・j=10:23・j=12:27・j=14:31・過去 map の帯定義で確認)、
   j奇 → ≡1(4) で特殊帯到達 (j=5:13・j=7:17・j=9:21・j=11:25・
   j=13:29・j=15:33)。**K3750 系4「2j+3=31 が j=14 で初めて SAT 帯に
   入る」は誤りだったことが判明し、本コミットで K3750 item を訂正**
   (マップ本体・証明・検証は無傷・誤りは解釈的な系の記述のみ)。

## 検証 (kit output/verify_law15.txt、全 BAD/FAIL=0)

| チェック | 窓 | 行数 |
|---|---|---|
| FAM 価値 | 全 FAM 行 (n≤31) | 68 |
| CROW 価値 | w≤68 | 279 |
| SATB 価値 | n≡3(4), w=2n−1 | 4 |
| STEP0 復帰 | n≡0(4), w=n+17 | 4 (C(0) + (B) 値との差異確認) |
| NEG-FAM | 領域外同残差 | 139 (FAIL=0・一致点ゼロ) |
| NEG-CROW | w<2n+1 同残差非定数 | 105 (FAIL=0) |
| 例外表再生成 | n≤22, −4≤w≤70, y≤100 | 95 = 68+19+4+4 正確 |

verify_law15.py は generic j=15 マップを inline し kit 自己完結
(find_wexc.py からの転写なし)。メモリ制約により engine 比較は
n ごとにキャッシュクリア (kit NOTES.md)。

## 意義

- K3749 則の j奇予想 (STEP0 復帰) が的中し、4 条項とも j=1..15 の
  全 15 点で engine 検証済みになった。
- 例外数列 3,6,13,10,16,23,26,32,41,52,55,66,76,93,95 の次点 (j=16) は
  則から機械予測可能 (次回候補: FAM は w≡n(4) [j偶]・2n+1≤w≤35・
  STEP0 は不出現予想)。
- 2j+3 帰属・STEP0 出現・階段型の向き (n≡j(2)→Zeros) の 3 つの
  j パリティ依存構造がすべて j=15 で再確認され、統一 generic 構造の
  定式化 (塔の統一完全マップ) に必要な要素が揃った。

## エピステミック定型

本項は pinned engine model 447f639d 内の有限族 (j=15) の価値命題・
engine 直接検証による証明である。j≥16 への拡張は予想 (未証明)。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
