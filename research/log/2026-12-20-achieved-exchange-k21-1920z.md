# 2026-12-20 1920z: ACHIEVED-EXCHANGE k=21・k=20・k=19・k=18・k=17・k=16・k=15・k=14 — 下向き out-of-sample 5〜12 点目 (K2744 第 3〜10 版) + s32/s30 kit ラベル誤記訂正

fast lane s11。1820z セッション (K2744 k=22..25 4 点出版・ebb3c26a/
172c70b8) のレジューム「k ≤ 21 (K2730 kit) から同様に測定可能」を
実行し、k=21 を**下向き out-of-sample** として追加測定した
(K2744 第 3 版・commit ae46ee34)。同セッション続行で k=20
(K2727 kit) を**2 つ目の下向き out-of-sample** として追加測定し
全予測的中 (K2744 第 4 版・6 点)・さらに k=19 (K2726 kit) を
**3 つ目の下向き out-of-sample** として追加測定し全予測的中
(K2744 第 5 版・7 点)・さらに k=18 (K2725 kit) を**4 つ目の
下向き out-of-sample** として追加測定し全予測的中
(K2744 第 6 版・8 点)・さらに k=17 (K2724 kit) を**5 つ目の
下向き out-of-sample** として追加測定し全予測的中
(K2744 第 7 版・9 点)。あわせて K2724 kit の prescan32.json
boxq0 ラベル誤記を発見・開示・訂正した (別コミット)。
続行で k=16 (K2723 kit) を**6 つ目の下向き out-of-sample** として
追加測定し全予測的中 (K2744 第 8 版・10 点)。あわせて K2723 kit の
prescan30.json boxq0 ラベル誤記 (s32 と同種・s30 が起源) を
発見・開示・訂正した (別コミット)。さらに k=15 (K2722 kit) を
**7 つ目の下向き out-of-sample** として追加測定し全予測的中
(K2744 第 9 版・11 点)。さらに k=14 (K2721 kit) を**8 つ目の下向き
out-of-sample** として追加測定し全予測的中 (K2744 第 10 版・12 点)。
成果: K2744 第 3〜10 版 + achieved-exchange kit への
gapforms21x.js・outputs/gapforms21x.json・gapforms20x.js・
outputs/gapforms20x.json・gapforms19x.js・outputs/gapforms19x.json・
gapforms18x.js・outputs/gapforms18x.json・gapforms17x.js・
outputs/gapforms17x.json・gapforms16x.js・
outputs/gapforms16x.json・gapforms15x.js・
outputs/gapforms15x.json・gapforms14x.js・
outputs/gapforms14x.json 追加。

## 着手判断 (19:1xZ 時点の main 監査)

1. 前セッション (1820z) の K2744 k=22 addendum push が compaction
   前に未了だったため、本セッションの第一作業として push を完了
   (commit 172c70b8・fetch-back 7 ファイル全件一致)。
2. 最新 main HEAD ec0e59af (1855z claim・19:09Z)。k=26 (s52) は
   1815z セッションが claim OPEN のまま kit 未出版 → k=26 は測定
   不可。**k=21 (K2730 kit・s40-prescan-1315z) は出版済みで
   gap・交換族の残り測定のうち情報価値が最も高い** (下向き
   out-of-sample: 族は k=22..25 で確立されており、k=21 は予測の
   外挿テストになる)。
3. 並走確認: 1855z (class-22150 battery)・n11 レーン・1815z (k=26)
   いずれも achieved-exchange 族に触れておらず重複なし。

## 実行 (開示)

- **実行環境リセット**: 本セッション途中で sandbox が停止・
  /home/user/work が消失した。k=21 測定は全てリセット後に GitHub
  出版版から再取得したファイル (prescan40.json (K2730 kit)・
  extractK.js・model.js・gapforms22x.js (自 kit・sha256 出版済み))
  から実行しており、消失前のローカルファイルには依存しない
  (結果への影響なし)。
- achieved 集合: extractK.js (EK=21 明示・C(86,5) = 34,826,302
  完全列挙) を各窓 first/last 計 4 spot (ep− 280/11・335/13・
  ep+ 377/15・509/20) で新規実行。4 spot とも 877 形式・
  窓内不変 (first==last)・K2730 出版分割 (alwaysBelow 481/475 +
  neverBelowAchieved 389/397 + conditional 7/5) と**集合完全一致**
  (877 形式の全リスト比較・k=22/24/25 で行った計数交叉検証より強い)。
- 宇宙 below 分類: gapforms21x.js が prescan40.json perSpot の
  全 84 spot (ep− 41・ep+ 43) で 3784 形式宇宙 (43 原子) の
  BigInt 独立再計算。
- **予測の事前宣言**: k=21 の 14 交換形式・gap 形式は 5 点族の
  添字規約 (2K=42・2K−2=40・2K−4=38・2K−6=36・2K−10=32) から
  gapforms21x.js に定数として書き込んでから実行 (全て的中)。
- 決定性: gapforms21x.js 2 回実行で byte 一致。
- EK=21 は全呼び出しで明示 (1820z の EK バグ教訓を適用・
  初回から全予測的中でバグなし)。

## 結果 (全予測的中・K2744 第 3 版参照)

1. **交換 7↔7 (5 点目)**: 共通 870 = 2·21²−12 + ep− のみ 7 +
   ep+ のみ 7。14 形式すべてが 5 点族の添字規約から完全一致
   (70/70・k=21: ep− のみ {+2g40, +f38+g38, +g38+g42, −f32+g42,
   −f36+g40, −f38+f42, −f38+g38}・ep+ のみ {+2f40, +f38+f42,
   +f42+g42, +f42−g42, +g38−g42, −f32+f38, −f36+f40})。
2. **gap 形式も全て的中**: ep− sometimes {+2f40 36/41, +21 31/41,
   +f40+g40 31/41}・ep+ never {+21, +f38+g38, +f40+g40}・
   ep+ sometimes {+2g40 35/43}・ep− never は空集合。
3. **k=23 は k=21..25 全範囲で唯一の +2g_{2K−2} ep+ 不在点と確定**
   (k=21 の存在により下側からも裏付け)。
4. **atlas k=21 行 (famatlas-k17-21.json) と宇宙計数全件一致**:
   neverUniverse 389/400・condUniverse 10/6・alwaysUniverse
   3385/3378 (3784 形式宇宙)。
5. **K2730 出版計数との交叉検証全件一致**: neverAchieved 389/397・
   condAchieved 7/5・achieved 877 = 2k²−5。

## 教訓

1. **巨大文字列の sandbox 埋め込みは転送破損する** (57KB 単行
   リテラルで JSON parse error・11KB×6 チャンクでも base64 破損)。
   解決法: sandbox の tools.file_system.bash がホストと同一
   ファイルシステムを共有するため、**ローカルファイルは cat で
   sandbox 内に直接読み込む** (埋め込み不要)。push ペイロードも
   ファイルから読んで JSON.parse → push_files で安定。
2. 実行環境リセット後も GitHub 出版物が正本なので復旧は再取得で
   済む (本セッションで実証)。
3. jq -r は文字列末尾に改行を付加するため sha256 検証時は
   head -c -1 で剥がすこと。

## k=20 追加測定 (同セッション続行・K2744 第 4 版)

k=21 出版後、次回レジューム 1 を即時実行。k=20 (K2727 kit・
s38-prescan-1130z) は出版済みで C(82,5) = 27,285,336。6 点族の
添字規約 (2K=40・2K−2=38・2K−4=36・2K−6=34・2K−10=30) から
14 交換形式・gap 形式を gapforms20x.js に定数宣言して実行
(EK=20 全呼び出しで明示・2 回実行 byte 一致):

- 交換 7↔7 (共通 788 = 2·20²−12)・14 形式すべて族どおり的中。
- ep− sometimes {+2f38 37/41, +21 29/41, +f38+g38 29/41}・
  ep+ never {+21, +f36+g36, +f38+g38}・ep+ sometimes {+2g38 31/39}・
  ep− never ∅。neverAchieved 354/365・condAchieved 10/5
  (K2727 出版どおり)。
- 宇宙計数 (neverUniverse 354/368・condUniverse 13/6・
  alwaysUniverse 3077/3070) は atlas k=20 行 (famatlas-k17-21.json)
  と全件一致。achieved 集合 795 形式は K2727 出版分割と集合完全一致。
- k=23 は k=20..25 全範囲で唯一の +2g_{2K−2} 不在点のまま
  (下向き 2 点でも崩れず)。

出版: K2744 第 4 版・kit README/MANIFEST 更新・gapforms20x 2
ファイル追加 (fetch-back 検証済み)。

## k=19 追加測定 (同セッション続行・K2744 第 5 版)

k=20 出版後、さらに次回レジューム 1 を即時実行。k=19 (K2726 kit・
s36-prescan-1130z) は出版済みで prescan36.json (sha256 a9d0d077…
s36 MANIFEST と一致・base64 チャンク分割で取得) が perSpot 81 spot
(39+42) + achieved 分割リストを含む。C(78,5) = 21,111,090。7 点族の
添字規約 (2K=38・2K−2=36・2K−4=34・2K−6=32・2K−10=28) から
14 交換形式・gap 形式を gapforms19x.js に定数宣言して実行
(EK=19 全呼び出しで明示・2 回実行 byte 一致):

- 交換 7↔7 (共通 710 = 2·19²−12)・14 形式すべて族どおり的中。
- ep− sometimes {+2f36 33/39, +21 28/39, +f36+g36 28/39}・
  ep+ never {+21, +f34+g34, +f36+g36}・ep+ sometimes {+2g36 33/42}・
  ep− never ∅。neverAchieved 317/327・condAchieved 8/7
  (K2726 出版どおり)。
- 宇宙計数 (neverUniverse 317/330・condUniverse 11/8・
  alwaysUniverse 2792/2782) は atlas k=19 行 (famatlas-k17-21.json)
  と全件一致。achieved 集合 717 形式 (各窓 first/last 4 spot・
  first==last) は K2726 出版分割と集合完全一致。
- **2K−10 = 28 系 (最小添字) まで 7 点連続で下向き外挿が的中**。
  k=23 は k=19..25 全範囲で唯一の +2g_{2K−2} 不在点のまま。

出版: K2744 第 5 版・kit README/MANIFEST 更新・gapforms19x 2
ファイル追加。開示: 第 4版 kit README で k=20 結果ブロック
(結果 7) の挿入が置換漏れしていたため、第 5 版で結果 7/8 として
補記 (測定・検証は第 4 版出版時に完了・結果への影響なし)。

## k=18 追加測定 (同セッション続行・K2744 第 6 版)

k=19 出版後、さらに次回レジューム 1 を即時実行。k=18 (K2725 kit・
s34-prescan-1130z) は出版済みで prescan34.json (sha256 71f290c1…
s34 MANIFEST と一致) が perSpot 87 spot (46+41) + achieved 分割
リストを含む。C(74,5) = 16,108,764。8 点族の添字規約 (2K=36・
2K−2=34・2K−4=32・2K−6=30・2K−10=26) から 14 交換形式・gap 形式を
gapforms18x.js に定数宣言して実行 (EK=18 全呼び出しで明示・
2 回実行 byte 一致):

- 交換 7↔7 (共通 636 = 2·18²−12)・14 形式すべて族どおり的中。
- ep− sometimes {+2f34 40/46, +21 30/46, +f34+g34 30/46}・
  ep+ never {+21, +f32+g32, +f34+g34}・ep+ sometimes {+2g34 33/41}・
  ep− never ∅。neverAchieved 287/293・condAchieved 4/8
  (K2725 出版どおり)。
- 宇宙計数 (neverUniverse 287/296・condUniverse 7/9・
  alwaysUniverse 2518/2507) は atlas k=18 行 (famatlas-k17-21.json)
  と全件一致。achieved 集合 643 形式 (各窓 first/last 4 spot・
  first==last) は K2725 出版分割と集合完全一致。
- **2K−10 = 26 系まで 8 点連続で下向き外挿が的中**。k=23 は
  k=18..25 全範囲で唯一の +2g_{2K−2} 不在点のまま。

出版: K2744 第 6 版・kit README/MANIFEST 更新 (21 エントリ)・
gapforms18x 2 ファイル追加。

## s32 kit ラベル誤記の発見と訂正 (K2724・別コミット)

k=17 測定の準備で prescan32.json を取得したところ、
`windows.epminus.boxq0` が「+g2+g30」・`windows.epplus.boxq0` が
「+f30+g30」と記録されており、k=18..21 の出版 prescan
(+g36/+g38/+g40/+g42 系 = +g_{2k} 規約) および K2724 本文の記述
(+g2+g34 / +f34+g34) と矛盾。prescan32.js のソース確認で
**計算は最初から正しい QG pin (boxq0Form {i:1,j:33} / {i:32,j:33})**
を使っており、誤記はレポート部のラベル文字列 1 行のみと特定。
ラベル修正版で全 86 spot 再実行 (NSPOTS=999・約 2 分) し、出版済み
JSON との全フィールド再帰比較で**差分は boxq0 ラベル 2 件 +
elapsedMs 85 件のみ (その他 0)** を確認。訂正版 prescan32.js・
outputs/prescan32.json・README 開示・K2724 追記・MANIFEST 更新を
出版 (commit b8908a0a)。K2724 の全結果への影響なし。

## k=17 追加測定 (同セッション続行・K2744 第 7 版)

k=18 出版後、次回レジューム 1 を即時実行。k=17 (K2724 kit・
s32-prescan) は出版済みで prescan32.json (訂正版・sha256 5123926a…)
が perSpot 86 spot (42+44) + achieved 分割リストを含む
(conditionalCandidates は k=18..21 と異なりオブジェクト形式
{form, belowAt, …}・form フィールド抽出で比較)。
C(70,5) = 12,103,014。9 点族の添字規約 (2K=34・2K−2=32・
2K−4=30・2K−6=28・2K−10=24) から 14 交換形式・gap 形式を
gapforms17x.js に定数宣言して実行 (EK=17 全呼び出しで明示・
2 回実行 byte 一致・allOK true・全予測的中):

- 交換 7↔7 (共通 566 = 2·17²−12)・14 形式すべて族どおり的中。
- ep− sometimes {+2f32 36/42, +21 25/42, +f32+g32 25/42}・
  ep+ never {+21, +f30+g30, +f32+g32}・ep+ sometimes {+2g32 36/44}・
  ep− never ∅。neverAchieved 260/266・condAchieved 4/4
  (K2724 出版どおり)。
- 宇宙計数 (neverUniverse 260/269・condUniverse 7/5・
  alwaysUniverse 2253/2246) は atlas k=17 行 (famatlas-k17-21.json)
  と全件一致。achieved 集合 573 形式 (各窓 first/last 4 spot・
  first==last) は K2724 出版分割と集合完全一致。
- **2K−10 = 24 系まで 9 点連続で下向き外挿が的中**。k=23 は
  k=17..25 全範囲で唯一の +2g_{2K−2} 不在点のまま (+2g32 は
  k=17 で存在)。

出版: K2744 第 7 版・kit README/MANIFEST 更新 (23 エントリ)・
gapforms17x 2 ファイル追加。

## s30 kit ラベル誤記の発見と訂正 (K2723・別コミット)

k=16 測定の準備で K2723 kit (s30-prescan) の prescan30.json を
検査したところ、s32 (K2724) と同種の boxq0 ラベル誤記を発見:
+g2+g30/+f30+g30 と記録されていたが正しくは +g2+g32/+f32+g32
(2K=32)。計算は最初から正しい QG pin ({i:1,j:31}/{i:30,j:31}) を
使用していたため測定結果への影響なし。全 81 spot 再実行で差分は
ラベル 2 件 + elapsedMs 81 件のみ。s32 の誤記の起源は s30 側と
判明 (kit 生成スクリプトの流用)。訂正版を出版 (K2723 item に追記)。

## k=16 追加測定 (K2744 第 8 版・10 点)

k=17 出版後、次回レジューム 1 を即時実行。k=16 (K2723 kit・
s30-prescan・訂正ラベル版) の prescan30.json は perSpot 81 spot
(42+39) + achieved 分割リストを含む (conditionalCandidates は
k=17 と同じくオブジェクト形式・form フィールド抽出で比較)。
C(66,5) = 8,936,928。10 点族の添字規約 (2K=32・2K−2=30・
2K−4=28・2K−6=26・2K−10=22) から 14 交換形式・gap 形式を
gapforms16x.js に定数宣言して実行 (EK=16 全呼び出しで明示・
2 回実行 byte 一致・allOK true・全予測的中):

- 交換 7↔7 (共通 500 = 2·16²−12)・14 形式すべて族どおり的中。
- ep− sometimes {+2f30 36/42, +21 25/42, +f30+g30 25/42}・
  ep+ never {+21, +f28+g28, +f30+g30}・ep+ sometimes {+2g30 31/39}・
  ep− never ∅。neverAchieved 232/240・condAchieved 6/3
  (K2723 出版どおり)。
- 宇宙計数 (neverUniverse 232/243・condUniverse 9/4・
  alwaysUniverse 2003/1997) は**本測定が初出** (famatlas は
  k=17 以上のみで k=16 行なし・atlas 交叉検証なし・開示)。
  achieved 集合 507 形式 (各窓 first/last 4 spot・first==last) は
  K2723 出版分割と集合完全一致。
- **2K−10 = 22 系まで 10 点連続で下向き外挿が的中**。k=23 は
  k=16..25 全範囲で唯一の +2g_{2K−2} 不在点のまま (+2g30 は
  k=16 で存在)。

出版: K2744 第 8 版・kit README/MANIFEST 更新 (25 エントリ)・
gapforms16x 2 ファイル追加。

## k=15 追加測定 (K2744 第 9 版・11 点)

k=16 出版後、次回レジューム 1 を即時実行。k=15 (K2722 kit・
s28-prescan) の prescan28.json は windows.epminus/epplus.perSpot
各 40 spot (計 80) + achieved 分割リスト (alwaysBelow 232/228・
neverBelowAchieved 203/214・conditionalCandidates 10/3・オブジェクト
形式) を含む。C(62,5) = 6,471,002。11 点族の添字規約 (2K=30・
2K−2=28・2K−4=26・2K−6=24・2K−10=20) から 14 交換形式・gap 形式を
gapforms15x.js に定数宣言して実行 (EK=15 全呼び出しで明示・
2 回実行 byte 一致・allOK true・全予測的中):

- 交換 7↔7 (共通 438 = 2·15²−12)・14 形式すべて族どおり的中。
- ep− sometimes {+2f28 33/40, +21 21/40, +f28+g28 21/40}・
  ep+ never {+21, +f26+g26, +f28+g28}・ep+ sometimes {+2g28 30/40}・
  ep− never ∅。neverAchieved 203/214・condAchieved 10/3
  (K2722 出版どおり)。
- 宇宙計数 (neverUniverse 203/217・condUniverse 13/4・
  alwaysUniverse 1768/1763) は**本測定が初出** (famatlas は
  k=17 以上のみで k=15 行なし・atlas 交叉検証なし・開示)。
  achieved 集合 445 形式 (各窓 first/last 4 spot・first==last) は
  K2722 出版分割と集合完全一致。
- **2K−10 = 20 系まで 11 点連続で下向き外挿が的中**。k=23 は
  k=15..25 全範囲で唯一の +2g_{2K−2} 不在点のまま (+2g28 は
  k=15 で存在)。
- K2722 kit の boxq0 ラベル (+g2+g30/+f30+g30) は k=15 では
  2K=30 の正しい QG pin で誤記なし (s30/s32 の誤記は k=16/17 の
  2K=32/34 の書き損じが起源・k=15 では該当しない)。

出版: K2744 第 9 版・kit README/MANIFEST 更新 (27 エントリ)・
gapforms15x 2 ファイル追加。

## k=14 追加測定 (K2744 第 10 版・12 点)

k=15 出版後、次回レジューム 1 を即時実行。k=14 (K2721 kit・
s26-prescan) の prescan26.json は windows.epminus/epplus.perSpot
44+40 spot (計 84) + achieved 分割リスト (alwaysBelow 202/196・
neverBelowAchieved 178/187・conditionalCandidates 7/4・オブジェクト
形式) を含む。C(58,5) = 4,187,606。12 点族の添字規約 (2K=28・
2K−2=26・2K−4=24・2K−6=22・2K−10=18) から 14 交換形式・gap 形式を
gapforms14x.js に定数宣言して実行 (EK=14 全呼び出しで明示・
2 回実行 byte 一致・allOK true・全予測的中):

- 交換 7↔7 (共通 380 = 2·14²−12)・14 形式すべて族どおり的中。
- ep− sometimes {+2f26 36/44, +21 24/44, +f26+g26 24/44}・
  ep+ never {+21, +f24+g24, +f26+g26}・ep+ sometimes {+2g26 30/40}・
  ep− never ∅。neverAchieved 178/187・condAchieved 7/4
  (K2721 出版どおり)。
- 宇宙計数 (neverUniverse 178/190・condUniverse 10/5・
  alwaysUniverse 1552/1545) は**本測定が初出** (famatlas は
  k=17 以上のみで k=14 行なし・atlas 交叉検証なし・開示)。
  achieved 集合 387 形式 (各窓 first/last 4 spot・first==last) は
  K2721 出版分割と集合完全一致。
- **2K−10 = 18 系まで 12 点連続で下向き外挿が的中**。k=23 は
  k=14..25 全範囲で唯一の +2g_{2K−2} 不在点のまま (+2g26 は
  k=14 で存在)。
- K2721 kit の boxq0 ラベル (+g2+g28/+f28+g28) は k=14 では
  2K=28 の正しい QG pin で誤記なし。

出版: K2744 第 10 版・kit README/MANIFEST 更新 (29 エントリ)・
gapforms14x 2 ファイル追加。

## 次回レジューム

1. **gap・交換族の残り**: k=13 以下 (s24-prescan = K2720 あたり・
   prescan24.json の achieved 分割リストの有無・構造は要確認。
   k=13 は C(54,5) = 3,162,510 で軽い) と k=26 (1815z kit 出版待ち・
   s54 claim (2000z) が k=27 の交換 upward oos を主張済みで k=27
   kit 出版後に K2744 へ統合可否を要確認)。12 点で 2K−10 = 18 系
   まで全添字が的中。小 k 側の族の下限 (どこで構造が変化するか・
   K2724 が記録した k=17 での famF 消失・K2722 の k=15 ep+ rank
   多段非単調との関連も含め) が次の情報価値。
2. **+21 (2·'1' 原子) の gap 常在機構は未解明** (K2744 結果 15・
   12 点とも両窓 gap に常在)。単原子則 (K2736) は ±2·'1' の不達成
   を含むが、below 分類 (ep− sometimes・ep+ never) の理由は
   未説明。cross root (K2742) との接続が候補。
3. 1820z log レジューム (条件付き形式の cross root 機構・
   窓左端同時 cross 密集) は未着手のまま。
