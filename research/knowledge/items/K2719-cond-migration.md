---
id: K2719
title: "集計 COND-MIGRATION (k=8..13 条件付き box 形式の窓間移動と family ladder) [COMPUTED]: 公開済み 6 prescan (s=14..24・K2708/K2709/K2710/K2715/K2716/K2717) の always/never/conditional 分類の全量集計 (新規列挙なし・純集計)。**famA コア法則**: famA = +g_{2r}+f_{2K−6} のコア {+g6, +g_{2K−8}} は k=8..13 の全 6 点でちょうど 1 つの窓に条件付きで現れ、窓は k=10→11 で ep+ から ep− へ反転 (ep+ k=8..10 → ep− k=11..13)。固定 index メンバー (g8, g10) は通過型 (1-2 点で条件付きの後 never 化し窓の上へ通過)。famB = −f4+g_{2r} も同一方向 (ep+ k=9,10 → ep− k=10..13・−f4+g6 のみ k≥12 で存続)。famC = +g_{2K−2}+1 は ep+ で k≤10 never → k=11..13 条件付き (低 t 側・3 点とも非単調・below 1/7/5)・ep− は全 6 点で never。famD = +f_{2K−2}+1 (= +f_s+1) は ep− 条件付き 6/6 (24/29/30/26/33/31・高 t 単調)・ep+ never 6/6。**famE = +g_{2r}+f_{2K−8} は k=8..12 で両窓全構成員 always (条件付きゼロ) → k=13 で ep+ に初の条件付き {g10 (32/36), g12 (30/36)}**。すなわち k=13 の ep+ 高 t 側新規形式 (K2717) は famA の再出現ではなく ladder の次段。ep− 条件付き数系列 1/1/4/7/4/4・ep+ 2/4/3/1/1/3・**k≥12 で ep− 条件付きはちょうど 4 {+f_{2K−2}+1, +g6+f_{2K−6}, +g_{2K−8}+f_{2K−6}, −f4+g6} に定常化**。always+never+cond = 2k²−5 が全 12 (k,窓) レコードで厳密成立 (分類側からの達成不変量の独立確認・源 kit 公表値と 0 矛盾)。family ladder 予想 [CONJECTURED]: F_j = +g_{2r}+f_{2K−4−2j} は j が大きいほど遅れて ep+ に参入し、その後数 k で ep− へ移動する。k=14 予測 (事前登録): ep− 条件付きちょうど 4 {+f26+1, +g6+f22, +g20+f22, −f4+g6}・famA/famB の ep+ 全構成員 never・famE (f20 系) ep+ 条件付き非空。決定性 2 回 hash 一致 (出版時 abort-on-mismatch ゲート)"
kind: computation
status: computed
aliases: []
topics:
- k-ladder
- conditional-forms
- window-migration
- family-ladder
- rank-structure
- q0-family
relations:
- type: depends_on
  target: K2708
  note: 源 prescan (k=8・s=14)。always 57/52・ep+ 条件付き {+g8+f10, +g6+f10}・ep− 条件付き {+f14+1}
- type: depends_on
  target: K2709
  note: 源 prescan (k=9・s=16)。ep+ 条件付き 4 (−f4+g8 を含む)・ep− 条件付き {+f16+1}
- type: depends_on
  target: K2710
  note: 源 prescan (k=10・s=18)。ep− 条件付き 4・ep+ 条件付き 3・famA 両窓出現の移行点
- type: depends_on
  target: K2715
  note: 源 prescan (k=11・s=20)。ep− 条件付き 7 (最大)・ep+ 条件付き {+g20+1}
- type: depends_on
  target: K2716
  note: 源 prescan (k=12・s=22)。ep− 条件付き 4・ep+ 条件付き {+g22+1}
- type: depends_on
  target: K2717
  note: 源 prescan (k=13・s=24)。ep+ 両側混在 {+g10+f18, +g12+f18, +g24+1}・claim Notes 推奨 (c) の実行
- type: extends
  target: K2717
  note: claim Notes (c)「ep+ 条件付きの k=8..13 遡及集計」の実行。g_{2r}+f_{2K−8} 系が k≤12 で一度も条件付きでなかったこと (k=13 が初参入) を確定し、「k≤10 以来の再出現」を「別 family の初参入」に修正
- type: related
  target: K2713
  note: trig 辞書 (f_{2r}, g_{2r}, t = cot θ)。各 cross は明示的三角方程式の根であり、移動法則の全称化は K2713 帰着の証明レーンで攻められる (bracket は 1e-2 スケールの数値アンカー)
- type: related
  target: K2711
  note: ep− 条件付き family の全称定理 (T1-T7)。本集計の ep− 定常署名 4 形式との突合は次課題
artifacts:
- path: research/experiments/cond-migration-0830z-20261220/condmig.js
  role: verification-script
  note: 純集計 (探索なし)。6 prescan JSON 読み込み・famA..famE 分類・partition gate・FNV-1a dual-lane hash 出力
- path: research/experiments/cond-migration-0830z-20261220/outputs/condmig.json
  role: verification-output
  note: perK (k=8..13・両窓の spot 数・always/never 数・条件付き全リスト) + families (famA..famE 構成員別 4 分類)。決定性 2 回 hash 一致
- path: research/experiments/cond-migration-0830z-20261220/outputs/determinism.txt
  role: verification-output
  note: run1/run2 hash (6572c6497574a92f)・出版時 abort-on-mismatch ゲートの記録
- path: research/experiments/cond-migration-0830z-20261220/README.md
  role: experiment-readme
- path: research/experiments/cond-migration-0830z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-q0struct-0830z.md
  role: session-log
---

# 集計 COND-MIGRATION (k=8..13 条件付き box 形式の窓間移動と family ladder) [COMPUTED]

## 主張の範囲

k = 8..13 (s = 14..24) の 6 prescan kit (K2708/K2709/K2710/K2715/K2716/K2717)
で出版済みの always/never/conditional 分類データの**全量集計**。
新規探索・新規列挙なし ([COMPUTED] は各源 kit の有限計算の集計に対し
て付与)。全称主張は family ladder 予想のみで [CONJECTURED] と明示。

## 設定 (family 定義・k = K)

- famA: +g_{2r}+f_{2K−6} (2r = 2..2K)
- famB: −f4+g_{2r} (2r = 2..2K)
- famC: +g_{2K−2}+1
- famD: +f_{2K−2}+1 (= +f_s+1・s = 2K−2)
- famE: +g_{2r}+f_{2K−8} (2r = 2..2K)

各形式を両窓で 4 分類: always (窓内全 spot で below) / never (達成形式
だが窓内全 spot で below なし) / cond (cross が窓内・belowAt と
monotoneBelow 付き) / notAchieved (2k²−5 達成形式集合の外)。
単調 (高 t 側 below) 形式では、always ⟺ cross が窓の下、never ⟺ cross
が窓の上、cond ⟺ cross が窓内。よって 3 分類は cross 点の窓に対する
位置を表す。

## 結果

1. **famA コア法則 (本項目の主結果)**: famA のコア
   {+g6+f_{2K−6}, +g_{2K−8}+f_{2K−6}} は k=8..13 の**全 6 点でちょうど
   1 つの窓に条件付き**で現れ、属する窓は k=10→11 で ep+ から ep−
   へ反転する:
   - ep+ 側 (k=8/9/10): +g6+f10 (36/43)・+g8+f10 (40/43) /
     +g6+f12 (18/39)・+g10+f12 (19/39) / +g6+f14 (4/43)・+g12+f14 (5/43)
     (g_{2K−8} = g8/g10/g12 とコア g6。below 数は k とともに減少し
     cross が窓の上端へ寄る)
   - ep− 側 (k=11/12/13): +g6+f16 (32/37)・+g14+f16 (31/37) /
     +g6+f18 (31/39)・+g16+f18 (28/39) / +g6+f20 (24/42)・+g18+f20 (18/42)
   - k=11 以降 famA の ep+ 内構成員 (g6..g_{2K−6} 帯) は**全員 never**
     (cross が ep+ 窓の上に出た)。
   - **存続機構の解釈**: 固定 index メンバーは通過型 (+g8: ep+ k=8,9
     → ep− k=10,11 → never k=12,13。+g10: ep+ k=9 → ep− k=10 →
     never k=11。cross が k とともに上昇し窓を通過)。コアの
     g_{2K−8} は index が k を追跡するため cross が窓内に留まる
     (K2717 の「コア存続」の機構説明)。
2. **famB (−f4+g_{2r}) 同一方向移動**: ep+ 条件付きは k=9 (−f4+g8・
   30/39) と k=10 (−f4+g6・24/43) のみ。ep− 条件付きは k=10 (−f4+g8・
   4/41) → k=11 (−f4+g6 26/37・−f4+g14 17/37) → k=12 (−f4+g6 16/39) →
   k=13 (−f4+g6 5/42)。−f4+g6 の窓反転は famA コアと同じ k=10→11。
   k≥12 で ep− に残るのは −f4+g6 のみ (famA と違い追跡コアなし)。
3. **famC (+g_{2K−2}+1) の never→条件付き転換**: ep+ では k=8/9/10 は
   never、k=11/12/13 で条件付き (below 1/7/5・いずれも低 t 側で
   monotoneBelow = false)。ep− では全 6 点で never。転換点は famA/famB
   の窓反転と同じ k=10→11。
4. **famD (+f_{2K−2}+1) は不変**: ep− 条件付き 6/6 (below 24/29/30/26/33/31・
   すべて高 t 側単調)、ep+ never 6/6。k=8..13 で構造不変
   (+f_s+1 条件付き系列の延長確認)。
5. **famE (+g_{2r}+f_{2K−8}) は k=13 で初参入**: k=8..12 では両窓の
   全構成員が always (f10/f12/f14/f16 系に条件付き・never なし)。
   k=13 (f18 系) で ep+ に初の条件付き {+g10+f18 (32/36)・
   +g12+f18 (30/36)} (高 t 側単調)。ep− では k=13 も全構成員 always。
   **K2717 の「k≤10 以来の ep+ 高 t 側条件付きの再出現」は修正され、
   k=8..10 の形式は famA・k=13 の形式は famE で別 family。k=13 は
   famE の条件付き初参入** (ladder の次段)。
6. **条件付き数系列と ep− 定常署名**: ep− 1/1/4/7/4/4・ep+ 2/4/3/1/1/3
   (k=8..13)。ep− の 7 (k=11) は移行期の過員 (+g8+f16・+g12+f16・
   −f4+g14) による山。**k≥12 で ep− 条件付きはちょうど 4** =
   {+f_{2K−2}+1, +g6+f_{2K−6}, +g_{2K−8}+f_{2K−6}, −f4+g6}
   (famD + famA コア + famB 残存) に定常化。ep+ は k=11/12 で famC のみ
   (1)、k=13 で famE 参入により 3。
7. **partition 検証**: always+never+cond = 2k²−5 が全 12 (k,窓)
   レコードで厳密成立 (123/157/195/237/283/333)。分類 3 リストの
   互いに素な分割として達成不変量を独立確認。源 kit の公表値
   (K2708..K2717) と 0 矛盾。

## family ladder 予想 [CONJECTURED]

F_j := {+g_{2r}+f_{2K−4−2j}} (j=1 が famA・f=2K−6、j=2 が famE・
f=2K−8) とおくと、観測 (k=8..13) は以下と整合する:

- F_1 (famA) は k=8 時点で ep+ 条件付き (コアで参入済み)・k=11 で
  ep− へ反転完了。
- F_2 (famE) は k=13 で ep+ に初参入。
- 各 family の cross 点群は k の増加とともに (窓に対して) 上昇し、
  ep+ 窓 → ep− 窓 → 窓の上へ通過する。固定 index メンバーは通過型、
  g_{2K−4−2j} 系の追跡メンバーと g6 は遅く残る。

予想: F_2 はその後数点で ep+ に留まり、のち ep− へ反転する。
さらなる F_3 (f_{2K−10} 系) がより大きな k で ep+ に参入する。
機構は K2713 の trig 辞書で cross 方程式を解くことで全称化できる
見込み (証明レーン・次課題)。

## k=14 (s=26) 予測 (事前登録・K2717 claim Notes 予測への追加)

- ep− 条件付きはちょうど 4: {+f26+1, +g6+f22, +g20+f22, −f4+g6}
  (g20 = g_{2K−8} at K=14)。
- famA/famB の ep+ 内構成員は全員 never。
- famE (f20 系) の ep+ 条件付きは非空 (構成員は未登録)。
- famC (+g26+1) は ep+ 低 t 側条件付き (below 数は未登録)・ep− never。
- famD (+f26+1) は ep− 高 t 側条件付き・ep+ never。
- partition: always+never+cond = 2·14²−5 = 387 (両窓)。

## 実行方法・検証

kit (research/experiments/cond-migration-0830z-20261220/) 参照。
condmig.js (純集計) が 6 源 prescan JSON から outputs/condmig.json
を再生成する。決定性: 同一コードを sandbox 内 2 回実行し compact
FNV-1a dual-lane hash 6572c6497574a92f で一致を確認 (出版時
abort-on-mismatch ゲート)。入力は公開 blob と byte 等価 (各源 kit
の fetch-back 検証済み)。新規 claim ファイルなし (新規計算なし・
源泉は K2708..K2717 の各 claim)。

## エピステミック状態

[COMPUTED] (k=8..13・公開済み有限計算の集計)。family ladder は
[CONJECTURED]。MIN-FAMILY 全称化は K2714/K2717 と同じく
[CONJECTURED]。11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
