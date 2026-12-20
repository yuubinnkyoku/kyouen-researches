---
id: K2744
title: "有限計算 ACHIEVED-EXCHANGE (両窓 achieved 形式集合の窓間交換と未達成 gap 形式の k=14..25 12 点測定) [COMPUTED]: 達成形式集合 (2k²−5 形式) は各窓内で全 spot 不変だが両窓間では一致せず、k=14・15・16・17・18・19・20・21・22・23・24・25 のいずれでも **7↔7 交換** (共通 2k²−12 形式 + ep− のみ 7 + ep+ のみ 7) であり、交換 14 形式が 12 点で添字パラメトリックに完全一致 (168/168): ep− のみ {+2g_{2K−2}, +f_{2K−4}+g_{2K−4}, +g_{2K−4}+g_{2K}, −f_{2K−10}+g_{2K}, −f_{2K−6}+g_{2K−2}, −f_{2K−4}+f_{2K} (ep− MIN-FAMILY 形式), −f_{2K−4}+g_{2K−4}}・ep+ のみ {+2f_{2K−2} (K2736 単原子則メンバ), +f_{2K−4}+f_{2K}, +f_{2K}+g_{2K} (ep+ pin), +f_{2K}−g_{2K}, +g_{2K−4}−g_{2K} (ep+ MIN-FAMILY 形式), −f_{2K−10}+f_{2K−4}, −f_{2K−6}+f_{2K−2}} (族は [CONJECTURED]・12 点一致・k=21/20/19/18/17/16/15/14 は下向き out-of-sample で全予測的中)。**未達成 gap 形式も 12 点でパラメトリック完全一致**: ep− sometimes-below 未達成 {+2f_{2K−2}, +21, +f_{2K−2}+g_{2K−2}} (below 数 k=14: 36/24/24・k=15: 33/21/21・k=16: 36/25/25・k=17: 36/25/25・k=18: 40/30/30・k=19: 33/28/28・k=20: 37/29/29・k=21: 36/31/31・k=22: 31/24/24・k=23: 41/32/32・k=24: 38/32/32・k=25: 38/31/32)・ep+ never-below 未達成 {+21, +f_{2K−4}+g_{2K−4}, +f_{2K−2}+g_{2K−2}}・ep+ sometimes-below 未達成は k=14 {+2g26 30/40}・k=15 {+2g28 30/40}・k=16 {+2g30 31/39}・k=17 {+2g32 36/44}・k=18 {+2g34 33/41}・k=19 {+2g36 33/42}・k=20 {+2g38 31/39}・k=21 {+2g40 35/43}・k=22 {+2g42 35/42}・k=23 空集合 (+2g44 は always-below 未達成)・k=24 {+2g46 29/35}・k=25 {+2g48 36/41} — **k=23 が k=14..25 で唯一の不在点** — **K2740 結果 10 (k=25 gap リスト) を手法完全独立で再検証し全件一致**・**K2739 追記の「k=24 ep+ 同型 3 形式」の実体を初特定** ({+21, +f44+g44, +f46+g46})・k=22/24 の gap 形式は k=23/25 から・**k=21・k=20・k=19・k=18・k=17・k=16・k=15・k=14 (1920z) は 5/6/7/8/9/10/11 点族から下向き out-of-sample として**パラメトリック予測を事前宣言し全て的中 (k=20・k=19・k=18・k=17・k=16・k=15・k=14 は同セッション続行で 2・3・4・5・6・7・8 つ目の下向き out-of-sample)。宇宙レベル計数 (neverUniverse ep− 178/203/232/260/287/317/354/389/424/499/543・ep+ 190/217/243/269/296/330/368/400/436/519/557・condUniverse ep− 10/13/9/7/7/11/13/10/12/18/12・ep+ 5/4/4/5/9/8/6/6/7/4/6 (k=14/15/16/17/18/19/20/21/22/24/25)) は K2728 atlas k=17/18/19/20/21/22/24/25 行 (famatlas-k17-21/k22-24/k25-27) および K2739/K2740 の記述と全件一致 (k=14/15/16 は famatlas に行が存在しないため宇宙計数は本測定が初出・atlas 交叉検証なし)。方法: achieved 集合を C(4k+2,5) 完全列挙 (BigInt) で窓端 spot から再構築 (k=23 は全 83 spot・k=22/24/25 は各窓の first/last 2 spot で窓内不変を検証 + 全 spot 出版計数 (alwaysBelow/conditionalCount/neverBelowAchieved) との交叉検証で全 spot 集合一致を制約・**k=21/k=20/k=19/k=18/k=17/k=16/k=15/k=14 は first/last 2 spot 直接検証 + K2730/K2727/K2726/K2725/K2724/K2723/K2722/K2721 出版分割リスト (alwaysBelow/neverBelowAchieved/conditionalCandidates) との集合完全一致 (877/795/717/643/573/507/445/387 形式全リスト比較)** )・宇宙 below 分類は出版済み prescan26/28/30/32/34/36/38/40/42/48/50.json の全 spot リストで独立再計算。+21 (2·'1') が両窓とも未達成で gap に常在する機構は未解明 (follow-up)"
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
  note: 結果 12 (両窓 achieved 集合の 7↔7 交換・k=23 初測定) の直接拡張。k=22/24/25 を追加測定し交換 14 形式のパラメトリック族 (4 点一致) を確立し、さらに k=21・k=20・k=19・k=18・k=17・k=16・k=15・k=14 (1920z) を下向き out-of-sample として追加し 12 点一致に拡張。K2738 の「k=21/22/24/25 の交換サイズは未測定」を全て解消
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
  target: K2735
  note: k=22 (s42-prescan kit) の spot リスト・出版計数を本項の k=22 測定の入力として使用。交叉検証 (neverAchieved 424/433・condAchieved 9/6) 全件一致
- type: related
  target: K2730
  note: k=21 (s40-prescan kit) の spot リスト (prescan40.json perSpot 84 spot)・出版 achieved 分割リスト (alwaysBelow/neverBelowAchieved/conditionalCandidates) を本項の k=21 測定の入力として使用。再構築 achieved 集合 (extractK.js EK=21・C(86,5) 完全列挙) が出版分割と集合完全一致 (877 形式)・交叉検証 (neverAchieved 389/397・condAchieved 7/5) 全件一致
- type: related
  target: K2721
  note: k=14 (s26-prescan kit) の spot リスト (prescan26.json perSpot 84 spot)・出版 achieved 分割リスト (alwaysBelow/neverBelowAchieved/conditionalCandidates) を本項の k=14 測定の入力として使用。再構築 achieved 集合 (extractK.js EK=14・C(58,5) 完全列挙) が出版分割と集合完全一致 (387 形式)・交叉検証 (neverAchieved 178/187・condAchieved 7/4) 全件一致
- type: related
  target: K2722
  note: k=15 (s28-prescan kit) の spot リスト (prescan28.json perSpot 80 spot)・出版 achieved 分割リスト (alwaysBelow/neverBelowAchieved/conditionalCandidates) を本項の k=15 測定の入力として使用。再構築 achieved 集合 (extractK.js EK=15・C(62,5) 完全列挙) が出版分割と集合完全一致 (445 形式)・交叉検証 (neverAchieved 203/214・condAchieved 10/3) 全件一致
- type: related
  target: K2723
  note: k=16 (s30-prescan kit) の spot リスト (prescan30.json perSpot 81 spot・訂正ラベル版)・出版 achieved 分割リスト (alwaysBelow/neverBelowAchieved/conditionalCandidates) を本項の k=16 測定の入力として使用。再構築 achieved 集合 (extractK.js EK=16・C(66,5) 完全列挙) が出版分割と集合完全一致 (507 形式)・交叉検証 (neverAchieved 232/240・condAchieved 6/3) 全件一致。なお prescan30.json の boxq0 ラベル誤記は 1920z に開示・訂正済み (計算は正しい QG pin を使用・本測定への影響なし)
- type: related
  target: K2724
  note: k=17 (s32-prescan kit) の spot リスト (prescan32.json perSpot 86 spot)・出版 achieved 分割リスト (alwaysBelow/neverBelowAchieved/conditionalCandidates) を本項の k=17 測定の入力として使用。再構築 achieved 集合 (extractK.js EK=17・C(70,5) 完全列挙) が出版分割と集合完全一致 (573 形式)・交叉検証 (neverAchieved 260/266・condAchieved 4/4) 全件一致。なお prescan32.json の boxq0 ラベル誤記は 1920z に開示・訂正済み (計算は正しい QG pin を使用・本測定への影響なし)
- type: related
  target: K2725
  note: k=18 (s34-prescan kit) の spot リスト (prescan34.json perSpot 87 spot)・出版 achieved 分割リスト (alwaysBelow/neverBelowAchieved/conditionalCandidates) を本項の k=18 測定の入力として使用。再構築 achieved 集合 (extractK.js EK=18・C(74,5) 完全列挙) が出版分割と集合完全一致 (643 形式)・交叉検証 (neverAchieved 287/293・condAchieved 4/8) 全件一致
- type: related
  target: K2726
  note: k=19 (s36-prescan kit) の spot リスト (prescan36.json perSpot 81 spot)・出版 achieved 分割リスト (alwaysBelow/neverBelowAchieved/conditionalCandidates) を本項の k=19 測定の入力として使用。再構築 achieved 集合 (extractK.js EK=19・C(78,5) 完全列挙) が出版分割と集合完全一致 (717 形式)・交叉検証 (neverAchieved 317/327・condAchieved 8/7) 全件一致
- type: related
  target: K2727
  note: k=20 (s38-prescan kit) の spot リスト (prescan38.json perSpot 80 spot)・出版 achieved 分割リスト (alwaysBelow/neverBelowAchieved/conditionalCandidates) を本項の k=20 測定の入力として使用。再構築 achieved 集合 (extractK.js EK=20・C(82,5) 完全列挙) が出版分割と集合完全一致 (795 形式)・交叉検証 (neverAchieved 354/365・condAchieved 10/5) 全件一致
- type: related
  target: K2728
  note: 本項の宇宙レベル計数 (neverUniverse・condUniverse) が atlas k=17/18/19/20/21/22/24/25 行 (famatlas-k22-24.json・famatlas-k25-27.json・K2739/K2740 経由の記載) と全件一致 — atlas の atom レベル分類と本項の BigInt 全 spot 再計算の相互検証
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
  note: k=24 の gap 形式 + 交換の測定 (同構成・K2739 追記の「同型 3 形式」特定とパラメトリック予測の事前宣言込み)。extractK.js の K デフォルト (24) に依存 (k=24 では意図どおり・追記の EK 開示参照)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms22x.js
  role: verification-script
  note: k=22 の gap 形式 + 交換の測定 (同構成・EK 環境変数で K=22 を明示指定)。k=22 の 14 交換形式・gap 形式は k=23/24/25 からのパラメトリック予測として定数宣言後に実行し全て的中
- path: research/experiments/achieved-exchange-1820z-20261220/k22-spots.json
  role: support-data
  note: k=22 両窓の全既約有理 spot リスト (出版済み prescan42.json (K2735 kit) から抽出・77 spot)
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
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms22x.json
  role: verification-output
  note: k=22 の測定結果 (allOK true・パラメトリック予測全件的中・交換 956+7+7・atlas k=22 行計数一致)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms21x.js
  role: verification-script
  note: k=21 の gap 形式 + 交換の測定 (1920z・EK=21 明示・spot リストは prescan40.json perSpot から直接読み込み)。k=21 の 14 交換形式・gap 形式は 5 点族からの下向き out-of-sample 予測として定数宣言後に実行し全て的中
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms21x.json
  role: verification-output
  note: k=21 の測定結果 (allOK true・下向き out-of-sample 予測全件的中・交換 870+7+7・atlas k=21 行計数一致)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms20x.js
  role: verification-script
  note: k=20 の gap 形式 + 交換の測定 (1920z・EK=20 明示・spot リストは prescan38.json perSpot から直接読み込み)。k=20 の 14 交換形式・gap 形式は 6 点族の添字規約から 2 つ目の下向き out-of-sample 予測として定数宣言後に実行し全て的中
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms20x.json
  role: verification-output
  note: k=20 の測定結果 (allOK true・下向き out-of-sample 予測全件的中・交換 788+7+7・atlas k=20 行計数一致)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms19x.js
  role: verification-script
  note: k=19 の gap 形式 + 交換の測定 (1920z・EK=19 明示・spot リストは prescan36.json perSpot から直接読み込み)。k=19 の 14 交換形式・gap 形式は 7 点族の添字規約から 3 つ目の下向き out-of-sample 予測として定数宣言後に実行し全て的中
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms19x.json
  role: verification-output
  note: k=19 の測定結果 (allOK true・下向き out-of-sample 予測全件的中・交換 710+7+7・atlas k=19 行計数一致)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms18x.js
  role: verification-script
  note: k=18 の gap 形式 + 交換の測定 (1920z・EK=18 明示・spot リストは prescan34.json perSpot から直接読み込み)。k=18 の 14 交換形式・gap 形式は 8 点族の添字規約から 4 つ目の下向き out-of-sample 予測として定数宣言後に実行し全て的中
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms18x.json
  role: verification-output
  note: k=18 の測定結果 (allOK true・下向き out-of-sample 予測全件的中・交換 636+7+7・atlas k=18 行計数一致)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms17x.js
  role: verification-script
  note: k=17 の gap 形式 + 交換の測定 (1920z・EK=17 明示・spot リストは prescan32.json perSpot から直接読み込み)。k=17 の 14 交換形式・gap 形式は 9 点族の添字規約から 5 つ目の下向き out-of-sample 予測として定数宣言後に実行し全て的中
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms17x.json
  role: verification-output
  note: k=17 の測定結果 (allOK true・下向き out-of-sample 予測全件的中・交換 566+7+7・atlas k=17 行計数一致)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms14x.js
  role: verification-script
  note: k=14 の gap 形式 + 交換の測定 (1920z・EK=14 明示・spot リストは prescan26.json perSpot から直接読み込み)。k=14 の 14 交換形式・gap 形式は 12 点族の添字規約から 8 つ目の下向き out-of-sample 予測として定数宣言後に実行し全て的中
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms14x.json
  role: verification-output
  note: k=14 の測定結果 (allOK true・下向き out-of-sample 予測全件的中・交換 380+7+7・宇宙計数は本測定が初出で atlas k=14 行なし)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms15x.js
  role: verification-script
  note: k=15 の gap 形式 + 交換の測定 (1920z・EK=15 明示・spot リストは prescan28.json perSpot から直接読み込み)。k=15 の 14 交換形式・gap 形式は 11 点族の添字規約から 7 つ目の下向き out-of-sample 予測として定数宣言後に実行し全て的中
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms15x.json
  role: verification-output
  note: k=15 の測定結果 (allOK true・下向き out-of-sample 予測全件的中・交換 438+7+7・宇宙計数は本測定が初出で atlas k=15 行なし)
- path: research/experiments/achieved-exchange-1820z-20261220/gapforms16x.js
  role: verification-script
  note: k=16 の gap 形式 + 交換の測定 (1920z・EK=16 明示・spot リストは prescan30.json perSpot から直接読み込み)。k=16 の 14 交換形式・gap 形式は 10 点族の添字規約から 6 つ目の下向き out-of-sample 予測として定数宣言後に実行し全て的中
- path: research/experiments/achieved-exchange-1820z-20261220/outputs/gapforms16x.json
  role: verification-output
  note: k=16 の測定結果 (allOK true・下向き out-of-sample 予測全件的中・交換 500+7+7・宇宙計数は本測定が初出で atlas k=16 行なし)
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

# 有限計算 ACHIEVED-EXCHANGE (両窓 achieved 形式集合の窓間交換と未達成 gap 形式の k=14..25 12 点測定) [COMPUTED]

## 主張の範囲

k = 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 の 12 点における**有限計算** ([COMPUTED])。
交換 14 形式・gap 形式のパラメトリック族の全称化は
**[CONJECTURED]** (12 点一致・うち k=21/20/19/18/17/16/15/14 は下向き out-of-sample で
全予測的中・k ≤ 13 と k ≥ 26 は未測定)。
11×11 空盤への言及なし。

## 設定

- 各 k の盤面 model_points(k,A,B) (4k+2 点) の C(4k+2,5) 完全列挙
  (BigInt) で spot ごとの達成 box5 値集合を計算し、
  有限形式宇宙 ((4k+1) 原子・単原子 {±1,±2} + pair 4 系) で
  達成形式集合を同定 (k=14: 1740 形式 (29 原子宇宙)・k=15: 1984 形式 (31 原子宇宙)・k=16: 2244 形式 (33 原子宇宙)・k=17: 2520 形式 (35 原子宇宙)・k=18: 2812 (37 原子)・
  k=19: 3120 (39 原子)・k=20: 3444 (41 原子)・k=21: 3784・k=22: 4140・
  k=23: 4512・k=24: 4900・k=25: 5304)。
- 達成形式集合は**各窓内で全 spot 不変** (k=23 は全 83 spot で直接検証・
  k=22/24/25 は各窓の first/last spot (2/窓) で検証 + 出版済み全 spot
  計数 (alwaysBelow・conditionalCount・neverBelowAchieved) との
  交叉検証で全 spot の集合一致を制約・k=21/20/19/18/17/16/15/14 は first/last spot 直接検証 +
  K2730/K2727/K2726/K2725/K2724/K2723/K2722/K2721 出版分割リストとの**集合完全一致**
  (877/795/717/643/573/507/445/387 形式の全リスト比較))。
- 宇宙レベル below 分類 (never/conditional/always) は出版済み
  prescan26/28/30/32/34/36/38/40/42/48/50.json の**全 spot リスト**で BigInt 独立再計算
  (atlas (K2728) とは独立)。
- box_q0 pin (K2685): ep− = +g2+g_{2K}・ep+ = +f_{2K}+g_{2K}。

## 結果

1. **両窓 achieved 集合の 7↔7 交換 (12 点)**: 達成 2k²−5 形式のうち
   2k²−12 形式は両窓共通・7 形式ずつが窓固有 (k=14: 380+7+7・k=15: 438+7+7・k=16: 500+7+7・k=17: 566+7+7・
   k=18: 636+7+7・k=19: 710+7+7・
   k=20: 788+7+7・k=21: 870+7+7・
   k=22: 956+7+7・k=23: 1046+7+7・k=24: 1140+7+7・k=25: 1238+7+7)。
2. **交換 14 形式のパラメトリック族 (12 点一致・168/168)**:
   | # | ep− のみ | ep+ のみ | 備考 |
   |---|---|---|---|
   | 1 | +2g_{2K−2} | +2f_{2K−2} | K2736 単原子則メンバ (ep− G / ep+ F) |
   | 2 | +f_{2K−4}+g_{2K−4} | +f_{2K−4}+f_{2K} | |
   | 3 | +g_{2K−4}+g_{2K} | +f_{2K}+g_{2K} | ep+ pin が ep+ のみ達成 |
   | 4 | −f_{2K−10}+g_{2K} | +f_{2K}−g_{2K} | |
   | 5 | −f_{2K−6}+g_{2K−2} | +g_{2K−4}−g_{2K} | ep+ MIN-FAMILY 形式 |
   | 6 | −f_{2K−4}+f_{2K} | −f_{2K−10}+f_{2K−4} | ep− MIN-FAMILY 形式 |
   | 7 | −f_{2K−4}+g_{2K−4} | −f_{2K−6}+f_{2K−2} | |
   (行は k=14..25 の実測リストを添字規約で整理したもの。
   実測: k=23 ep− {+2g44, +f42+g42, +g42+g46, −f36+g46, −f40+g44,
   −f42+f46, −f42+g42}・ep+ {+2f44, +f42+f46, +f46+g46, +f46−g46,
   +g42−g46, −f36+f42, −f40+f44} ほか k=24/25 は +2/+4 シフトで
   全 14 形式一致。)
3. **未達成 gap 形式 (12 点一致)**:
   - ep− sometimes-below 未達成 = {+2f_{2K−2}, +21, +f_{2K−2}+g_{2K−2}}
     (below 数 k=14: 36/24/24・k=15: 33/21/21・k=16: 36/25/25・k=17: 36/25/25・k=18: 40/30/30・k=19: 33/28/28・
     k=20: 37/29/29・k=21: 36/31/31・k=22: 31/24/24・k=23: 41/32/32・
     k=24: 38/32/32・k=25: 38/31/32)。
   - ep− never-below 未達成 = **空集合** (12 点とも neverUniverse =
     neverAchieved・never-below 宇宙形式はすべて達成)。
   - ep+ never-below 未達成 = {+21, +f_{2K−4}+g_{2K−4},
     +f_{2K−2}+g_{2K−2}}。
   - ep+ sometimes-below 未達成: k=14 = {+2g26 30/40}・k=15 = {+2g28 30/40}・k=16 = {+2g30 31/39}・k=17 = {+2g32 36/44}・k=18 = {+2g34 33/41}・k=19 = {+2g36 33/42}・k=20 = {+2g38 31/39}・k=21 = {+2g40 35/43}・k=22 =
     {+2g42 35/42}・k=23 = 空 (+2g44 は 41/41 spot で pin 未満の
     always-below 未達成)・k=24 = {+2g46 29/35}・k=25 = {+2g48 36/41} —
     **k=23 が k=14..25 で唯一の不在点** (+2g_{2K−2} の ep+ below
     状態の k 依存)。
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
6. **k=14 (K2721 kit・1920z 追加点・8 つ目の下向き out-of-sample)**:
   12 点族の添字規約 (2K=28) から事前宣言した 14 交換形式・gap 形式が
   すべて的中 (ep− のみ {+2g26, +f24+g24, +g24+g28, −f18+g28,
   −f22+g26, −f24+f28, −f24+g24}・ep+ のみ {+2f26, +f24+f28,
   +f28+g28, +f28−g28, +g24−g28, −f18+f24, −f22+f26}・gap は
   ep− sometimes {+2f26 36/44, +21 24/44, +f26+g26 24/44}・ep+ never
   {+21, +f24+g24, +f26+g26}・ep+ sometimes {+2g26 30/40})。
   achieved 集合 (extractK.js EK=14・C(58,5) = 4,187,606 完全列挙・
   各窓 first/last 計 4 spot) は K2721 出版分割と**集合完全一致**
   (387 形式)。宇宙計数 (neverUniverse 178/190・condUniverse 10/5・
   alwaysUniverse 1552/1545) は**本測定が初出** (famatlas は k=17 以上
   のみで k=14 行が存在せず atlas 交叉検証なし・開示)。
7. **k=15 (K2722 kit・1920z 追加点・7 つ目の下向き out-of-sample)**:
   11 点族の添字規約 (2K=30) から事前宣言した 14 交換形式・gap 形式が
   すべて的中 (ep− のみ {+2g28, +f26+g26, +g26+g30, −f20+g30,
   −f24+g28, −f26+f30, −f26+g26}・ep+ のみ {+2f28, +f26+f30,
   +f30+g30, +f30−g30, +g26−g30, −f20+f26, −f24+f28}・gap は
   ep− sometimes {+2f28 33/40, +21 21/40, +f28+g28 21/40}・ep+ never
   {+21, +f26+g26, +f28+g28}・ep+ sometimes {+2g28 30/40})。
   achieved 集合 (extractK.js EK=15・C(62,5) = 6,471,002 完全列挙・
   各窓 first/last 計 4 spot) は K2722 出版分割と**集合完全一致**
   (445 形式)。宇宙計数 (neverUniverse 203/217・condUniverse 13/4・
   alwaysUniverse 1768/1763) は**本測定が初出** (famatlas は k=17 以上
   のみで k=15 行が存在せず atlas 交叉検証なし・開示)。
8. **k=16 (K2723 kit・1920z 追加点・6 つ目の下向き out-of-sample)**:
   10 点族の添字規約 (2K=32) から事前宣言した 14 交換形式・gap 形式が
   すべて的中 (ep− のみ {+2g30, +f28+g28, +g28+g32, −f22+g32,
   −f26+g30, −f28+f32, −f28+g28}・ep+ のみ {+2f30, +f28+f32,
   +f32+g32, +f32−g32, +g28−g32, −f22+f28, −f26+f30}・gap は
   ep− sometimes {+2f30 36/42, +21 25/42, +f30+g30 25/42}・ep+ never
   {+21, +f28+g28, +f30+g30}・ep+ sometimes {+2g30 31/39})。
   achieved 集合 (extractK.js EK=16・C(66,5) = 8,936,928 完全列挙・
   各窓 first/last 計 4 spot) は K2723 出版分割と**集合完全一致**
   (507 形式)。宇宙計数 (neverUniverse 232/243・condUniverse 9/4・
   alwaysUniverse 2003/1997) は**本測定が初出** (famatlas は k=17 以上
   のみで k=16 行が存在せず atlas 交叉検証なし・開示)。
9. **k=17 (K2724 kit・1920z 追加点・5 つ目の下向き out-of-sample)**:
   9 点族の添字規約 (2K=34) から事前宣言した 14 交換形式・gap 形式が
   すべて的中 (ep− のみ {+2g32, +f30+g30, +g30+g34, −f24+g34,
   −f28+g32, −f30+f34, −f30+g30}・ep+ のみ {+2f32, +f30+f34,
   +f34+g34, +f34−g34, +g30−g34, −f24+f30, −f28+f32}・gap は
   ep− sometimes {+2f32 36/42, +21 25/42, +f32+g32 25/42}・ep+ never
   {+21, +f30+g30, +f32+g32}・ep+ sometimes {+2g32 36/44})。
   achieved 集合 (extractK.js EK=17・C(70,5) = 12,103,014 完全列挙・
   各窓 first/last 計 4 spot) は K2724 出版分割と**集合完全一致**
   (573 形式)。宇宙計数 (neverUniverse 260/269・condUniverse 7/5・
   alwaysUniverse 2253/2246) は atlas k=17 行 (famatlas-k17-21.json)
   と全件一致。
10. **k=18 (K2725 kit・1920z 追加点・4 つ目の下向き out-of-sample)**:
   8 点族の添字規約 (2K=36) から事前宣言した 14 交換形式・gap 形式が
   すべて的中 (ep− のみ {+2g34, +f32+g32, +g32+g36, −f26+g36,
   −f30+g34, −f32+f36, −f32+g32}・ep+ のみ {+2f34, +f32+f36,
   +f36+g36, +f36−g36, +g32−g36, −f26+f32, −f30+f34}・gap は
   ep− sometimes {+2f34 40/46, +21 30/46, +f34+g34 30/46}・ep+ never
   {+21, +f32+g32, +f34+g34}・ep+ sometimes {+2g34 33/41})。
   achieved 集合 (extractK.js EK=18・C(74,5) = 16,108,764 完全列挙・
   各窓 first/last 計 4 spot) は K2725 出版分割と**集合完全一致**
   (643 形式)。宇宙計数 (neverUniverse 287/296・condUniverse 7/9・
   alwaysUniverse 2518/2507) は atlas k=18 行 (famatlas-k17-21.json)
   と全件一致。
11. **k=19 (K2726 kit・1920z 追加点・3 つ目の下向き out-of-sample)**:
   7 点族の添字規約 (2K=38) から事前宣言した 14 交換形式・gap 形式が
   すべて的中 (ep− のみ {+2g36, +f34+g34, +g34+g38, −f28+g38,
   −f32+g36, −f34+f38, −f34+g34}・ep+ のみ {+2f36, +f34+f38,
   +f38+g38, +f38−g38, +g34−g38, −f28+f34, −f32+f36}・gap は
   ep− sometimes {+2f36 33/39, +21 28/39, +f36+g36 28/39}・ep+ never
   {+21, +f34+g34, +f36+g36}・ep+ sometimes {+2g36 33/42})。
   achieved 集合 (extractK.js EK=19・C(78,5) = 21,111,090 完全列挙・
   各窓 first/last 計 4 spot) は K2726 出版分割と**集合完全一致**
   (717 形式)。宇宙計数 (neverUniverse 317/330・condUniverse 11/8・
   alwaysUniverse 2792/2782) は atlas k=19 行 (famatlas-k17-21.json)
   と全件一致。
12. **k=20 (K2727 kit・1920z 追加点・2 つ目の下向き out-of-sample)**:
   6 点族の添字規約 (2K=40) から事前宣言した 14 交換形式・gap 形式が
   すべて的中 (ep− のみ {+2g38, +f36+g36, +g36+g40, −f30+g40,
   −f34+g38, −f36+f40, −f36+g36}・ep+ のみ {+2f38, +f36+f40,
   +f40+g40, +f40−g40, +g36−g40, −f30+f36, −f34+f38}・gap は
   ep− sometimes {+2f38 37/41, +21 29/41, +f38+g38 29/41}・ep+ never
   {+21, +f36+g36, +f38+g38}・ep+ sometimes {+2g38 31/39})。
   achieved 集合 (extractK.js EK=20・C(82,5) = 27,285,336 完全列挙・
   各窓 first/last 計 4 spot) は K2727 出版分割と**集合完全一致**
   (795 形式)。宇宙計数 (neverUniverse 354/368・condUniverse 13/6・
   alwaysUniverse 3077/3070) は atlas k=20 行 (famatlas-k17-21.json)
   と全件一致。
13. **k=21 (K2730 kit・1920z 追加点・下向き out-of-sample)**:
   5 点族の添字規約 (2K=42) から事前宣言した 14 交換形式・gap 形式が
   すべて的中 (ep− のみ {+2g40, +f38+g38, +g38+g42, −f32+g42,
   −f36+g40, −f38+f42, −f38+g38}・ep+ のみ {+2f40, +f38+f42,
   +f42+g42, +f42−g42, +g38−g42, −f32+f38, −f36+f40}・gap は
   ep− sometimes {+2f40 36/41, +21 31/41, +f40+g40 31/41}・ep+ never
   {+21, +f38+g38, +f40+g40}・ep+ sometimes {+2g40 35/43})。
   achieved 集合 (extractK.js EK=21・C(86,5) = 34,826,302 完全列挙・
   各窓 first/last 計 4 spot) は K2730 出版分割と**集合完全一致**
   (877 形式)。宇宙計数 (neverUniverse 389/400・condUniverse 10/6・
   alwaysUniverse 3385/3378) は atlas k=21 行 (famatlas-k17-21.json)
   と全件一致。
14. **k=22 (K2735 kit・追加点)**: 交換 7↔7・14 形式すべて予測どおり
   (ep− のみ {+2g42, +f40+g40, +g40+g44, −f34+g44, −f38+g42,
   −f40+f44, −f40+g40}・ep+ のみ {+2f42, +f40+f44, +f44+g44,
   +f44−g44, +g40−g44, −f34+f40, −f38+f42})・gap も
   ep− sometimes {+2f42 31/35, +21 24/35, +f42+g42 24/35}・
   ep+ never {+21, +f40+g40, +f42+g42}・ep+ sometimes {+2g42 35/42}
   で族どおり。宇宙計数 (neverUniverse 424/436・condUniverse 12/7)
   は atlas k=22 行 (famatlas-k22-24.json) と全件一致。
15. **+21 (2·'1' 原子) の特異性**: 12 点とも両窓で未達成かつ
   ep− では sometimes-below・ep+ では never-below。gap 両窓に常在
   する唯一の形式。機構は未解明 (follow-up)。

## 実行方法・検証

kit README (research/experiments/achieved-exchange-1820z-20261220/)
参照。k=23 の測定は s44 kit の gapforms44.js (全 83 spot の achieved
不変を直接検証・outputs/gapforms44.json)。k=22/24/25 は
extract25.js/extractK.js (spot 1 個の C(4k+2,5) 完全列挙・k=25 は
83,291,018 subset・k=24 は 67,910,864・k=22 は 43,949,268) +
gapforms22x/24x/25x.js (出版 spot リスト全 spot の宇宙 below 分類
再計算 + 期待値交叉チェック allOK true)。k=21 は gapforms21x.js
(EK=21・spot リストは prescan40.json perSpot から直接読み込み・
2 回実行で byte 一致)・k=20 は gapforms20x.js (EK=20・spot リストは
prescan38.json perSpot から直接読み込み・2 回実行で byte 一致)・
k=19 は gapforms19x.js (EK=19・spot リストは prescan36.json perSpot
から直接読み込み・2 回実行で byte 一致)・k=18 は gapforms18x.js
(EK=18・spot リストは prescan34.json perSpot から直接読み込み・
2 回実行で byte 一致)・k=14 は gapforms14x.js (EK=14・spot リストは
prescan26.json perSpot から直接読み込み・2 回実行で byte 一致)・
k=15 は gapforms15x.js (EK=15・spot リストは
prescan28.json perSpot から直接読み込み・2 回実行で byte 一致)・
k=16 は gapforms16x.js (EK=16・spot リストは
prescan30.json perSpot から直接読み込み・2 回実行で byte 一致)・
k=17 は gapforms17x.js (EK=17・spot リストは
prescan32.json perSpot から直接読み込み・2 回実行で byte 一致)。

## エピステミック状態

[COMPUTED] (k=14..25 有限)。交換族・gap 形式族の全称化は
[CONJECTURED] (12 点パラメトリック一致・うち k=21/20/19/18/17/16/15/14 は下向き
out-of-sample で全予測的中・k ≤ 13 と k ≥ 26 は未測定)。K2736 単原子則が交換の
非空性を全称的に強制する点は定理帰結。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。

## 追記 (2026-12-20・同セッション第 2 版・k=22 追加点と実行開示)

初版 (k=23/24/25 3 点) の出版後、同セッションで k=22 (K2735 kit)
を追加測定し 4 点目として本項を更新した (交換 7↔7・14 形式・gap
形式すべてパラメトリック予測どおり・atlas k=22 行 (famatlas-k22-24.json)
計数一致・ep+ sometimes {+2g42 35/42} で k=23 が k=22..25 で唯一の
不在点と確定)。

**実行開示 (EK バグ)**: k=22 の初回実行で gapforms22x.js が
extractK.js を呼ぶ際に K パラメータ (EK 環境変数) を渡さず、
extractK.js のデフォルト K=24 で achieved 集合が計算されていた
(交換が 13↔13・共通 1134 というありえない出力で即座に検出)。
EK=22 を明示指定して再実行し正しい結果 (7↔7・共通 956) を得た。
誤った初回出力は出版していない。gapforms24x.js はデフォルト K=24
が意図どおりのため結果に影響なし (kit README に開示)。

## 追記 2 (2026-12-20 1920z セッション・第 3 版・k=21 下向き out-of-sample)

第 2 版 (k=22..25 4 点) の出版後、別セッション (1920z) で k=21
(K2730 kit) を追加測定し 5 点目として本項を更新した。k=21 は
**測定済み範囲 (k=22..25) の下側の out-of-sample** であり、5 点族
の添字規約から 14 交換形式・gap 形式を事前宣言して実行した結果
すべて的中 (交換 870+7+7・gap 7 形式すべて予測どおり・atlas k=21 行
(famatlas-k17-21.json) 宇宙計数全件一致・achieved 集合は K2730 出版
分割と集合完全一致)。k=21 の ep+ sometimes {+2g40 35/43} の存在により
**k=23 は k=21..25 全範囲で唯一の +2g_{2K−2} 不在点**と確定。
実行環境のリセット (sandbox 停止) が発生したが、k=21 測定は全て
リセット後の再取得ファイル (GitHub 出版版・sha256 検証済み kit) から
実行しており結果への影響なし。EK=21 は全呼び出しで明示 (初回から
全予測的中・EK バグの再発なし)。

## 追記 3 (2026-12-20 1920z セッション続行・第 4 版・k=20 2 つ目の下向き out-of-sample)

第 3 版 (k=21..25 5 点) の出版後、同 1920z セッションの続行で k=20
(K2727 kit) を追加測定し 6 点目として本項を更新した。k=20 も
**測定済み範囲 (k=21..25) の下側の out-of-sample** であり、6 点族の
添字規約 (2K=40・2K−2=38・2K−4=36・2K−6=34・2K−10=30) から
14 交換形式・gap 形式を事前宣言して実行した結果すべて的中
(交換 788+7+7・gap 7 形式すべて予測どおり・atlas k=20 行
(famatlas-k17-21.json) 宇宙計数全件一致・achieved 集合は K2727 出版
分割と集合完全一致 (795 形式))。k=20 の ep+ sometimes {+2g38 31/39}
の存在により **k=23 は k=20..25 全範囲で唯一の +2g_{2K−2} 不在点**
が確定したまま変わらず。EK=20 は全呼び出しで明示 (EK バグなし・
2 回実行で byte 一致)。6 点とも ep− never-below 未達成は空集合・
+21 は両窓 gap 常在 (結果 9)。

## 追記 4 (2026-12-20 1920z セッション続行・第 5 版・k=19 3 つ目の下向き out-of-sample)

第 4 版 (k=20..25 6 点) の出版後、同 1920z セッションの続行で k=19
(K2726 kit) を追加測定し 7 点目として本項を更新した。k=19 も
**測定済み範囲 (k=20..25) の下側の out-of-sample** であり、7 点族の
添字規約 (2K=38・2K−2=36・2K−4=34・2K−6=32・2K−10=28) から
14 交換形式・gap 形式を事前宣言して実行した結果すべて的中
(交換 710+7+7・gap 7 形式すべて予測どおり・atlas k=19 行
(famatlas-k17-21.json) 宇宙計数全件一致・achieved 集合は K2726 出版
分割と集合完全一致 (717 形式))。**2K−10 = 28 系 (最小添字族) まで
7 点連続で下向き外挿が的中**。k=23 は k=19..25 全範囲で唯一の
+2g_{2K−2} 不在点のまま。EK=19 は全呼び出しで明示 (バグなし・
2 回実行で byte 一致)。7 点とも ep− never-below 未達成は空集合・
+21 は両窓 gap 常在 (結果 10)。
なお第 4 版の kit README では結果 7 (k=20) ブロックの挿入が編集上
置換漏れしていた (測定・検証は完了しており結果への影響なし・
第 5 版 kit README で結果 7/8 として補記し開示)。

## 追記 5 (2026-12-20 1920z セッション続行・第 6 版・k=18 4 つ目の下向き out-of-sample)

第 5 版 (k=19..25 7 点) の出版後、同 1920z セッションの続行で k=18
(K2725 kit) を追加測定し 8 点目として本項を更新した。k=18 も
**測定済み範囲 (k=19..25) の下側の out-of-sample** であり、8 点族の
添字規約 (2K=36・2K−2=34・2K−4=32・2K−6=30・2K−10=26) から
14 交換形式・gap 形式を事前宣言して実行した結果すべて的中
(交換 636+7+7・gap 7 形式すべて予測どおり・atlas k=18 行
(famatlas-k17-21.json) 宇宙計数全件一致・achieved 集合は K2725 出版
分割と集合完全一致 (643 形式))。**2K−10 = 26 系まで 8 点連続で
下向き外挿が的中**。k=23 は k=18..25 全範囲で唯一の +2g_{2K−2}
不在点のまま。EK=18 は全呼び出しで明示 (バグなし・2 回実行で
byte 一致)。8 点とも ep− never-below 未達成は空集合・+21 は両窓
gap 常在 (結果 11)。

## 追記 6 (2026-12-20 1920z セッション続行・第 7 版・k=17 5 つ目の下向き out-of-sample)

第 6 版 (k=18..25 8 点) の出版後、同 1920z セッションの続行で k=17
(K2724 kit) を追加測定し 9 点目として本項を更新した。k=17 も
**測定済み範囲 (k=18..25) の下側の out-of-sample** であり、9 点族の
添字規約 (2K=34・2K−2=32・2K−4=30・2K−6=28・2K−10=24) から
14 交換形式・gap 形式を事前宣言して実行した結果すべて的中
(交換 566+7+7・gap 7 形式すべて予測どおり・atlas k=17 行
(famatlas-k17-21.json) 宇宙計数全件一致・achieved 集合は K2724 出版
分割と集合完全一致 (573 形式))。**2K−10 = 24 系まで 9 点連続で
下向き外挿が的中**。k=23 は k=17..25 全範囲で唯一の +2g_{2K−2}
不在点のまま (+2g32 は k=17 で存在・36/44)。EK=17 は全呼び出しで
明示 (バグなし・2 回実行で byte 一致)。9 点とも ep− never-below
未達成は空集合・+21 は両窓 gap 常在 (結果 12)。なお測定に先立ち
K2724 kit の prescan32.json boxq0 ラベル誤記 (+g2+g30/+f30+g30 →
+g2+g34/+f34+g34) を発見・開示・訂正した (計算は正しい QG pin を
使用していたため本測定への影響なし・全 86 spot 再実行で出版 JSON と
ラベル・elapsedMs 以外完全一致を確認)。

## 追記 7 (2026-12-20 1920z セッション続行・第 8 版・k=16 6 つ目の下向き out-of-sample)

第 7 版 (k=17..25 9 点) の出版後、同 1920z セッションの続行で k=16
(K2723 kit) を追加測定し 10 点目として本項を更新した。k=16 も
**測定済み範囲 (k=17..25) の下側の out-of-sample** であり、10 点族の
添字規約 (2K=32・2K−2=30・2K−4=28・2K−6=26・2K−10=22) から
14 交換形式・gap 形式を事前宣言して実行した結果すべて的中
(交換 500+7+7・gap 7 形式すべて予測どおり・achieved 集合は K2723 出版
分割と集合完全一致 (507 形式))。**2K−10 = 22 系まで 10 点連続で
下向き外挿が的中**。k=23 は k=16..25 全範囲で唯一の +2g_{2K−2}
不在点のまま (+2g30 は k=16 で存在・31/39)。EK=16 は全呼び出しで
明示 (バグなし・2 回実行で byte 一致)。10 点とも ep− never-below
未達成は空集合・+21 は両窓 gap 常在 (結果 13)。
**k=16 の宇宙計数 (neverUniverse 232/243・condUniverse 9/4・
alwaysUniverse 2003/1997) は本測定が初出**である (famatlas は
k=17 以上のみで k=16 行が存在しないため atlas 交叉検証なし・
achieved 分割との集合完全一致が主検証・開示)。なお測定に先立ち
K2723 kit の prescan30.json boxq0 ラベル誤記 (+g2+g30/+f30+g30 →
+g2+g32/+f32+g32) を発見・開示・訂正した (計算は正しい QG pin を
使用していたため本測定への影響なし・全 81 spot 再実行で出版 JSON と
ラベル・elapsedMs 以外完全一致を確認・s32 (K2724) と同種の誤記で
s30 側が起源)。

## 追記 8 (2026-12-20 1920z セッション続行・第 9 版・k=15 7 つ目の下向き out-of-sample)

第 8 版 (k=16..25 10 点) の出版後、同 1920z セッションの続行で k=15
(K2722 kit) を追加測定し 11 点目として本項を更新した。k=15 も
**測定済み範囲 (k=16..25) の下側の out-of-sample** であり、11 点族の
添字規約 (2K=30・2K−2=28・2K−4=26・2K−6=24・2K−10=20) から
14 交換形式・gap 形式を事前宣言して実行した結果すべて的中
(交換 438+7+7・gap 7 形式すべて予測どおり・achieved 集合は K2722 出版
分割と集合完全一致 (445 形式))。**2K−10 = 20 系まで 11 点連続で
下向き外挿が的中**。k=23 は k=15..25 全範囲で唯一の +2g_{2K−2}
不在点のまま (+2g28 は k=15 で存在・30/40)。EK=15 は全呼び出しで
明示 (バグなし・2 回実行で byte 一致)。11 点とも ep− never-below
未達成は空集合・+21 は両窓 gap 常在 (結果 14)。
**k=15 の宇宙計数 (neverUniverse 203/217・condUniverse 13/4・
alwaysUniverse 1768/1763) は本測定が初出**である (famatlas は
k=17 以上のみで k=15 行が存在しないため atlas 交叉検証なし・
achieved 分割との集合完全一致が主検証・開示)。なお K2722 kit の
prescan28.json boxq0 ラベル (+g2+g30/+f30+g30) は k=15 では 2K=30 の
正しい QG pin であり誤記なし (s30/s32 kit のラベル誤記は k=16/17 で
2K=32/34 となる箇所の書き損じ・k=15 では該当しない)。

## 追記 9 (2026-12-20 1920z セッション続行・第 10 版・k=14 8 つ目の下向き out-of-sample)

第 9 版 (k=15..25 11 点) の出版後、同 1920z セッションの続行で k=14
(K2721 kit) を追加測定し 12 点目として本項を更新した。k=14 も
**測定済み範囲 (k=15..25) の下側の out-of-sample** であり、12 点族の
添字規約 (2K=28・2K−2=26・2K−4=24・2K−6=22・2K−10=18) から
14 交換形式・gap 形式を事前宣言して実行した結果すべて的中
(交換 380+7+7・gap 7 形式すべて予測どおり・achieved 集合は K2721 出版
分割と集合完全一致 (387 形式))。**2K−10 = 18 系まで 12 点連続で
下向き外挿が的中**。k=23 は k=14..25 全範囲で唯一の +2g_{2K−2}
不在点のまま (+2g26 は k=14 で存在・30/40)。EK=14 は全呼び出しで
明示 (バグなし・2 回実行で byte 一致)。12 点とも ep− never-below
未達成は空集合・+21 は両窓 gap 常在 (結果 15)。
**k=14 の宇宙計数 (neverUniverse 178/190・condUniverse 10/5・
alwaysUniverse 1552/1545) は本測定が初出**である (famatlas は
k=17 以上のみで k=14 行が存在しないため atlas 交叉検証なし・
achieved 分割との集合完全一致が主検証・開示)。なお K2721 kit の
prescan26.json boxq0 ラベル (+g2+g28/+f28+g28) は k=14 では 2K=28 の
正しい QG pin であり誤記なし。
