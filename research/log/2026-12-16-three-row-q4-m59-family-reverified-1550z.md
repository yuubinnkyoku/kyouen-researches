# three-row q=4 m=59 family 再検証 + fast 再開（1550z・リセット後）

1430z セッションの m=59 掃引は ~15:35Z の sandbox リセットで喪失した
（詳細: research/log/2026-12-16-width85-xcheck-1430z.md）。本セッション（1550z）
が再取得・再実行した。

## 再取得と較正

- 治具 7 点を m49plus キット（research/experiments/three-row-q4-m49plus-20261216/scripts/）
  から再取得し sha256 を claim ログ（a4eafcb9）記載値と照合: **7/7 全一致**
  （agg_m33plus.py 6ee548e4…・closure_check.py 03b35a51…・dx34x.js f9e37768…・
  profiles13.txt 9e595dfe…・sat.js fcc0cfd8…・sweep49.sh ff589e20…・wsearch34x.js 65b42b61…）。
- sweep59.sh は sweep49.sh の 2 ハンク差分（cd 行・M=59）・bash -n PASS。
- 較正: dx34x selftest m=8 **defTotal 11,542・fastMismatch 0**（出版値一致）。

## family ステージ完了（15:44:03-15:48:08Z・全陰性）

24/24 チャンク完了。**リセット前観測（1430z セッション）を数値まで完全再現**:

- 各 Y∈{0,1,2}: configs 総和 1,056,835,081 = 32,509²（C(59,3) の exactly-once
  分割・被覆 [0,32509) 完全）・safe 951,152,730・deep 全 0・a0/a1/a2 全 0
  （witness 0 件）。
- 3Y 合計: configs 3,170,505,243・safe 2,853,458,190。
- チャンク粒の一致例: Y=2 [24378,28441) はリセット前後で configs 132,084,067・
  safe 117,716,683 が同一。o1/o2 も Y 単位で同一（Y=0: o1=1,o2=2・Y=1: o1=0,o2=2・
  Y=2: o1=0,o2=1）。

## fast ステージ

15:48:08Z に 2ワーカーで起動（重量 3,2,2 / 2,2,3 が先頭）。所要見込み ~3時間
（1 コア CPU クォータ）。**本 sandbox が次のリセットで消えた場合、fast の途中
成果は失われる**が、driver は resumable のため次回実行は sweep59.sh 再実行で
family 24 チャンクが jq 検証 skip され fast から再開できる。

## 次回実行への引き継ぎ

1. m=59 は claim 済み（a4eafcb9）・再 claim 不要。
2. 治具再取得は上記 sha256 で検証（本ログ参照で良い）。
3. sweep59.sh 再実行 → family skip → fast 完走 → closure_check 41補題 →
   agg_m33plus.py 59 の verdict（WITNESS-FREE なら P(59) 確定・K1183 追記で
   P(24..51)+P(59)・不確定幅 52..58・60..68 へ更新）。
4. 完了時は m59plus キットとして出版（output 6点 + scripts + README + MANIFEST）。

## 開示

- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）。
