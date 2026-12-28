---
id: K3607
title: "DEF3-D9 法則 (K3606) の両レーン独立抽出同値検証: 0500z fast lane が K3605/K3606 (0415z lane) と並走して互いの成果を読まずに DEF3-D10・DEF3-D9 法則を独立抽出し、DEF3-D9 については本レーン抽出 (claims_def3d9.js, sha256 815894b1…) と K3606 正典 (claims_def3d9_k3606.js, sha256 c45897b6…, K3606 kit MANIFEST pin と byte-exact) を生 engine census s=12..34 全 66,078 族 (census 7,143 + OOS 21,291 + far-OOS 37,644 を 1400族/chunk 28 chunk で独立再実行) で三方比較し mine_bad=0・canon_bad=0・diff=0。表現差 (m1 の m=4..8 一括 vs r∈{1,3}、p2 の j>=5 vs j>=3 ゲート、mu3n1 の s%2 vs sig、mu2 r=1 の rk キー vs par 準拠、mu4 r=1 の全4族扱い) はすべて in-domain で同値。あわせて DEF3-D10 法則も本レーン独立抽出と K3605 正典が s=13..30 全 28,357 族で diff=0 (K3603 パターン 2 連続)。far-OOS chunk 構成の違い (本レーン 28 chunk vs K3606 27 chunk) にもかかわらず全族一致"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF3-D9 EQUIV (2026-12-28 0512z fast lane): K3606 の DEF3-D9 法則は 2 つのレーンが独立に導出した。本レーン (0500z) は K3604 の NEXT から着手して DEF3-D10 法則を独立抽出 (census s=13..24 + OOS s=25..30 + TAMPER 42 変異 + Python xcheck + V5 相当 mex 電池 s=12..30 28,434) したが、出版前の最新 main 取得で K3605 (04:46Z) の出版を発見し重複を回避、K3605 正典と s=13..30 全 28,357 族で diff=0 を確認 (同値検証 #1)。続いて K3605 の NEXT から DEF3-D9 法則を独立抽出 (census s=12..24 7,143 + OOS s=25..30 21,291 + far-OOS s=31..34 37,644 を 1400族/chunk・chunk毎 fresh node 28 chunk + TAMPER 43 変異 + Python 独立ポート xcheck 7,143 + V6a 電池 (DEF3-D10 の A子 claim 化) s=13..30 28,357) したが、出版前の最新 main 再取得で K3606 (05:06Z) の出版を発見し重複を回避、K3606 正典と s=12..34 全 66,078 族で mine_bad=0・canon_bad=0・diff=0 を確認 (同値検証 #2)。両レーンの抽出は表現が異なる箇所 (m1 m=4..8 一括 vs r∈{1,3} 条件、p2 j>=5 vs j>=3 ゲート (in-domain 同値)、mu3n1 s%2 vs sig、mu2 r=1 rk キー (sig=0 含意) vs par 準拠、mu4 r=1 全4族扱い (s 奇で par=0 と一致)) を含むが値レベルで完全一致。VERIFICATION: 三方比較 (本レーン抽出 vs K3606 正典 vs 生 engine H(s-3,X,s-12)) を census s=12..24 (7,143)・OOS s=25..30 (21,291)・far-OOS s=31..34 (37,644, 28 chunk 独立再実行) の計 66,078 族で実施、全て bad=0/diff=0。kit: research/experiments/def3d9-equiv-0512z-20261228/。STATUS: 同値検証は機械検証済み (CLAIM レベル)。DEF3-D9 法則の envelope は K3606 と同一の s<=34。NEXT: K3606 の NEXT を継承 (DEF3-D8 (H(s-3,X,s-11)) 法則化 → V7 B子 closure、DEF4-D10 (H(s-4,X,s-14)) 法則化 → V7 C子 closure、DEF2-D7 (H(s-2,X,s-9)) 法則化 → V8 B子 closure、DEF3-D10/DEF3-D9 far-OOS s=35..37)。並走注意: 0415z lane は 20-25 分間隔で出版実績あり、着手前に必ず最新 main を再取得すること。"
---

# DEF3-D9 法則の両レーン独立抽出同値検証 (K3603 パターン 2 連続)

## 経緯

本レーン (0500z fast lane) は K3604 の NEXT から DEF3-D10 法則化に
着手し、フル検証 (census + OOS + TAMPER 42 + Python xcheck + V5 相当
mex 電池) を完了した段階で最新 main を取得、K3605 (04:46Z, 0415z
lane) の出版を発見。重複出版を回避し、本レーン抽出と K3605 正典を
s=13..30 全 28,357 族で比較 → diff=0 (同値検証 #1)。

続いて K3605 の NEXT「DEF3-D9 法則化」に着手し、同様にフル検証
(census s=12..24 + OOS s=25..30 + far-OOS s=31..34 + TAMPER 43 +
Python 独立ポート xcheck + V6a 電池) を完了した段階で出版前の最新
main 再取得を行い、K3606 (05:06Z, 同レーン) の出版を発見。
重複出版を回避し、K3606 正典との三方比較を実施した。

## 同値検証 (kit: research/experiments/def3d9-equiv-0512z-20261228/)

本レーン抽出 (sha256 815894b1…) と K3606 正典 (sha256 c45897b6…,
K3606 kit MANIFEST pin と byte-exact) を生 engine と三方比較:

| 範囲 | 族数 | 本レーン bad | K3606 bad | diff |
|---|---|---|---|---|
| census s=12..24 | 7,143 | 0 | 0 | 0 |
| OOS s=25..30 | 21,291 | 0 | 0 | 0 |
| far-OOS s=31..34 | 37,644 | 0 | 0 | 0 |
| 計 | 66,078 | 0 | 0 | 0 |

far-OOS は本レーンが独立に再実行 (1400族/chunk 28 chunk; K3606 は
27 chunk 構成)。表現差はあるが (詳細は kit report)、値レベルで
全族一致。2 つの独立した抽出・検証パイプラインが同じ法則に収束
したことは、法則の信頼性を強化する (K3603 に続き 2 連続)。

## 本レーンの追加成果 (K3606 に含まれないもの)

- V6a 電池 (DEF3-D10 の A子 claim 化) を本レーン抽出で実施:
  s=13..30 (28,357) で engine・K3605 def3d10claim と 0 不一致。
  両抽出が同値なので、K3606 正典でも同様に成立。
- Python 独立ポートの初回 444 bad (mu2 ブランチ漏れ) の検出と修正:
  JS 法則側は最初から正しく、独立ポート作成過程の健全性検証になった。

## 備考

K3606 kit の claims_def3d9.js ヘッダの "(kappa=3)" は表記揺れ
(実際は kappa=1)。byte-exact pin を壊さないよう変更せず記録のみ。

## Status

CLAIM (機械検証済み)。DEF3-D9 法則 envelope s<=34 (K3606 と同一)。
11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
