# achieved-exchange (両窓 achieved 形式集合の窓間交換 + 未達成 gap 形式・k=14/15/16/17/18/19/20/21/22/23/24/25)

fast lane s11, 2026-12-20 1820z セッションの追加分析 (K2738 出版後の
第 2 成果) + 1920z セッションの k=21 追加 (第 3 版)。K2738 結果 12
(k=23 の 7↔7 交換・初測定) を k=22/24/25 に拡張し (1820z)、さらに
k=21・k=20・k=19・k=18・k=17・k=16・k=15・k=14 を**下向き out-of-sample** として追加測定 (1920z)。交換 14 形式と
未達成 gap 形式が 12 点で添字パラメトリックに完全一致することを確立
(K2744)。

## 構成

- `extract25.js` / `extractK.js`: spot 1 個の C(4k+2,5) 完全列挙
  (BigInt・5 重ループは prescan44.js (K2738 kit) と同一ロジック) で
  達成 box5 値集合を計算し、有限形式宇宙で達成形式集合を同定。
  k=25 は C(102,5) = 83,291,018・k=24 は C(98,5) = 67,910,864・
  k=21 は C(86,5) = 34,826,302・k=20 は C(82,5) = 27,285,336・
  k=19 は C(78,5) = 21,111,090・k=18 は C(74,5) = 16,108,764・
  k=17 は C(70,5) = 12,103,014・k=16 は C(66,5) = 8,936,928・
  k=15 は C(62,5) = 6,471,002・k=14 は C(58,5) = 4,187,606。
- `gapforms25x.js` / `gapforms24x.js`: (1) 達成集合を extract で再構築
  (各窓 first/last spot・窓内不変の検証)・(2) 出版済み prescan50.json
  (K2740 kit) / prescan48.json (K2739 kit) の全 spot リストで宇宙レベル
  below 分類を BigInt 独立再計算・(3) gap 形式 (never-below /
  sometimes-below 未達成) と両窓 achieved 集合の交換を特定・
  (4) 期待値 (K2740 結果 10・K2739 追記・k=23/25 からのパラメトリック
  予測) との交叉チェック。
- `k25-spots.json` / `k24-spots.json` / `k22-spots.json`: 出版済み kit
  から抽出した全 spot リスト (83 / 77 / 77 spot)。k=22 は K2735 kit
  (s42 prescan) の prescan42.json から抽出。
- `gapforms22x.js`: k=22 版 (EK 環境変数で K を明示指定する。詳細は
  EK バグ開示セクション)。
- `gapforms21x.js` / `gapforms20x.js` / `gapforms19x.js` /
  `gapforms18x.js` / `gapforms17x.js` / `gapforms16x.js` / `gapforms15x.js` /
  `gapforms14x.js`: k=21/k=20/k=19/k=18/k=17/k=16/k=15/k=14 版 (1920z)。
  spot リストは出版済み prescan40.json (K2730 kit) / prescan38.json (K2727 kit) /
  prescan36.json (K2726 kit) / prescan34.json (K2725 kit) /
  prescan32.json (K2724 kit) / prescan30.json (K2723 kit・訂正ラベル版) /
  prescan28.json (K2722 kit) / prescan26.json (K2721 kit) の perSpot から
  直接読み込み (84 / 80 / 81 / 87 / 86 / 81 / 80 / 84 spot)。
  achieved 集合は extractK.js (EK=21/20/19/18/17/16/15/14) で各窓 first/last
  計 4 spot を新規全列挙して再構築。
- k=23 の測定は s44 kit (K2738) の `gapforms44.js`
  (全 83 spot で achieved 不変を直接検証・outputs/gapforms44.json)。

## 予測の事前宣言 (k=24・k=22・k=21・k=20・k=19・k=18・k=17・k=16・k=15・k=14・すべて測定前)

k=24 の gap 形式は k=23/25 の実測からのパラメトリック予測として
gapforms24x.js に定数として書き込んでから実行した (全て的中):

- ep− sometimes-below 未達成 = {+2f46, +21, +f46+g46}
- ep+ never-below 未達成 = {+21, +f44+g44, +f46+g46}
- ep+ sometimes-below 未達成 = {+2g46}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g46, +f44+g44, +g44+g48, −f38+g48,
  −f42+g46, −f44+f48, −f44+g44}・ep+ のみ {+2f46, +f44+f48,
  +f48+g48, +f48−g48, +g44−g48, −f38+f44, −f42+f46}

k=22 の gap 形式・交換 14 形式も 4 点パラメトリック族からの予測を
gapforms22x.js に定数として書き込んでから実行した (全て的中):

- ep− sometimes-below 未達成 = {+2f42, +21, +f42+g42}
- ep+ never-below 未達成 = {+21, +f40+g40, +f42+g42}
- ep+ sometimes-below 未達成 = {+2g42}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g42, +f40+g40, +g40+g44, −f34+g44,
  −f38+g42, −f40+f44, −f40+g40}・ep+ のみ {+2f42, +f40+f44,
  +f44+g44, +f44−g44, +g40−g44, −f34+f40, −f38+f42}

k=21 (1920z・**下向き out-of-sample**: k=21 < 測定済み範囲 k=22..25)
の予測は 5 点族の添字規約 (2K=42・2K−2=40・2K−4=38・2K−6=36・
2K−10=32) から gapforms21x.js に定数として書き込んでから実行した
(全て的中):

- ep− sometimes-below 未達成 = {+2f40, +21, +f40+g40}
- ep+ never-below 未達成 = {+21, +f38+g38, +f40+g40}
- ep+ sometimes-below 未達成 = {+2g40}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g40, +f38+g38, +g38+g42, −f32+g42,
  −f36+g40, −f38+f42, −f38+g38}・ep+ のみ {+2f40, +f38+f42,
  +f42+g42, +f42−g42, +g38−g42, −f32+f38, −f36+f40}

k=20 (同セッション続行・**2 つ目の下向き out-of-sample**)の予測も
6 点族の添字規約 (2K=40・2K−2=38・2K−4=36・2K−6=34・2K−10=30)
から gapforms20x.js に定数として書き込んでから実行した (全て的中):

- ep− sometimes-below 未達成 = {+2f38, +21, +f38+g38}
- ep+ never-below 未達成 = {+21, +f36+g36, +f38+g38}
- ep+ sometimes-below 未達成 = {+2g38}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g38, +f36+g36, +g36+g40, −f30+g40,
  −f34+g38, −f36+f40, −f36+g36}・ep+ のみ {+2f38, +f36+f40,
  +f40+g40, +f40−g40, +g36−g40, −f30+f36, −f34+f38}

k=19 (同セッション続行・**3 つ目の下向き out-of-sample**)の予測も
7 点族の添字規約 (2K=38・2K−2=36・2K−4=34・2K−6=32・2K−10=28)
から gapforms19x.js に定数として書き込んでから実行した (全て的中):

- ep− sometimes-below 未達成 = {+2f36, +21, +f36+g36}
- ep+ never-below 未達成 = {+21, +f34+g34, +f36+g36}
- ep+ sometimes-below 未達成 = {+2g36}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g36, +f34+g34, +g34+g38, −f28+g38,
  −f32+g36, −f34+f38, −f34+g34}・ep+ のみ {+2f36, +f34+f38,
  +f38+g38, +f38−g38, +g34−g38, −f28+f34, −f32+f36}

k=18 (同セッション続行・**4 つ目の下向き out-of-sample**)の予測も
8 点族の添字規約 (2K=36・2K−2=34・2K−4=32・2K−6=30・2K−10=26)
から gapforms18x.js に定数として書き込んでから実行した (全て的中):

- ep− sometimes-below 未達成 = {+2f34, +21, +f34+g34}
- ep+ never-below 未達成 = {+21, +f32+g32, +f34+g34}
- ep+ sometimes-below 未達成 = {+2g34}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g34, +f32+g32, +g32+g36, −f26+g36,
  −f30+g34, −f32+f36, −f32+g32}・ep+ のみ {+2f34, +f32+f36,
  +f36+g36, +f36−g36, +g32−g36, −f26+f32, −f30+f34}

k=17 (同セッション続行・**5 つ目の下向き out-of-sample**)の予測も
9 点族の添字規約 (2K=34・2K−2=32・2K−4=30・2K−6=28・2K−10=24)
から gapforms17x.js に定数として書き込んでから実行した (全て的中):

- ep− sometimes-below 未達成 = {+2f32, +21, +f32+g32}
- ep+ never-below 未達成 = {+21, +f30+g30, +f32+g32}
- ep+ sometimes-below 未達成 = {+2g32}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g32, +f30+g30, +g30+g34, −f24+g34,
  −f28+g32, −f30+f34, −f30+g30}・ep+ のみ {+2f32, +f30+f34,
  +f34+g34, +f34−g34, +g30−g34, −f24+f30, −f28+f32}

k=16 (同セッション続行・**6 つ目の下向き out-of-sample**)の予測も
10 点族の添字規約 (2K=32・2K−2=30・2K−4=28・2K−6=26・2K−10=22)
から gapforms16x.js に定数として書き込んでから実行した (全て的中):

- ep− sometimes-below 未達成 = {+2f30, +21, +f30+g30}
- ep+ never-below 未達成 = {+21, +f28+g28, +f30+g30}
- ep+ sometimes-below 未達成 = {+2g30}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g30, +f28+g28, +g28+g32, −f22+g32,
  −f26+g30, −f28+f32, −f28+g28}・ep+ のみ {+2f30, +f28+f32,
  +f32+g32, +f32−g32, +g28−g32, −f22+f28, −f26+f30}

k=15 (同セッション続行・**7 つ目の下向き out-of-sample**)の予測も
11 点族の添字規約 (2K=30・2K−2=28・2K−4=26・2K−6=24・2K−10=20)
から gapforms15x.js に定数として書き込んでから実行した (全て的中):

- ep− sometimes-below 未達成 = {+2f28, +21, +f28+g28}
- ep+ never-below 未達成 = {+21, +f26+g26, +f28+g28}
- ep+ sometimes-below 未達成 = {+2g28}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g28, +f26+g26, +g26+g30, −f20+g30,
  −f24+g28, −f26+f30, −f26+g26}・ep+ のみ {+2f28, +f26+f30,
  +f30+g30, +f30−g30, +g26−g30, −f20+f26, −f24+f28}

k=14 (同セッション続行・**8 つ目の下向き out-of-sample**)の予測も
12 点族の添字規約 (2K=28・2K−2=26・2K−4=24・2K−6=22・2K−10=18)
から gapforms14x.js に定数として書き込んでから実行した (全て的中):

- ep− sometimes-below 未達成 = {+2f26, +21, +f26+g26}
- ep+ never-below 未達成 = {+21, +f24+g24, +f26+g26}
- ep+ sometimes-below 未達成 = {+2g26}
- ep− never-below 未達成 = 空集合
- 交換 = 7↔7・ep− のみ {+2g26, +f24+g24, +g24+g28, −f18+g28,
  −f22+g26, −f24+f28, −f24+g24}・ep+ のみ {+2f26, +f24+f28,
  +f28+g28, +f28−g28, +g24−g28, −f18+f24, −f22+f26}

## 結果 (allOK true・K2744 参照)

1. **交換 7↔7 が 12 点 (k=14..25) で同一構造**: 共通 2k²−12
   形式 + ep− のみ 7 + ep+ のみ 7。14 形式すべてが添字シフト
   (+2 刻み) で完全一致 (168/168)。パラメトリック表は K2744 結果 2。
   k=21 は共通 870 = 2·21²−12・k=20 は 788 = 2·20²−12・
   k=19 は 710 = 2·19²−12・k=18 は 636 = 2·18²−12・
   k=17 は 566 = 2·17²−12・k=16 は 500 = 2·16²−12・
   k=15 は 438 = 2·15²−12・k=14 は 380 = 2·14²−12。
2. **gap 形式族の 12 点一致**: ep− sometimes {+2f_{2K−2}, +21,
   +f_{2K−2}+g_{2K−2}}・ep+ never {+21, +f_{2K−4}+g_{2K−4},
   +f_{2K−2}+g_{2K−2}}・ep+ sometimes は k=23 で空・
   k=14/15/16/17/18/19/20/21/22/24/25 で {+2g_{2K−2}} (+2g_{2K−2} は k=23 ep+ で
   always-below 未達成)。
3. **K2740 結果 10 の独立再検証** (k=25): 全件一致。宇宙計数
   (neverUniverse 543/557・condUniverse 12/6) も atlas と一致。
4. **K2739 追記の「k=24 ep+ 同型 3 形式」の実体初特定**:
   {+21, +f44+g44, +f46+g46}・宇宙計数 (neverUniverse 499/519・
   condUniverse 18/4) は K2739/K2728 記載と一致。
5. **k=22 の宇宙計数は atlas k=22 行と全件一致** (neverUniverse
   424/436・condUniverse 12/7・neverAchieved 424/433・
   condAchieved 9/6・atlas 出所 famatlas-k22-24.json)。
6. **k=21 (1920z 追加点・下向き out-of-sample)**: 交換 7↔7
   (870+7+7)・gap 形式すべて予測どおり (ep− sometimes {+2f40 36/41,
   +21 31/41, +f40+g40 31/41}・ep+ never {+21, +f38+g38, +f40+g40}・
   ep+ sometimes {+2g40 35/43})。宇宙計数 (neverUniverse 389/400・
   condUniverse 10/6・alwaysUniverse 3385/3378) は atlas k=21 行
   (famatlas-k17-21.json) と全件一致。achieved 集合は K2730 出版
   分割 (alwaysBelow 481/475 + neverBelowAchieved 389/397 +
   conditional 7/5 = 877) と**集合として完全一致** (計数一致より強い
   検証・k=22/24/25 では計数交叉検験のみ)。
7. **k=20 (1920z 追加点・2 つ目の下向き out-of-sample)**: 交換 7↔7
   (788+7+7)・gap 形式すべて予測どおり (ep− sometimes {+2f38 37/41,
   +21 29/41, +f38+g38 29/41}・ep+ never {+21, +f36+g36, +f38+g38}・
   ep+ sometimes {+2g38 31/39})。宇宙計数 (neverUniverse 354/368・
   condUniverse 13/6・alwaysUniverse 3077/3070) は atlas k=20 行
   (famatlas-k17-21.json) と全件一致。achieved 集合は K2727 出版
   分割 (alwaysBelow 431/425 + neverBelowAchieved 354/365 +
   conditional 10/5 = 795) と**集合として完全一致**。
   (注: 第 4 版 README では本項の挿入が置換漏れしており、本第 5 版で
   追記した。測定結果自体は第 4 版出版時にすべて確認済み。)
8. **k=19 (1920z 追加点・3 つ目の下向き out-of-sample)**: 交換 7↔7
   (710+7+7)・gap 形式すべて予測どおり (ep− sometimes {+2f36 33/39,
   +21 28/39, +f36+g36 28/39}・ep+ never {+21, +f34+g34, +f36+g36}・
   ep+ sometimes {+2g36 33/42})。宇宙計数 (neverUniverse 317/330・
   condUniverse 11/8・alwaysUniverse 2792/2782) は atlas k=19 行
   (famatlas-k17-21.json) と全件一致。achieved 集合は K2726 出版
   分割 (alwaysBelow 392/383 + neverBelowAchieved 317/327 +
   conditional 8/7 = 717) と**集合として完全一致**。
9. **k=18 (1920z 追加点・4 つ目の下向き out-of-sample)**: 交換 7↔7
   (636+7+7)・gap 形式すべて予測どおり (ep− sometimes {+2f34 40/46,
   +21 30/46, +f34+g34 30/46}・ep+ never {+21, +f32+g32, +f34+g34}・
   ep+ sometimes {+2g34 33/41})。宇宙計数 (neverUniverse 287/296・
   condUniverse 7/9・alwaysUniverse 2518/2507) は atlas k=18 行
   (famatlas-k17-21.json) と全件一致。achieved 集合は K2725 出版
   分割 (alwaysBelow 352/342 + neverBelowAchieved 287/293 +
   conditional 4/8 = 643) と**集合として完全一致**。
10. **k=17 (1920z 追加点・5 つ目の下向き out-of-sample)**: 交換 7↔7
   (566+7+7)・gap 形式すべて予測どおり (ep− sometimes {+2f32 36/42,
   +21 25/42, +f32+g32 25/42}・ep+ never {+21, +f30+g30, +f32+g32}・
   ep+ sometimes {+2g32 36/44})。宇宙計数 (neverUniverse 260/269・
   condUniverse 7/5・alwaysUniverse 2253/2246) は atlas k=17 行
   (famatlas-k17-21.json) と全件一致。achieved 集合は K2724 出版
   分割 (alwaysBelow 309/303 + neverBelowAchieved 260/266 +
   conditional 4/4 = 573) と**集合として完全一致** (conditional
   Candidates は prescan32.json ではオブジェクト形式 ({form, belowAt,
   …}) のため form フィールド抽出で比較・k=18..21 の文字列形式と
   中身は同一)。**2K−10 = 24 系まで 9 点連続で下向き外挿が的中**。
11. **k=16 (1920z 追加点・6 つ目の下向き out-of-sample)**: 交換 7↔7
   (500+7+7)・gap 形式すべて予測どおり (ep− sometimes {+2f30 36/42,
   +21 25/42, +f30+g30 25/42}・ep+ never {+21, +f28+g28, +f30+g30}・
   ep+ sometimes {+2g30 31/39})。achieved 集合は K2723 出版分割
   (alwaysBelow 269/264 + neverBelowAchieved 232/240 + conditional
   6/3 = 507) と**集合として完全一致**。宇宙計数 (neverUniverse
   232/243・condUniverse 9/4・alwaysUniverse 2003/1997) は**本測定が
   初出** (famatlas は k=17 以上のみで k=16 行が存在しないため atlas
   交叉検証なし・開示)。**2K−10 = 22 系まで 10 点連続で下向き外挿が
   的中**。
12. **k=15 (1920z 追加点・7 つ目の下向き out-of-sample)**: 交換 7↔7
   (438+7+7)・gap 形式すべて予測どおり (ep− sometimes {+2f28 33/40,
   +21 21/40, +f28+g28 21/40}・ep+ never {+21, +f26+g26, +f28+g28}・
   ep+ sometimes {+2g28 30/40})。achieved 集合は K2722 出版分割
   (alwaysBelow 232/228 + neverBelowAchieved 203/214 + conditional
   10/3 = 445) と**集合として完全一致**。宇宙計数 (neverUniverse
   203/217・condUniverse 13/4・alwaysUniverse 1768/1763) は**本測定が
   初出** (famatlas は k=17 以上のみで k=15 行が存在しないため atlas
   交叉検証なし・開示)。**2K−10 = 20 系まで 11 点連続で下向き外挿が
   的中**。
13. **k=14 (1920z 追加点・8 つ目の下向き out-of-sample)**: 交換 7↔7
   (380+7+7)・gap 形式すべて予測どおり (ep− sometimes {+2f26 36/44,
   +21 24/44, +f26+g26 24/44}・ep+ never {+21, +f24+g24, +f26+g26}・
   ep+ sometimes {+2g26 30/40})。achieved 集合は K2721 出版分割
   (alwaysBelow 202/196 + neverBelowAchieved 178/187 + conditional
   7/4 = 387) と**集合として完全一致**。宇宙計数 (neverUniverse
   178/190・condUniverse 10/5・alwaysUniverse 1552/1545) は**本測定が
   初出** (famatlas は k=17 以上のみで k=14 行が存在しないため atlas
   交叉検証なし・開示)。**2K−10 = 18 系まで 12 点連続で下向き外挿が
   的中**。

## EK バグ開示 (k=22 初回誤実行 → 修正済み)

k=22 の初回実行で `extractK.js` に `EK` 環境変数を渡さず K=24
デフォルトのまま achieved 集合を計算してしまった (交換 13↔13・共通
1134 というありえない出力で即座に検出)。`EK=22` を明示指定して
再実行し全予測が的中した。誤出力は未出版。`gapforms24x.js` は
デフォルト K=24 が意図どおりのため影響なし。教訓: extractK.js
呼び出し時は K パラメータを必ず明示すること (k=21/20/19/18/17/16/15/14 は EK を
全呼び出しで明示・初回から全予測的中)。

## 検証の限界 (開示)

- k=22/24/25 の achieved 集合の窓内不変は各窓 first/last 2 spot での
  直接検証 + 出版済み全 spot 計数 (alwaysBelow・conditionalCount・
  neverBelowAchieved) との交叉検証 (gapforms22x/24x/25x.js の
  crossCheck) による。k=23 と異なり全 spot の achieved リスト直接
  比較はしていない (出版 MERGE JSON に achievedForms 配列がなく
  raw JSONL が未出版のため。交叉検証は計数の完全一致を課すことで
  集合の一致を強く制約する)。
- **k=21/k=20/k=19/k=18/k=17/k=16/k=15/k=14 は各窓 first/last 2 spot の直接検証 +
  K2730/K2727/K2726/K2725/K2724/K2723/K2722/K2721 出版分割リスト (alwaysBelow・
  neverBelowAchieved・conditionalCandidates) との集合完全一致
  (877 / 795 / 717 / 643 / 573 / 507 / 445 / 387 形式の全リスト比較)** で窓内不変を検証
  (prescan40/38/36/34/32/30/28/26.json は achieved 分割リストを含むため計数より
  強い)。
- 宇宙 below 分類は atlas (K2728) とは独立の BigInt 再計算で、
  計数が atlas k=17/18/19/20/21/22/24/25 行の記載と一致することで相互検証済み。
  **k=14/15/16 は atlas 行が存在しないため宇宙計数の atlas 交叉検証なし**
  (achieved 分割との集合完全一致が主検証・開示)。
- 決定性: gapforms21x/20x/19x/18x/17x/16x/15x/14x.js は各 2 回実行で byte 一致 (出版 JSON は
  run-1)。

## エピステミック状態

[COMPUTED] (k=14/15/16/17/18/19/20/21/22/23/24/25 有限)。パラメトリック族の全称化は
[CONJECTURED] (12 点一致・うち k=21/20/19/18/17/16/15/14 は下向き out-of-sample で
全予測的中)。k ≤ 13 と k ≥ 26 は未測定。11×11 空盤 UNKNOWN
(不変)。verdicts 不消費。
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
