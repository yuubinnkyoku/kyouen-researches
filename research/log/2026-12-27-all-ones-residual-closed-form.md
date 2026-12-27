# 2026-12-27 全1トークン族残余閉形式 (fastlane 0245z続き)

## 選定

全t最大値定理 (K0832ハブ) が一般Xの残余再帰を確立し、|X|=1 (単一トークン) と
|X|=2 (K3502) は閉形式解決済み。|X|>=3の最初の標的として全1族X=(1^k)を選んだ。
全トークンが1のためA手が消え、再帰は2項 (B手・C手) に落ちる。k=2は2トークン族
(x,y)=(1,1)と一致するため、|X|=1→2→kの桁がつながる。

## 経過

1. 2エンジン (専用キーmemo / 構造的キー) でセンサス k=1..14, z=0..60, R=0..140
   (120,414点) を取得。交叉チェック bad 0。
2. センサスから行構造を読み取り: k=1,2は全zで単一トークン形式vと一致。
   z>=k+1でmerge (v(k,z,·)と一致)。z<=kでk奇偶×z奇偶の4ケースに分岐。
   偶数行に遠方の2 R=2k-2j+1。
3. 閉形式CFを抽出。手計算で帯端を数回錯誤したが (2k-2j-3と2k-2j-1の取り違え・
   交互帯の上限・k偶数の0-odds帯など)、センサス全点照合 (testcf.js) でbad=0となり
   確定。錯誤は全て機械照合が捕捉した。
4. 検証電池を構築: V0a/V0b (2エンジン交差・素朴再帰)・V1 (CF vs engine 285,420点)・
   V2 (CF-only mex不動点 79,100点)・V3 (k<=500 shell 77,843点)・V4 (改ざん電池7種
   全検知)・V5 (決定性byte-identical)・V6 (CF=v at k=1,2)・V7 (merge行 CF=v
   239,190点・z=k境界divergence)。
5. 補題A/B (k=1,2の再帰恒等) は手証明で全称確定。k>=3はconjectureとして出版。

## 判断・教訓

- V0の初回実装はmemoなし素朴再帰で指数爆発した (300秒タイムアウト)。独立実装は
  「独立なコード経路」であって「計算量の独立」ではない、という従来通りの線引きで
  構造キーmemoに切り替え、真の素朴再帰は小box (762点) に限定した。
- 閉形式の帯端は手計算で2回ほど間違えた。出版前に全点機械照合を挟む運用は
  必須 (今回はtestcf.js bad=0がそれ)。
- merge閾値 z=k+1 がk>=3で厳密であること (z=kでdiverge) はV7bで確認。
  2トークンmerge規則との整合も確認。

## 出版

- 実験: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/
  (cf.js・verify.js・verify2.js・vtoken.js・engine.js・census.js・report.md・
  output/audit.json・output/audit2.json・センサス生データはcensus.jsで再生成)
- K3509 (conjecture・仮番号・main反映時に再確認)
- 11×11空盤UNKNOWN不変・verdicts不消費・adoption-pending scratch・
  check.py/build.py未実行 (慣例開示)。

## 次課題

- k>=3の全称証明 (型機械: (k,z)平面のorder-type分割の完備性)。
- 一般X (混合トークン) の残余閉形式。全1族のCFはその最初の標的。
- z=0行の独立明示形。
