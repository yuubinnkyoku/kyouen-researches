# DEF3-D9 法則 両レーン独立抽出の同値検証 (K3603 パターン) (0512z fast lane)

## 背景

本レーン (0500z) は K3605 の NEXT を読まずに K3604 の NEXT から著手し、
DEF3-D10 法則の独立抽出 (census s=13..24 + OOS s=25..30 + TAMPER 42 変異 +
Python xcheck + V5 相当 mex 電池) を完了させた後、最新 main 取得で
**K3605 (04:46Z, 0415z lane) が同法則を出版済み**であることを発見した。
重複出版を取りやめ、K3605 の NEXT「DEF3-D9 法則化」に着手して
DEF3-D9 法則を独立抽出 (census s=12..24 + OOS s=25..30 + far-OOS
s=31..34 + TAMPER 43 変異 + Python xcheck + V6a 電池) したが、出版直前の
最新 main 再取得で **K3606 (05:06Z, 同 0415z lane) が DEF3-D9 法則を出版済み**
であることを発見した。

本 kit は、両レーンが**互いの成果を読まずに独立に導出した DEF3-D9 法則**
の同値性を機械検証したものである (K3603 パターン、K3605 item の約束:
「同一タスクの再衝突時は両レーン独立抽出の同値検証として扱う」)。

## 同値検証

本レーン抽出 `claims_def3d9.js` (sha256 815894b1…) と K3606 正典
`claims_def3d9_k3606.js` (sha256 c45897b6…, K3606 kit MANIFEST pin と
byte-exact 一致) を、生 engine H(s-3,X,s-12) の再生成 census と
三方比較した:

| 範囲 | 族数 | 本レーン bad | K3606 bad | 両者 diff |
|---|---|---|---|---|
| census s=12..24 | 7,143 | 0 | 0 | 0 |
| OOS s=25..30 | 21,291 | 0 | 0 | 0 |
| far-OOS s=31..34 (28 chunk) | 37,644 | 0 | 0 | 0 |
| 計 | 66,078 | 0 | 0 | 0 |

両抽出は表現が異なる箇所がある (m1 の m=4..8 一括 vs r∈{1,3} 条件、
p2 の j>=5 ゲート vs j>=3 ゲート (in-domain で同値)、mu3n1 の
s%2 vs sig、mu2 r=1 の rk キー (sig=0 を含意) vs par(s) 準拠、
mu4 r=1 の全 4 族扱い (s 奇で par(s)=0 と一致)) が、
**s=12..34 全 66,078 族で値レベルの完全一致**を機械確認した。

## 本レーンの追加検証 (K3606 に含まれないもの)

- far-OOS の独立再実行 (chunk サイズ 1400, 28 chunk; K3606 は 27 chunk
  構成) で同 envelope s<=34 を再確認。
- V6a 電池 (DEF3-D10 の A子 claim 化): mex{A: 本レーン def3d9claim,
  B: engine (DEF3-D8), C: engine (DEF4-D10)} が s=13..30 (28,357) で
  engine・K3605 def3d10claim と 0 不一致 (K3606 の battery_v7 と同じ
  子構造・独立実装)。この電池は本レーン抽出でも K3606 正典でも
  (両者が同値なので) 同様に成立する。
- Python 独立ポート xcheck s=12..24 (7,143) bad=0 (K3606 も独自
  xcheck を持つが、本レーンのポートは独立に書かれたもので、
  初回にポートの mu2 ブランチ漏れで 444 bad を検出した後修正で
  bad=0 — JS 法則側は最初から正しく、ポート作成過程の健全性検証にも
  なった)。

## 依存ピン (sha256)

- engine.js: 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (K3513系)
- claims_def3d9.js (本レーン抽出): 815894b115c4e9680676171b3b77afb26a9ec3b486e675a69423501402db17f7
- claims_def3d9_k3606.js (K3606 正典): c45897b6e7d6edbedce0dbbec306b39985abcfaa4a18439ab4ef9dfca9879a17

## 備考 (観察、非破壊)

K3606 kit の claims_def3d9.js ヘッダに "(kappa=3)" とあるが、
他の全 DEF 系 claims と同様に実際は kappa=1 の定式化である
(コメントのみの表記揺れ、byte-exact pin を壊さないよう変更せず
記録のみ)。

## Status

CLAIM 同値検証 (機械検証済み)。DEF3-D9 法則自体の envelope は
K3606 と同一の s<=34。11x11 空盤 UNKNOWN・verdicts 不消費・全 row
adoption-pending scratch・WIN/LOSS adjudication は chain owner 専権・
check.py/build.py 未実行 (scheduled task, PC 到達不可)。
