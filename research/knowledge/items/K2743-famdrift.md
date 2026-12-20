---
id: K2743
title: "有限計算 FAMDRIFT (全条件付き family の根 drift atlas・K2719 通過機構予想の定量確認) [COMPUTED]: K2719 (COND-MIGRATION) が予想した機構「各 family の cross 点群は k の増加とともに窓に対して上昇し、ep+ 窓 → ep− 窓 → 窓の上へ通過する」を全 family・k=7..30 両窓で定量化した。family 分類 (F_j = {+g_{2r}+f_{2k−4−2j}} (j=0..12・K2719 の明示公式)・famC = {+g_{2k−2}+1}・famD = {+f_{2k−2}+1}・famB/F/G/H = {−f4/6/8/10+g_{2r}}) が出版 corpus の条件付き 179 形式を **179/179 で完全被覆** (唯一の特殊形 +g4+f10 (k=7 ep−) は F_0)・famdrift の連続条件付き member と出版 conditionalCandidates の差分はちょうど K2742 の GAP-ROOTED 10 形式 (PUBLISHED-NOT-COMPUTED = 0)。**寿命表 (中心的結果)**: F_1 (famA) ep+ 8,9,10,14..30 / ep− 10..20・F_2 (famE) ep+ 13..19 / ep− 14..30・F_3 (famE2) ep+ 18..21,25..30 / ep− 19..29・F_4 ep+ 22..25,27..30 / ep− 23..30・F_5 ep+ 27..30 / ep− 28..30・famB ep+ 9,10 / ep− 10..13・famC ep+ 11..30 / ep− なし・famD ep− 7..30 / ep+ なし・famF ep+ 15,20..22 / ep− 14..16,20..25・famG ep+ 22 / ep− 19,20,22..24・famH ep+ 23,26 / ep− 23,24,26,27。**K2740 の 2 大未説明観測を機械説明 (中心的結果 2)**: (1) 「famE ep+ 6 窓連続不在 (k=20..25)」は F_2 の ep+→ep− 通過完了 — 追跡 member +g8+f_{2k−8} の ep+ 正規化位置が 0.025 (k=15) → 0.271 → 0.493 → 0.695 → 0.878 (k=19) と単調上昇して k=20 で全 member が ep+ 窓を抜け、ep− 側で +g8+f_{2k−8} が 0.027 (k=20) → 0.664 (k=30) で継続。(2) 「famE2 ep+ 復帰 (k=25)」は旧 cohort の復帰ではなく新 cohort の参入 — 旧 cohort (+g12+f_{2k−10} 等) は k=21 で ep+ 抜け (0.736)・k=22..24 は新旧 cohort 間の空隙・k=25 で新追跡 member +g10+f_{2k−10} が 0.058 で参入 (k=30 で 0.747)。**F_j ladder の定量確認 (中心的結果 3)**: ep+ 初参入は F_1@8 → F_2@13 → F_3@18 → F_4@22 → F_5@27 (約 4〜5k 間隔) で K2719 の「さらなる F_3 がより大きな k で ep+ に参入」予想を F_4/F_5 まで拡張確認。固定 g-index member は単調上昇で通過型・g-index が小さいほど遅い (F_1 の第 2 波 +g4+f_{2k−6} は k=14 参入・k=30 でも 0.463 で ep+ 内)。**通過型の例外 (中心的結果 4)**: famD (+f_{2k−2}+1) の ep− 位置は 0.459 (k=7) → 0.105 (k=30) と単調下降 (k×normPos ≈ 3.2 で漸近的に窓低端へピン)・famC (+g_{2k−2}+1) の ep+ 位置は 0.027 (k=11) → 0.756 (k=30) と緩慢上昇で、両者とも k=30 までに窓を抜けない (famD の ep− 全期間出現・famC の ep+ 11..30 全期間出現と整合・永久型の候補)。famB は通過型の小型標本 (−f4+g6 が 0.285 → 0.622 → 0.903 で k=14 に ep− 抜け・ep− 寿命 10..13)。**相互検証**: k=23/26 で famdrift の計算集合が K2742 predictk 事前登録予測と完全一致 (差分はちょうど PATTERN 4 形式) — 独立 2 スクリプトの一致。k=27..30 の family 出現集合は将来の s54+ prescan に対する事前登録予測"
kind: computation
status: computed
aliases: []
topics:
- cond-migration
- family-ladder
- root-drift
- famdebut-validation
- k-ladder
- conditional-forms
- below-roots
- preregistered-prediction
relations:
- type: extends
  target: K2719
  note: COND-MIGRATION の family ladder 予想 (「cross 点群は ep+ 窓 → ep− 窓 → 窓の上へ通過」・「さらなる F_3 がより大きな k で ep+ に参入」) を全 family・k=7..30 で定量確認し F_4/F_5 まで拡張。F_j の明示公式を分類に使用
- type: extends
  target: K2742
  note: famF (−f6+g8) の根 drift と寿命 k=20..25 を全 family に一般化。GAP-ROOTED 10 形式がすべて family 内 member であることを特定 (連続条件付きの完全な系譜: 出版条件付き + PATTERN (family 外・未達成) + GAP-ROOTED (family 内・grid-always))
- type: extends
  target: K2740
  note: s50-prescan が未説明とした「famE ep+ 6 窓連続不在 (k=20..25)」と「famE2 ep+ 復帰 (k=25)」を F_2 の通過完了と F_3 の新 cohort 参入で機械説明
- type: related
  target: K2728
  note: FAMDEBUT atlas の family 出現/不在パターン (k=20..25 行) が根 drift で完全説明されることを確認。atlas の予測対象 k=26..30 に対し famdrift は member レベルの根と正規化位置つき予測を提供
- type: depends_on
  target: K2685
  note: box_q0 pin (QG) が根の定義 val(F,θ) = box_q0(θ) を与える
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約 (原子 index 昇順・'1' 最後)。family 分類は形状ベースで 179/179 被覆が完全性の経験的検証
artifacts:
- path: research/experiments/famdrift-1805z-20261220/famdrift.js
  role: verification-script
  note: k=7..30 両窓・全 family member の根計算 (走査 4000 点 + 200 分割)・条件付き member の正規化位置記録・出版 corpus 179/179 被覆検証・寿命表生成
- path: research/experiments/famdrift-1805z-20261220/outputs/famdrift-atlas.json
  role: verification-output
  note: 完全 atlas (k=7..30・両窓・全 family の条件付き member・根・正規化位置・寿命表・検証結果) (sha256 168473c4…・決定性 2 回 byte 一致)
- path: research/experiments/famdrift-1805z-20261220/README.md
  role: experiment-readme
- path: research/experiments/famdrift-1805z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/claims/2026-12-20-1805z-famdrift-claim.md
  role: claim
  note: OPEN (寿命表・機構の事前主張) → CLOSED (179/179 被覆・相互検証の確定結果)
- path: research/log/2026-12-20-famdrift-1805z.md
  role: session-log
---

# K2743: FAMDRIFT — 全条件付き family の根 drift atlas と K2719 通過機構の定量確認

## 概要

K2719 (COND-MIGRATION) は k=8..13 の集計から「各 family の cross 点群は
k の増加とともに (窓に対して) 上昇し、ep+ 窓 → ep− 窓 → 窓の上へ通過
する」という機構を予想し、「機構は K2713 の trig 辞書で cross 方程式を
解くことで全称化できる見込み (証明レーン・次課題)」とした。本項は
その計算側の全般化である: 全 family・k=7..30・両窓で各 member の
below-cross 根を計算し、寿命表と member レベルの drift を確定した。

## 結果

### 1. family 分類の完全被覆 (検証)

F_j = {+g_{2r}+f_{2k−4−2j}} (j=0..12・K2719 の明示公式)・famC =
{+g_{2k−2}+1}・famD = {+f_{2k−2}+1}・famB/F/G/H = {−f4/6/8/10+g_{2r}}
の分類で出版 corpus の条件付き 179 形式が 179/179 被覆された
(唯一の特殊形 +g4+f10 (k=7 ep−) は j=0 の F_0)。famdrift の計算した
連続条件付き member と出版 conditionalCandidates の差分はちょうど
K2742 の GAP-ROOTED 10 形式で、PUBLISHED-NOT-COMPUTED は 0。
すなわち連続条件付きの完全な系譜は:

  連続条件付き = 出版条件付き (179・すべて family 内) + PATTERN
  (4 形式・family 外・未達成) + GAP-ROOTED (10 形式・family 内・
  grid-always)

### 2. 寿命表 (k=7..30)

| family | ep+ | ep− |
|---|---|---|
| F_0 | — | 7 |
| F_1 (famA) | 8,9,10, 14..30 | 10..20 |
| F_2 (famE) | 13..19 | 14..30 |
| F_3 (famE2) | 18..21, 25..30 | 19..29 |
| F_4 | 22..25, 27..30 | 23..30 |
| F_5 | 27..30 | 28..30 |
| famB | 9,10 | 10..13 |
| famC | 11..30 | — |
| famD | — | 7..30 |
| famF | 15, 20..22 | 14..16, 20..25 |
| famG | 22 | 19,20,22..24 |
| famH | 23, 26 | 23,24,26,27 |

### 3. K2740 の 2 大未説明観測の機械説明

- **famE ep+ 6 窓連続不在 (k=20..25) = F_2 の ep+→ep− 通過完了**:
  追跡 member +g8+f_{2k−8} の ep+ 正規化位置は 0.025 (k=15) →
  0.271 (16) → 0.493 (17) → 0.695 (18) → 0.878 (19) と単調上昇し、
  k=20 で全 member が ep+ 窓を抜ける。ep− 側では +g8+f_{2k−8} が
  0.027 (k=20) → 0.664 (k=30) で継続し、F_2 の ep− 出現は k=14..30。
- **famE2 ep+ 復帰 (k=25) = 新 cohort の参入**: 旧 cohort
  (+g12+f_{2k−10}・+g14+f_{2k−10} 等) は k=21 で ep+ を抜け
  (最後の位置 0.736)・k=22..24 は新旧 cohort 間の空隙・k=25 で新
  追跡 member +g10+f_{2k−10} が 0.058 で ep+ に参入 (k=30 で 0.747)。
  「復帰」ではなく新波であり、K2740 の「3 窓連続不在の打破」の
  実体は cohort 交代。

### 4. F_j ladder と member drift の則

- ep+ 初参入は F_1@8 → F_2@13 → F_3@18 → F_4@22 → F_5@27 (約 4〜5k
  間隔)。K2719 の「さらなる F_3 がより大きな k で ep+ に参入」を
  F_4/F_5 まで拡張確認。
- 固定 g-index member は正規化位置が単調上昇し、ep+ → ep− → 窓の上
  を通過する (K2719 予想機構の全 family での確認)。member は
  g-index が小さいほど遅い: F_1 の第 1 波 (+g6/+g8 系) は k=21 で
  ep− を抜けて終了、第 2 波 +g4+f_{2k−6} は k=14 に ep+ 参入後
  0.006 → 0.463 (k=30) と緩慢で k=30 でも ep+ 内。

### 5. 通過型の例外: famD (下降) と famC (緩慢上昇)

- famD (+f_{2k−2}+1) の ep− 正規化位置は 0.459 (k=7) → 0.105 (k=30)
  と単調**下降**し、k×normPos ≈ 3.2 がほぼ一定 — 漸近的に窓低端へ
  ピンする挙動。ep− 全期間 (k=7..30) で出現。
- famC (+g_{2k−2}+1) の ep+ 位置は 0.027 (k=11) → 0.756 (k=30) と
  緩慢上昇。ep+ 11..30 全期間で出現。
- 両者とも k=30 までに窓を抜けない。通過型でない「永久型」の
  候補であり、閉形式解析 (K2713 trig 辞書) による全称判定が次課題。

### 6. 相互検証と予測

- k=23/26 で famdrift の計算集合が K2742 predictk 事前登録予測と
  完全一致 (差分はちょうど PATTERN 4 形式)。独立 2 スクリプトの
  相互検証。
- k=27..30 の family 出現集合は将来の s54+ prescan に対する事前登録
  予測 (atlas JSON に全 member の根と正規化位置つき)。

## 検証と決定性

- famdrift-atlas: 決定性 2 回実行で byte 一致 (sha256 168473c4…)。
- 出版 corpus 179/179 被覆・GAP-ROOTED 差分完全一致・k=23/26 で
  predictk との完全一致。
- 入力 prescan 18 ファイルは GitHub から取得し byte 数を出版 kit と
  照合済み (K2741/K2742 セッションと同一取得物)。

## エピステミック状態

[COMPUTED] (k=7..30 の有限計算。k=26..30 は予測で s52+ 出版時に検証)。
K2719 の通過機構は全 family で有限確認されたが全称命題としては
[CONJECTURED] のまま (閉形式解析が証明レーン)。famD/famC の永久性は
[CONJECTURED] (k=30 までの観測 + k×normPos ≈ 3.2 の漸近スケーリング)。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。check.py/build.py 未実施
(repo checkout なし・慣例開示)。
