---
id: K3756
title: K3749 統一例外族則の j=16 検証 (18パイル族): 例外表 112 点の正確再生成、count(16)=112 の K3754 準多項式予測の成立、STEP0 不出現の確認、NEG 境界検査 (benign 一致 7 = (B)型 4 + (A) SAT-ramp型 3)
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - eighteen-pile-family
  - unified-exception-family-law
  - line-family-reference-rows
aliases:
  - unified exception law j=16
  - K3749 law verification at j=16
relations:
  - type: extends
    target: K3753
  - type: extends
    target: K3749
  - type: extends
    target: K3754
  - type: related
    target: K3755
artifacts:
  - research/experiments/cm7-eighteenpile-0525z-20261229/verify_law16.py
  - research/experiments/cm7-eighteenpile-0525z-20261229/gen_xmap.py
  - research/experiments/cm7-eighteenpile-0525z-20261229/find_xexc.py
  - research/experiments/cm7-eighteenpile-0525z-20261229/output/verify_law16.txt
  - research/experiments/cm7-eighteenpile-0525z-20261229/output/gen_xmap.txt
  - research/experiments/cm7-eighteenpile-0525z-20261229/output/find_xexc.txt
experiment: research/experiments/cm7-eighteenpile-0525z-20261229/
---

# K3756: K3749 統一例外族則の j=16 検証

**スコープ**: pinned engine model 447f639d のセマンティクス内の有限族価値命題
(j=16・engine 直接検証)。j≥17 への拡張は予想 (未証明)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 主張

K3749 が j=1..13 で確立し K3751/K3753 が j=14/15 で検証した統一例外族則
(FAM/CROW/SATB/STEP0 の 4 条項 + generic 句) を j=16 (18パイル族 (n,1^17))
に適用したとき:

1. **例外表の正確再生成**: 則の領域計算は 72 FAM + 36 CROW + 4 SATB +
   0 STEP0 = **112 例外行** を予測し、engine の例外表 (n≤23, −4≤w≤72,
   y≤100・セルレベル比較) と正確一致 (法則集合と発見集合の集合としても
   完全一致・全 112 行の価値 engine-assert BAD=0)。
   j≥10 で 7 点連続 (j=10..16) で例外表が則から完全再現。
2. **count(16)=112 (K3754 予測の成立)**: 112 = 16(3·16+8)/8 は
   K3754 準多項式 (j≡0(4) 句) の最初の未検証点での正確値。
   条項別予測 FAM(16)=72・CROWvis(16)=36・SATB(16)=4・STEP0(16)=0 も
   すべて正確一致。K3754 の照合は 13 点正確一致 (j∈{2,4..16}) に更新。
3. **FAM (j=16)**: w≡n(4) [j偶]・2n+1≤w≤2j+3=35・
   2k+w=36+[n奇]−2[n≡0,3(4)] の Zeros(k,1) (n偶・n≡j(2)) /
   Ones(k,0) (n奇)。全 72 行 engine 直接検証 BAD=0。
4. **CROW (j=16)**: w≡n+2(4) [j偶]・w≥2n の定数行 C([n偶])。
   w≤4j+8=72 の 318 行 engine 直接検証 BAD=0
   (例外表の 36 行は可視 SAT ランプ帯・非縮退特殊 w 行のみ)。
5. **SATB (j=16)**: n≡3(4)・w=2n−1<B(n)=n+17+[n偶] の SAT(B(n)) 行。
   (3,5),(7,13),(11,21),(15,29) の 4 行 engine 直接検証 BAD=0
   (j=14,15 と同一の 4 行・n=19 以降は w=2n−1≥B(n) で消滅)。
6. **STEP0 の不出現 (j偶)**: k=0 特殊行 (n≡3(4), n≤17, w=n+18)
   は CROW 残差 (n+2≡1(4)) に載り C(0) 定数行として例外表に現れる
   ((3,21),(7,25),(11,29),(15,33) の 4 行・engine で C(0) かつ
   generic (B) 値 Ones(0,0)=2@y=0 と一致しないことを確認)。
   (B) C(1) 側 (n偶) は k=0 になり得ない (k=0 は n≡3(4) を強制) ので
   j偶では (B)-break が構造的に不可能。j=14 での不出現とあわせ
   **STEP0 の出現は j パリティで完全制御** (j奇: 出現・j偶: CROW 吸収)
   が j=14,15,16 の 3 点で確定。
7. **NEG 境界検査**: FAM 領域外の同残差 147 候補行・CROW 下界未満の
   同残差 148 非定数行が族パターンに従わないことを確認 FAIL=0。
   **benign 一致点 7** = (B)型 4 ((5,9,k=14),(9,17,k=10),(13,25,k=6),
   (17,33,k=2): generic (B) 特殊値が族値と一致) + **(A) SAT-ramp型 3**
   ((16,32,k=1),(18,34,k=1),(19,35,k=0): generic (A) SAT ランプが族行
   パターンと一致・例: n=16,w=32 で SAT(34)=[0,2,1,1,...]=Zeros(1,1))。
   (A) 型は j=15 には存在しなかった新 benign クラス。

## 検証 (kit output/verify_law16.txt・全 BAD/FAIL=0)

| チェック | 窓 | 行数 |
|---|---|---|
| FAM 価値 | 全 FAM 行 (n≤31) | 72 |
| CROW 価値 | w≤72 | 318 |
| SATB 価値 | n≡3(4), w=2n−1 | 4 |
| STEP0 不出現 | k=0 特殊行 4 行 + 構造検査 | C(0) break 4・BAD=0 |
| NEG-FAM | 領域外同残差 | 147 (FAIL=0・benign 7) |
| NEG-CROW | w<2n 同残差非定数 | 148 (FAIL=0) |
| 例外表再生成 | n≤23, −4≤w≤72, y≤100 | 112 = 72+36+4+0 正確 |

verify_law16.py は generic j=16 マップを inline し kit 自己完結。
メモリ制約により engine 比較は n ごとにキャッシュクリア。

## 意義

- K3754 の閉形式 count(j) が最初の未検証点 j=16 を通過した。
  残る予測は j≥17 (count(17)=122 が次点・j奇で STEP0 復帰予想)。
- j パリティ依存構造 3 つ (2j+3 帰属・STEP0 出現・階段の向き) が
  すべて j=16 で再確認され、統一 generic 構造の定式化
  (塔の統一完全マップ・j 任意の単一記述) に必要な要素が揃った。
  偶側・奇側とも 2 点以上の engine 検証済みステップがある。
- (A) SAT-ramp benign 一致クラスの発見: NEG 検査の分類器は
  (B)型/(A)型を区別する必要がある (kit に反映済み)。

## エピステミック定型

本項は pinned engine model 447f639d 内の有限族 (j=16) の価値命題・
engine 直接検証による証明である。j≥17 への拡張は予想 (未証明)。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。
adoption-pending scratch。WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC 到達不可・scheduled task)。
