# 2026-12-20 1210z claim: FAMDEBUT atlas (条件付き形式族の cross atlas・全形式宇宙 below 分類 k=8..30・漸近分類法則) (fast lane s11)

## Status: CLOSED (2026-12-20 1210z 完了・K2728 として出版)

FAMDEBUT atlas 完了。validate allOK = true (k=8..19 出版観測の全件再現)・
achieve モード (各窓 1 spot C(4k+2,5) 完全列挙・総 22 億 8507 万評価) で
k=8..30 両窓の達成集合を独立算出・**k=20 は K2727 (s38 prescan・並走
セッション) と達成条件付き 15 形式・15 below 数・MIN-FAMILY・q0count・
distinct が完全一致 (相互独立検証・両セッションの予測は相互に事前登録)**。
**新規構造**: (1) 達成形式集合の 7 形式窓依存 involution (k=8..30 全 23 点
で機械検証・MIN-FAMILY 両窓形式はメンバー)・(2) ep− never⊆achieved /
ep+ 3 形式 law {+2·1, +f{X−4}+g{X−4}, +f{X−2}+g{X−2}} (全 23 点)・
(3) k-ladder k=21..30 延長 (distinct = 2k²−5・q0count(ep−) = 4·C(k−1,3)+2・
q0count(ep+) = 2・MIN-FAMILY minCount 4・universeMiss 0・23/23 点)・
(4) 漸近分類法則の精密化 ([CONJECTURED] + K=40/70/100 照合 [COMPUTED]・
solid 枝不一致 41→9→3)・(5) famH (−f10+gX) は k=23 ep− デビュー・
famI (−f12+gX) は k=28 デビュー。kit は
research/experiments/famdebut-atlas-1210z-20261220/・K item は K2728・
log は research/log/2026-12-20-famdebut-1210z.md。

## Scope (実行済み)

K2718 次課題 4「他の条件付き形式の cross の atlas 化」+ K2719 family ladder
予想の精密化 + K2725/K2726 (s34/s36 prescan) 次回レジューム
(famE2 デビュー機構・famE3/famH デビュー時期) を実施する。

- **atom レベル below 分類** (新規手法・部分集合列挙なし): 形式値と pin 値
  (ep− = +g2+g_{2K} / ep+ = +f_{2K}+g_{2K}・K2685 QG) の BigInt 比較は
  N^k·√2 因子でくくり出せば θ のみの trig 比較に帰着し spot 独立
  (cross は (k, 形式) ごとに単一 t*)。これにより C(4k+2,5) 列挙なしで
  全形式宇宙 (support≤2・係数 {±1,±2}) の always/never/conditional 分類を
  k=8..30 両窓 (B≤20 全既約 spot・prescan と同一 pickSpots 規約) で計算する。
- **検証**: k=8..19 の出版済み条件付き観測 (K2709/K2710/K2719/
  K2721..K2726・形式名 + below 数 + bracket) の全件再現を要求。
  さらに k=8..19 は 1 spot 完全列挙 (achieve モード) で達成形式集合
  (2k²−5) を独立計算し、atom レベル分類と突合する (二重検証)。
- **事前登録**: k=20..30 の条件付きリスト (形式名・below 数・cross bracket・
  単調性) を本 claim の成果物として出版する。s=38 (k=20) prescan は
  別 claim の可能性があるため、出版順序は log に開示する。
  famE3 (f_{2K−12} 系) デビュー時期・famG (−f8+gX) 退場時期・
  famH (−f10+gX) デビュー時期・famD/famC の always 化時期を含む。
- **漸近分類法則** (K→∞): F_j = +g_{2r}+f_{2K−4−2j} の固定 r メンバー・
  追跡メンバー (r = K−m)・famB_c = −f_{2c}+g_{2r}・famC/famD の
  両窓 always/never 帰結を O(1/K) 展開で導出し、k=40/70/100 で
  機械検証する ([CONJECTURED] + [COMPUTED] support・区間認証は次課題)。

## 重複回避

- s=36 (k=19) prescan は 1130z task 2 が完了済み (K2726)。s=38 prescan は
  本 claim としない (部分集合列挙は行わない)。
- COND-MIGRATION (K2719) の k=14..18 再集約は本 atlas の検証モードが
  上位互換 (公開 JSON の集計でなく第一原理からの再計算で k=8..19 を再現)
  するため本 claim に含めない。
- 新規 K 番号は K2727 を使用予定だったが、K2727 は並走 s38 セッションが
  使用したため **K2728 に再採番** (AGENTS.md 再採番規定どおり・push 直前に
  main で空き確認済み)。

## 成果物 (出版済み)

- research/experiments/famdebut-atlas-1210z-20261220/ (famatlas.js + model.js + outputs (famatlas 5 部 + achieve/validate/predictions/bigk JSON + determinism.txt) + README + MANIFEST)
- research/knowledge/items/K2728-famdebut-atlas.md
- research/log/2026-12-20-famdebut-1210z.md
- 本 claim は成果物出版と同時に CLOSED する (アトミック)。
