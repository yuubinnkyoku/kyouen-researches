---
id: K8187
title: 固定半径二乗の真円共円四組は盤面積に依存しない弦列挙と矩形二項モーメントで厳密計数できる
kind: proposition
status: proved
topics: [geometry, verification, rectangles]
aliases: []
relations:
- type: related
  target: K0239
  note: 窓で実現する円周点数の種類でなく各四組の出現総数。
- type: related
  target: K8004
  note: 固定中心分母での無窓整数点計数と異なり、全中心の並進類と窓を処理する。
artifacts:
- path: research/experiments/fixed-radius-window-census-20261231/README.md
  role: proof
  note: 弦から中心並進類を復元、矩形被覆の二項モーメント、スパンの差分逆変換。
- path: research/experiments/fixed-radius-window-census-20261231/verify.py
  role: verifier
  note: 直接四点行列式および並進・スパン式との照合。
- path: research/experiments/fixed-radius-window-census-20261231/audit.json
  role: data
  note: 22626四組、180半径盤集計、巨大盤4半径。
- path: research/experiments/fixed-radius-window-census-20261231/audit_radius.py
  role: verifier
  note: 独立の三点外心から円周点集合を集計するoracle。
- path: research/experiments/fixed-radius-window-census-20261231/radius.txt
  role: data
  note: 3追加盤18444円、10915真円四組。
- path: research/experiments/fixed-radius-window-census-20261231/MANIFEST.sha256
  role: manifest
  note: 証明と監査hash。
scope: 正の有理数Tを半径二乗に固定、任意整数長方形W×Hの相異なる順不同k点（固定k≥3）でできる真円。直線と別半径は対象外。
evidence: 有理外心の全弦列挙、矩形掃引上のVandermonde恒等式、スパン分布の二階差分。独立有限検査。
---

T>0 を半径二乗、k≥3固定、W,Hを正整数とする。全非零格子弦v（d=|v|²≤4T、一方向のみ）について、0,vの円中心は (v±rot90(v)√((4T−d)/d))/2。3点以上ある円は有理外心なので平方根が有理の場合に限ってよい。中心cをc−floor(c)で分類し、円周候補点−floor(c), v−floor(c)を集合に追加すると、各中心類の全格子点Pを回収する。各真円k組は一意な円を定める。

各Pの整数並進tに対し、盤内の点数をd(t)とすると寄与は Σ_t C(d(t),k)。これは各点が作る半開整数矩形の被覆深度dによる二項モーメントC(d,k)の積分。座標圧縮segment treeのtag bと子ノードの長さ積分B_iからj次値Σ_i C(b,j−i)B_iを保てば、m=|P|についてO(m log(2+m))算術・比較操作、O(m)語。全弦数および全mの合計はO(1+T)。したがって総計はO((1+T)log(2+T))算術・比較操作（有理数演算と整数平方根を単位とした擬多項式、ビット計算量ではない）。W×H面積・共円四組出力数に比例しない。

各k点部分集合のx,yスパン(a,b)の個数G(a,b)なら総数 F(W,H)=Σ G(a,b)(W−a)_+(H−b)_+。混合中心二階差分がGを復元。W,H≥max(1,floor(2√T)) では双一次であり4回の評価により以後は定数個の算術操作で照会できる。T=1105には整数中心32点の類と分母5の4点8類があり、W=10^12+3,H=10^12+17で35,967,999,997,159,768,000,052,295,568四組。

直接四点行列式22626四組、180半径盤集計、三方式600、差分1346、巨大盤4半径が一致。三点外心による別の3盤の177半径集計、10915真円四組も照合した。古典的矩形掃引の固定次モーメントへの応用であり、学術的初出や勝敗判定・一般全半径計算の高速化は主張しない。
