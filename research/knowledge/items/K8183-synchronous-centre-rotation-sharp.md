---
id: K8183
title: 同期回転の孤立共円角数は四点ごとに鋭く4、二中心は3+1型2と2+2型4
kind: proposition
status: proved
topics: [geometry, variants, verification]
aliases: []
relations:
- type: related
  target: K8173
  note: 一点多項式軌道の孤立角・時刻数とは異なる運動モデル。
artifacts:
- path: research/experiments/synchronous-rotation-20261231/proof.md
  role: proof
  note: Laurent次数と鋭さ構成、同時根・衝突・共線除去。
- path: research/experiments/synchronous-rotation-20261231/verify.py
  role: verifier
  note: 有理座標交差比多項式の根数、gcd、面積照合。
- path: research/experiments/synchronous-rotation-20261231/result.json
  role: data
  note: 7中心140角、二中心4+4の208角、座標・原始多項式。
- path: research/experiments/synchronous-rotation-20261231/parent_audit.py
  role: verifier
  note: 持ち上げ行列式有理補間による独立監査。
- path: research/experiments/synchronous-rotation-20261231/parent_audit.txt
  role: data
  note: 630行列式と420面積多項式、3010組間gcdの照合。
- path: research/experiments/synchronous-rotation-20261231/MANIFEST.sha256
  role: manifest
  note: 証明と検算結果hash。
scope: z_i=a_i+b_i exp(iθ) の同期回転、恒等退化を除く孤立共円・共線角。鋭さ例は衝突なし・全て真の共円角。固定有限盤の勝敗とは別。
evidence: 交差比積のLaurent次数と一般位置の分離補題、二弦半径一致式の極限による全称上界・存在証明、有理座標例の独立検査。
---

複素平面の n 点を各自の中心 a_i について等角速度で回す。任意四点の共円・共線判定は交差比積の虚部であり、u=exp(iθ) に対する Laurent 次数は−2,…,2。恒等零でない四組の孤立角は高々4、全四組で異なる角は高々4 binom(n,4)。a_i,b_i を実数として (a_i,b_i) を単位円上で一般に選ぶ初期構成では各四組は0,π（共線）、±π/2（共円）の四単根をもつ。π/3 の非円楕円上で四点共円なしに選べるため恒等零でない。微小開摂動により四根を保ち、四組に固有の点の変位を動かせば他四組との同時角、衝突、四点共線をすべて回避できる。上界は真の共円角数としても鋭い。

二中心 m,n の同期剛体回転では全体座標を逆回転して一方を固定、他方を円に沿う並進にする。3+1/1+3型は円（または直線）との円交点なので高々2、2+2型は高々4。総数の鋭い上界は 2[binom(m,3)n + m binom(n,3)] + 4 binom(m,2)binom(n,2)。直交接線を持つ微小円弧二群では、二弦の共通外心半径一致式の極限が t_y²−t_x² で円周上四単根、3+1型も横断二根。同時摂動で全孤立角を分離できる。一群静止・他群剛体回転の先行研究と異なり2+2型は4根が可能。

7中心7点の有理例140角、二中心4+4点の例208角を厳密実根数・全組gcd・面積多項式で検査。独立持ち上げ行列式補間でも一致。空円限定や固定格子の勝敗・高速化、学術的初出を主張しない。
