---
id: K3751
title: K3749 統一例外族則の j=14 検証 (16パイル族): 例外表 93 点の正確再生成、STEP0 の FAM 吸収確認、NEG 境界検査、3 つの benign 一致点の開示
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - sixteen-pile-family
  - unified-exception-family-law
  - line-family-reference-rows
aliases:
  - unified exception law j=14
  - K3749 law verification at j=14
relations:
  - type: extends
    target: K3749
  - type: extends
    target: K3748
  - type: related
    target: K3750
artifacts:
  - research/experiments/cm7-sixteenpile-0424z-20261229/verify_law14.py
  - research/experiments/cm7-sixteenpile-0424z-20261229/output/verify_law14.txt
experiment: research/experiments/cm7-sixteenpile-0424z-20261229/
---

# K3751: K3749 統一例外族則の j=14 検証

**スコープ**: pinned engine model 447f639d のセマンティクス内の有限族価値命題
(j=14・engine 直接検証)。j≥15 への拡張は予想 (未証明)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 主張

K3749 が j=1..13 で確立した統一例外族則 (FAM/CROW/SATB/STEP0 の 4 条項 +
generic 句) を j=14 (16パイル族 (n,1^15)) に適用したとき:

1. **例外表の正確再生成**: 則の領域計算は 57 FAM + 32 CROW + 4 SATB + 0 STEP0
   = **93 例外行** を予測し、engine の例外表 (n≤22, −4≤w≤70, y≤150・
   セルレベル比較) と正確一致 (K3750 の 93 点と同一)。
   j≥4 で例外表が則から完全再現されるという K3749 の観察が j=14 でも成立
   (5 点連続: j=10..14)。
2. **FAM (j=14)**: w≡n(4) [j偶]・2n+1≤w≤2j+3=31・
   2k+w=2j+4+[n奇]−2[n≡0,3(4)] の Zeros(k,1) (n偶) / Ones(k,0) (n奇)。
   全 57 行 engine 直接検証 BAD=0。
3. **CROW (j=14)**: w≡n+2(4) [j偶]・w≥2n+[j奇]=2n の定数行 C([n even])。
   w≤4j+8=64 の 254 行 engine 直接検証 BAD=0
   (例外表の 32 行は可視 SAT ランプ帯・非縮退特殊 w と重なる行のみ)。
4. **SATB (j=14)**: n≡3(4)・w=2n−1<B(n)=n+15+[n even] の SAT(B(n)) 行。
   (3,5),(7,13),(11,21),(15,29) の 4 行 engine 直接検証 BAD=0
   ((15,29) は SAT(30)≡O(0) と価値一致)。
5. **STEP0 の不出現 (j偶)**: k=0 特殊行 (n≡1(4), w=n+16) は
   FAM 残差に吸収され STEP0 行として現れない。
   (1,17),(5,21),(9,25),(13,29) は FAM 値 O(8)/O(6)/O(4)/O(2) で
   engine と一致 (BAD=0)。(17,33) は 2j+3=31 を超え特殊帯外で非該当
   (generic (E) 句の管轄)。K3749 の「j偶なら STEP0 ゼロ」予想どおり。
6. **NEG 境界検査**: FAM 領域外の同残差 122 候補行・CROW 下界未満の
   同残差 124 非定数行が族パターンに従わないことを確認 FAIL=0
   (族パターンが領域外に「漏れ出ていない」ことの検証)。
7. **2j+3 の SAT 帯入り**: j=14 は 2j+3=31≡3(4) で、j≤13 では 1 mod 4 の
   特殊帯側にあった 2j+3 が初めて generic (A) の SAT 帯に入る
   (K3750 系 4 の価値検証)。

## benign 一致点の開示

NEG-FAM 検査で (5,9),(9,17),(13,25) の 3 行が族パターンと一致したが、
これは n=1+2i, w=4i+1 (i=2,4,6) で generic (B) 特殊値 Ones(n+15−4i) が
族値 Ones(k) と同じ値を与える一致点 (k=n+15−4i) であり、
generic (B) が正しい値 (engine 一致)・族の領域外であることに変わりない。
則の失敗ではなく、境界直下の価値の偶発一致として開示する。

## 検証 (kit output/verify_law14.txt、全 BAD/FAIL=0)

| チェック | 窓 | 行数 |
|---|---|---|
| FAM 価値 | 全 FAM 行 (n≤29) | 57 |
| CROW 価値 | w≤64 | 254 |
| SATB 価値 | n≡3(4), w=2n−1 | 4 |
| STEP0 吸収 | n≡1(4), k=0 特殊行 | BAD=0 |
| NEG-FAM | 領域外同残差 | 122 (FAIL=0・3 一致点は開示済み) |
| NEG-CROW | w<2n 同残差非定数 | 124 (FAIL=0) |
| 例外表再生成 | n≤22, −4≤w≤70, y≤150 | 93 = 57+32+4 正確 |

verify_law14.py は generic j=14 マップを inline し kit 自己完結
(find_vexc.py からの転写なし・出力は従来出力と byte 同一)。

## 意義

- K3749 則の j≥14 予想の最初の検証で、3 つの構造予測
  (STEP0 ゼロ・2j+3 の帯入り・例外数 93) がすべて正確に的中。
- 例外数列 3,6,13,10,16,23,26,32,41,52,55,66,76,93 の次点 (j=15) は
  則から機械予測可能 (次回候補)。
- generic 句の j=14 パラメタ (B(n)=n+15+[n even]・SAT 帯 {2,3,4,6..31}\\{1 mod 4}・
  特殊 w {1,5,9,13,17,21,25,29}・(E)/(F) プラトー Z/O(n−16)・階段 7 段・
  安定化 w≥n+30→[n even]) は K3750 定理 V として全称証明済み。

## エピステミック定型

本項は pinned engine model 447f639d 内の有限族 (j=14) の価値命題・
engine 直接検証による証明である。j≥15 への拡張は予想 (未証明)。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
