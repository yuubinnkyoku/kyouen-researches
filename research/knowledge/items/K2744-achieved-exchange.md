---
id: K2744
title: "有限計算 ACHIEVED-EXCHANGE (両窓 achieved 形式集合の窓間交換と未達成 gap 形式の k=23/24/25 3 点測定) [COMPUTED]: 達成形式集合 (2k²−5 形式) は各窓内で全 spot 不変だが両窓間では一致せず、k=23・24・25 のいずれでも **7↔7 交換** (共通 2k²−12 形式 + ep− のみ 7 + ep+ のみ 7) であり、交換 14 形式が 3 点で添字パラメトリックに完全一致 (42/42): ep− のみ {+2g_{2K−2}, +f_{2K−4}+g_{2K−4}, +g_{2K−4}+g_{2K}, −f_{2K−10}+g_{2K}, −f_{2K−6}+g_{2K−2}, −f_{2K−4}+f_{2K} (ep− MIN-FAMILY 形式), −f_{2K−4}+g_{2K−4}}・ep+ のみ {+2f_{2K−2} (K2736 単原子則メンバ), +f_{2K−4}+f_{2K}, +f_{2K}+g_{2K} (ep+ pin), +f_{2K}−g_{2K}, +g_{2K−4}−g_{2K} (ep+ MIN-FAMILY 形式), −f_{2K−10}+f_{2K−4}, −f_{2K−6}+f_{2K−2}} (族は [CONJECTURED]・3 点一致)。**未達成 gap 形式も 3 点でパラメトリック完全一致**: ep− sometimes-below 未達成 {+2f_{2K−2}, +21, +f_{2K−2}+g_{2K−2}} (below 数 k=23: 41/32/32・k=24: 38/32/32・k=25: 38/31/32)・ep+ never-below 未達成 {+21, +f_{2K−4}+g_{2K−4}, +f_{2K−2}+g_{2K−2}}・ep+ sometimes-below 未達成は k=23 で空集合 (+2g_{2K−2} は always-below 未達成)・k=24/25 で {+2g_{2K−2}} (29/35・36/41 spot) — **K2740 結果 10 (k=25 gap リスト) を手法完全独立で再検証し全件一致**・**K2739 追記の「k=24 ep+ 同型 3 形式」の実体を初特定** ({+21, +f44+g44, +f46+g46}・k=24 ep− sometimes {+2f46 38/42, +21 32/42, +f46+g46 32/42} は k=23/25 からのパラメトリック予測が事前宣言どおり的中)。宇宙レベル計数 (neverUniverse ep− 499/543・ep+ 519/557・condUniverse 18/12 / 4/6) は K2728 atlas k=24/25 行および K2739/K2740 の記述と全件一致。方法: achieved 集合を C(4k+2,5) 完全列挙 (BigInt) で窓端 spot から再構築 (k=23 は全 83 spot・k=24/25 は各窓の first/last 2 spot で窓内不変を検証 + 全 spot 出版計数 (alwaysBelow/conditionalCount/neverBelowAchieved) との交叉検証で全 spot 集合一致を制約)・宇宙 below 分類は出版済み prescan48/50.json の全 spot リストで独立再計算。+21 (2·'1') が両窓とも未達成で gap に常在する機構は未解明 (follow-up)"
kind: computation
status: computed
aliases: []
topics:
- achieved-forms
- unachieved-forms
- gap-forms
- cross-window-structure
- k-ladder
- single-atom-law
- min-family
- prescan
relations:
- type: extends
  target: K2738
  note: 結果 12 (両窓 achieved 集合の 7↔7 交換・k=23 初測定) の直接拡張。k=24/25 を追加測定し交換 14 形式のパラメトリック族 (3 点一致) を確立。K2738 の「k=21/22/24/25 の交換サイズは未測定」のうち k=24/25 を解消 (k=21/22 は残課題)
- type: related
  target: K2740
  note: 結果 10 (gapforms50b・k=25 の never-below/sometimes-below 未達成形式リスト) を手法完全独立 (achieved 集合を C(102,5) 完全列挙で再構築 + 出版 spot リストで宇宙分類を再計算) で再検証し全件一致 (ep− sometimes {+2f48, +21, +f48+g48}・ep+ never {+21, +f46+g46, +f48+g48}・ep+ sometimes {+2g48})。K2740 で未測定だった k=25 の交換 7↔7 を新規計測
- type: related
  target: K2739
  note: 追記の「k=24 ep+ の同型 3 形式」の実体を初特定 ({+21, +f44+g44, +f46+g46})。k=24 ep− sometimes {+2f46, +21, +f46+g46} は本項の測定前に k=23/25 からのパラメトリック予測として宣言し的中 (予測の事前宣言は kit README に記録)
- type: related
  target: K2736
  note: 交換族の ep+ のみメンバ +2f_{2K−2} と ep− のみメンバ +2g_{2K−2} は RUNG-WITNESS 定理の窓別達成リスト (ep− G / ep+ F) の直接の帰結であり、交換が空でないことの全称的理由付け
- type: related
  target: K2714
  note: 交換族に各窓の MIN-FAMILY 形式が含まれる (ep− のみ −f_{2K−4}+f_{2K}・ep+ のみ +g_{2K−4}−g_{2K})。MIN-FAMILY の窓別性と交換族の構造的関係は未解明
- type: depends_on
  target: K2685
  note: box_q0 pin (ep− +g2+g_{2K}・ep+ +f_{2K}+g_{2K}) は定理 QG から適用。ep+ pin +f_{2K}+g_{2K} 自身が ep+ のみの達成形式 (交換族メンバ)
- type: related
  target: K2728
  note: 本項の宇宙レベル計数 (neverUniverse・condUniverse) が atlas k=24/25 行 (K2739/K2740 経由の記載) と全件一致 — atlas の atom レベル分類と本項の BigInt 全 spot 再計算の相互検証
artifacts:
- path: research/experiments/achieved-exchange-1820z-20261220/extract25.js
  role: verification-script
  note: k=25 achieved 形式集合抽出 (C(102,5) 完全列挙・BigInt・spot 1 個から達成値集合を取得し 5304 形式宇宙で同定)
- path: research/experiments/achieved-exchange-1820z-20261220/extractK.js
  role: verification-script
  note: k パラメータ化版 (EK 環境変数・k=24 で使用・C(98,5) = 67,910,864)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms25x.js
  role: verification-script
  note: k=25 の gap 形式 + 交換の測定 (achieved 集合を extract25.js で再構築・宇宙 below 分類を出版 spot リスト全 83 spot で再計算・K2740 結果 10 の期待値との交叉チェック込み)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms24x.js
  role: verification-script
  note: k=24 の gap 形式 + 交換の測定 (同構成・K2739 追記の「同型 3 形式」特定とパラメトリック予測の事前宣言込み)
- path: research/experiments/achieved-exchange-1820z-20261220/k25-spots.json
  role: support-data
  note: k=25 両窓の全既約有理 spot リスト (出版済み prescan50.json (K2740 kit) から抽出・83 spot)
- path: research/experiments/achieved-exchange-1820z-20261220/k24-spots.json
  role: support-data
  note: k=24 両窓の全既約有理 spot リスト (出版済み prescan48.json (K2739 kit) から抽出・77 spot)
- path: research/experiments/achieved-exchange-1820z-20261220/model.js
  role: support-script
  note: model_points/cipow (既存 kit と verbatim・同一 sha256 56eaf81d…)
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms25x.json
  role: verification-output
  note: k=25 の測定結果 (allOK true・K2740 期待値全件一致・交換 1238+7+7)
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms24x.json
  role: verification-output
  note: k=24 の測定結果 (allOK true・パラメトリック予測全件的中・交換 1140+7+7)
- path: research/experiments/achieved-exchange-1820z-20261220/README.md
  role: experiment-readme
- path: research/experiments/achieved-exchange-1820z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/experiments/s44-prescan-1545z-20261220/gapforms44.js
  role: verification-script
  note: k=23 の交換・gap 測定 (同セッション・s44 kit に同梱・全 83 spot で achieved 不変を直接検証)
- path: research/log/2026-12-20-s44-prescan-1820z.md
  role: session-log
  note: 同セッション (1820z) の追加分析として実行・出版
---

# 有限計算 ACHIEVED-EXCHANGE (両窓 achieved 形式集合の窓間交換と未達成 gap 形式の k=23/24/25 3 点測定) [COMPUTED]

## 主張の範囲

k = 23, 24, 25 の 3 点における**有限計算** ([COMPUTED])。
交換 14 形式・gap 形式のパラメトリック族の全称化は
**[CONJECTURED]** (3 点一致・k ≤ 22 と k ≥ 26 は未測定)。
11×11 空盤への言及なし。

## 設定

- 各 k の盤面 model_points(k,A,B) (4k+2 点) の C(4k+2,5) 完全列挙
  (BigInt) で spot ごとの達成 box5 値集合を計算し、
  有限形式宇宙 ((4k+1) 原子・単原子 {±1,±2} + pair 4 系) で
  達成形式集合を同定 (k=23: 4512 形式・k=24: 4900・k=25: 5304)。
- 達成形式集合は**各窓内で全 spot 不変** (k=23 は全 83 spot で直接検証・
  k=24/25 は各窓の first/last spot (2/窓) で検証 + 出版済み全 spot
  計数 (alwaysBelow・conditionalCount・neverBelowAchieved) との
  交叉検証で全 spot の集合一致を制約)。
- 宇宙レベル below 分類 (never/conditional/always) は出版済み
  prescan48/50.json の**全 spot リスト**で BigInt 独立再計算
  (atlas (K2728) とは独立)。
- box_q0 pin (K2685): ep− = +g2+g_{2K}・ep+ = +f_{2K}+g_{2K}。

## 結果

1. **両窓 achieved 集合の 7↔7 交換 (3 点)**: 達成 2k²−5 形式のうち
   2k²−12 形式は両窓共通・7 形式ずつが窓固有 (k=23: 1046+7+7・
   k=24: 1140+7+7・k=25: 1238+7+7)。
2. **交換 14 形式のパラメトリック族 (3 点一致・42/42)**:
   | # | ep− のみ | ep+ のみ | 備考 |
   |---|---|---|---|
   | 1 | +2g_{2K−2} | +2f_{2K−2} | K2736 単原子則メンバ (ep− G / ep+ F) |
   | 2 | +f_{2K−4}+g_{2K−4} | +f_{2K−4}+f_{2K} | |
   | 3 | +g_{2K−4}+g_{2K} | +f_{2K}+g_{2K} | ep+ pin が ep+ のみ達成 |
   | 4 | −f_{2K−10}+g_{2K} | +f_{2K}−g_{2K} | |
   | 5 | −f_{2K−6}+g_{2K−2} | +g_{2K−4}−g_{2K} | ep+ MIN-FAMILY 形式 |
   | 6 | −f_{2K−4}+f_{2K} | −f_{2K−10}+f_{2K−4} | ep− MIN-FAMILY 形式 |
   | 7 | −f_{2K−4}+g_{2K−4} | −f_{2K−6}+f_{2K−2} | |
   (行は k=23/24/25 の実測リストを添字規約で整理したもの。
   実測: k=23 ep− {+2g44, +f42+g42, +g42+g46, −f36+g46, −f40+g44,
   −f42+f46, −f42+g42}・ep+ {+2f44, +f42+f46, +f46+g46, +f46−g46,
   +g42−g46, −f36+f42, −f40+f44} ほか k=24/25 は +2/+4 シフトで
   全 14 形式一致。)
3. **未達成 gap 形式 (3 点一致)**:
   - ep− sometimes-below 未達成 = {+2f_{2K−2}, +21, +f_{2K−2}+g_{2K−2}}
     (below 数 k=23: 41/32/32・k=24: 38/32/32・k=25: 38/31/32)。
   - ep− never-below 未達成 = **空集合** (3 点とも neverUniverse =
     neverAchieved・never-below 宇宙形式はすべて達成)。
   - ep+ never-below 未達成 = {+21, +f_{2K−4}+g_{2K−4},
     +f_{2K−2}+g_{2K−2}}。
   - ep+ sometimes-below 未達成: k=23 = 空 (+2g44 は 41/41 spot で
     pin 未満の always-below 未達成)・k=24 = {+2g46 29/35}・
     k=25 = {+2g48 36/41} — +2g_{2K−2} の ep+ below 状態の k 依存。
4. **K2740 結果 10 の独立再検証 (全件一致)**: k=25 の gap リスト
   (ep− sometimes {+2f48, +21, +f48+g48}・ep+ never {+21, +f46+g46,
   +f48+g48}・ep+ sometimes {+2g48}) が本項の手法 (achieved 集合を
   C(102,5) 完全列挙で再構築 + 出版 spot リストで宇宙分類を再計算) で
   完全再現。宇宙計数も atlas と一致 (neverUniverse 543/557・
   condUniverse 12/6)。
5. **K2739 追記「k=24 ep+ 同型 3 形式」の実体初特定**:
   {+21, +f44+g44, +f46+g46}。k=24 ep− sometimes {+2f46 38/42,
   +21 32/42, +f46+g46 32/42} は測定前に k=23/25 からの
   パラメトリック予測として kit README に宣言したものがそのまま的中
   (宇宙計数 neverUniverse 499/519・condUniverse 18/4 は K2739/K2728
   記載と一致)。
6. **+21 (2·'1' 原子) の特異性**: 3 点とも両窓で未達成かつ
   ep− では sometimes-below・ep+ では never-below。gap 両窓に常在
   する唯一の形式。機構は未解明 (follow-up)。

## 実行方法・検証

kit README (research/experiments/achieved-exchange-1820z-20261220/)
参照。k=23 の測定は s44 kit の gapforms44.js (全 83 spot の achieved
不変を直接検証・outputs/gapforms44.json)。k=24/25 は
extract25.js/extractK.js (spot 1 個の C(4k+2,5) 完全列挙・k=25 は
83,291,018 subset・k=24 は 67,910,864) + gapforms24x/25x.js
(出版 spot リスト全 spot の宇宙 below 分類再計算 + 期待値交叉
チェック allOK true)。

## エピステミック状態

[COMPUTED] (k=23/24/25 有限)。交換族・gap 形式族の全称化は
[CONJECTURED] (3 点パラメトリック一致・k ≤ 22 (K2730/K2735 kit から
同様に測定可能) と k ≥ 26 は未測定)。K2736 単原子則が交換の
非空性を全称的に強制する点は定理帰結。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
