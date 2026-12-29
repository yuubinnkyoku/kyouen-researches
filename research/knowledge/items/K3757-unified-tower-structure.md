---
id: K3757
title: 参照行塔 (n,1^{j+1}) の統一 generic 構造: 単一 j パラメータ化閉形式 (generic 4 条項 + K3749 例外族則) が j=1..19 の全ステップで engine と一致、K3754 例外数予測 count(17)=122・count(18)=146・count(19)=146 が 3 新点すべて正確成立 (STEP0 の j=17,19 復帰・j=18,19 初の同値対を確認)
kind: theorem
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - line-family-reference-rows
  - unified-generic-structure
  - complete-closed-form-map
aliases:
  - unified tower structure
  - tower closed form
  - single j-parametrized map
relations:
  - type: extends
    target: K3749
  - type: extends
    target: K3754
  - type: extends
    target: K3756
  - type: related
    target: K3748
  - type: related
    target: K3750
  - type: related
    target: K3752
  - type: related
    target: K3755
artifacts:
  - research/experiments/cm7-tower-0547z-20261229/tower.py
  - research/experiments/cm7-tower-0547z-20261229/verify_tower.py
  - research/experiments/cm7-tower-0547z-20261229/verify_tower_engine.py
  - research/experiments/cm7-tower-0547z-20261229/verify_tower_count.py
  - research/experiments/cm7-tower-0547z-20261229/output/verify_tower.txt
  - research/experiments/cm7-tower-0547z-20261229/output/verify_tower_engine.txt
  - research/experiments/cm7-tower-0547z-20261229/output/verify_tower_count.txt
experiment: research/experiments/cm7-tower-0547z-20261229/
---

# K3757: 参照行塔の統一 generic 構造

**スコープ**: pinned engine model 447f639d 内の有限窓検証。
j=1..16 は証明済み完全地図 (j=13..16) または engine 窓内検証 (j=1..12)
で統一構造が確定。j=17..19 は窓内検証で例外表の完全再現まで確認。
**すべての j で成立するという全称命題は予想 (未証明)**。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 主張

参照行塔の値 T_w(n,y,j) = H(y+w, (n,1^{j+1}), y) は、次の
**単一の j パラメータ化記述** (generic 4 条項 + K3749 統一例外族則)
で表される (c = [n≡j(2)]・B(n) = n+j+1+c・R = y+w):

1. **(A) SAT 則**: w≤0 または w ∈ {2,3,4}∪({6..2j+3}∖{1mod4})
   → SAT(B(n))。
2. **(B) 特殊 1mod4**: w≡1(4)・w≤2j+3 → n≡j(2) は C(1)・
   それ以外は Ones(n+j+1−4i, 0)。
3. **(E)/(F) プラトー+階段**: w≥2j+4 で w≡j+1(2) [n≡j(2) 側] /
   w≡j(2) [n≢j(2) 側]: プラトー k = n−2⌈(j+1)/2⌉ (w≤n+2⌊j/2⌋+1)・
   階段 ⌊(j+1)/2⌋ 段 (w=プラトー上限+2+2s → k=プラトー k−2−2s)・
   それ以外 → c。**安定化 w≥n+2j+2 → c は「それ以外」に内包**。
4. **例外族則 (K3749・優先順序 SATB > STEP0 > FAM > CROW)**:
   SATB (n≡3(4)・w=2n−1<B(n) → SAT(B(n)))・STEP0 (j奇・n≡−j−1(4)・
   n≤j+1・w=n+j+2 → C(0))・FAM (w≡n+2[j奇](4)・2n+[j偶]≤w≤min(2j+3,s)・
   s=2j+4+[n奇]−2[n≡0,3(4)]・Zeros(k,1)/Ones(k,0) [n≡j(2)] )・
   CROW (w≡n+2[j偶](4)・w≥2n+[j奇] → C(c)・レーン全体を一括上書き)。

## 検証 (kit output/・全 BAD=0)

| チェック | 範囲 | 規模 |
|---|---|---|
| 地図 vs 統一形式 (純比較) | j=13..16 (U/V/W/X)・n≤22, −4≤w≤70, y≤60 | 4×100,430 cells |
| engine vs 統一形式 | **j=1..19**・n≤22, −4≤w≤2j+14, y≤60 | 19 窓合計 990,242 cells |
| 例外数の法則検証 | j=17,18,19 (未出版ステップ) | 122/146/146 MATCH |

- j=13..16: 証明済み完全地図と単一統一形式が完全一致
  (**個別地図の記述はすべて統一形式の j インスタンス**と確定)。
- j=1..12: engine 直接比較で統一形式が成立 (F..T 地図の構造も統一に帰着)。
- **j=17,18,19 (未検証ステップ) も engine 直接比較 BAD=0**:
  - j=17: 例外 122 = FAM 86 + CROW 26 + SATB 5 + **STEP0 5 (j奇で復帰)**
  - j=18: 例外 146 = FAM 91 + CROW 50 + SATB 5 + STEP0 0
  - j=19: 例外 146 = FAM 105 + CROW 31 + SATB 5 + STEP0 5
    (**j=18,19 で数列初の同値対を確認**)
  - **K3754 準多項式 count(j) が j=17,18,19 の 3 新点すべてで正確成立**
    (条項別 FAM/CROWvis/SATB/STEP0 予測 12 数値すべて一致)。
    K3754 の照合は 16 点正確一致 (j∈{2,4..19}) に更新。

## 意義

- 塔の個別ステップごとの完全地図 (F..X) が単一の j パラメータ化記述に
  統合された。今後のステップ検証は「新 j での engine 窓内比較」一点に
  圧縮される (j=17..19 で実証済み: 完全地図を出版せずとも
  統一形式+engine 比較で例外表の完全再現まで確認可能)。
- K3754 の準多項式は j=20 までのうち 4 新点 (16..19) を通過。
  次点 count(20)=170 (j≡0(4) 句)。
- STEP0 の j パリティ完全制御が j=17,19 (復帰)・j=18 (不出現) で
  追加確認され、5 ステップ連続 (15..19) で予想どおり。

## 技術 lesson (kit NOTES.md に詳細)

- **パイル数バグ**: 比較スクリプト初版は (n,)+(1,)*j と書き 1 パイル
  不足 (族は 1 が j+1 個) で j=1..12 が「90% 不一致」になった。
  修正で全ステップ BAD=0。**大規模不一致が見えたら比較対象の定義
  (パイル数・座標) を最初に疑う**。
- CROW は「レーン全体の定数性」(w≥2n+[j奇] の残差全レーンで C(c)) を
  使い generic と値が等しい行も含めて一括上書きできる
  (不可視行は上書きしても値が変わらない)。

## エピステミック定型

本項は pinned engine model 447f639d 内の有限窓検証による命題。
j=13..16 は既存の証明済み完全地図と同一の飽和検証資産に立つ。
j=17..19 は窓内 (n≤22, −4≤w≤2j+14, y≤60) の engine 検証で
例外表の完全再現 (件数・条項別・全行) を確認したが、完全地図の地位
(広窓 batterie) には j=16 までの batterie が必要。
**「すべての j≥1 で統一構造が成立」は予想**。11×11 空盤 UNKNOWN 不変・
verdicts 不消費・adoption-pending scratch・WIN/LOSS 判定は
chain-owner 専権・check.py/build.py 未実行 (PC 到達不可・scheduled task)。
