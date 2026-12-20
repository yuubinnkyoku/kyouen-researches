# 2026-12-20 1920z: ACHIEVED-EXCHANGE k=21・k=20 — 下向き out-of-sample 5・6 点目 (K2744 第 3・4 版)

fast lane s11。1820z セッション (K2744 k=22..25 4 点出版・ebb3c26a/
172c70b8) のレジューム「k ≤ 21 (K2730 kit) から同様に測定可能」を
実行し、k=21 を**下向き out-of-sample** として追加測定した
(K2744 第 3 版・commit ae46ee34)。同セッション続行で k=20
(K2727 kit) を**2 つ目の下向き out-of-sample** として追加測定し
全予測的中 (K2744 第 4 版・6 点)。
成果: K2744 第 3・4 版 + achieved-exchange kit への
gapforms21x.js・outputs/gapforms21x.json・gapforms20x.js・
outputs/gapforms20x.json 追加。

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

## 次回レジューム

1. **gap・交換族の残り**: k=19 以下 (K2726 以前の kit・prescan
   構造が同じか要確認) と k=26 (1815z kit 出版待ち)。6 点で
   2K−10 = 30 系 (famE3 相当) まで全添字が的中しており、
   k ≤ 19 では添字がさらに 2 ずれる (k=19 なら 2K−10 = 28)。
   小 k 側の族の下限 (どこで構造が変化するか) が次の情報価値。
2. **+21 (2·'1' 原子) の gap 常在機構は未解明** (K2744 結果 9・
   6 点とも両窓 gap に常在)。単原子則 (K2736) は ±2·'1' の不達成
   を含むが、below 分類 (ep− sometimes・ep+ never) の理由は
   未説明。cross root (K2742) との接続が候補。
3. 1820z log レジューム (条件付き形式の cross root 機構・
   窓左端同時 cross 密集) は未着手のまま。
