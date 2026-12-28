---
id: K3723
title: "八点盤・五点曲線なしの禁止四点上限12と直方体射影剛性"
kind: proposition
status: proved
topics: [geometry, variants, verification, statistics]
aliases: []
relations:
- type: extends
  target: K3709
  note: "七点上限6を一点除去して八点上限12、等号型まで分類。"
- type: related
  target: K0526
  note: "極値盤は立方体共面ゲームに同型となるため既存の強解決を移せる。"
- type: related
  target: K3690
  note: "整数等号盤を真円のみへ変換する。"
artifacts:
- path: research/experiments/eight-point-box-rigidity-20261229/README.md
  role: proof
  note: "全称上界・普通円構造・Hadamard正規形・二次曲面剛性。"
- path: research/experiments/eight-point-box-rigidity-20261229/scripts/verify.py
  role: verifier
  note: "立体射影盤と反転盤の整数行列式、有理正規形、通常mex。"
- path: research/experiments/eight-point-box-rigidity-20261229/output/audit.json
  role: data
  note: "3直方体6盤の監査。"
scope: "相異なる実平面8点、5点以上一般化円なし。極値盤の球型二次曲面間の実射影同型。"
evidence: "七点上界の一点除去計数、普通三つ組リンクの偶次数、二完全マッチング系、4次Hadamard正規化、二次形式の符号直交性。整数等号と独立検査。"
---

8点盤で5点以上共円共線がないとき禁止四点組は高々12。等号では普通三つ組8個が二つの素な4点集合の全三つ組となり、禁止四点は両集合の三完全マッチングを全単射で対応させた2+2型12組。従って立方体共面ゲームと同型。

放物面持上げで二つの4点集合はそれぞれ射影基底。対応マッチングの2×2小行列式条件から4次Hadamard行列に正規化できる。元の球型二次曲面を標準立方体の頂点を通る二次曲面に写すと、符号直交性で二次形式の交差項は全て消失し、対角形の慣性指数から単位球内接直方体へ射影同型となる。従って等号幾何配置は単なる超グラフ同型を超えて直方体に剛性を持つ。

球面整数直方体の立体射影で整数等号盤を得、反転整数化で全部を真円にできる。

[証明・独立監査](../../experiments/eight-point-box-rigidity-20261229/README.md)
