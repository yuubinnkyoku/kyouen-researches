---
id: K3664
title: 約数双曲線盤の共円判定は積N²・容量は逆元対で決まり平方自由盤は座標均衡立方体となる
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, statistics, grundy]
aliases: []
relations:
- type: related
  target: K2190
  note: 放物線盤の相反点対上界を乗法的逆元対へ展開する
artifacts:
- path: research/experiments/divisor-hyperbola-balanced-four-20261229/README.md
  role: proof
  note: 四次式・逆元対による容量と平方自由盤の辺数・点対次数の全称証明
- path: research/experiments/divisor-hyperbola-balanced-four-20261229/scripts/verify.py
  role: verifier
  note: 幾何行列式と積の一致、辺数・次数・最大集合数・小盤の通常mex
- path: research/experiments/divisor-hyperbola-balanced-four-20261229/output/audit.json
  role: data
  note: N≤150および平方自由の素因数個数k≤6の有限計算
scope: "任意の整数N≥1に対する有限点配置 {(d,N/d): d>0,d|N} のq=4禁止ゲーム。容量と平方自由盤の禁止超グラフの数え上げは全称。最大集合数はk≤6、全局面mexはk≤4の有限計算に限定。"
evidence: "四次式および逆元対の数学的証明、座標ごとの順序付き四点の数え上げ。整数行列式10,825組と、立方体全点対次数を独立検査。"
---

# 約数双曲線盤と平方自由均衡立方体

N を正整数とする。双曲線 xy=N の正の約数点の相異なる四点が共円 ⇔ その四約数の積が N²。共線四点はない。最大安全容量は N>1 で

    K(B_N) = (τ(N)−c)/2 + 1+c, c=1_{Nが平方数}

であり N=1 では1。逆元 d↔N/d の二点軌道は丸ごと一組までしか採れず、√N より上の全約数と最小のその約数の逆元、平方数なら中央約数で達成する。

平方自由 N が k≥1 素因数を持つ場合、約数を k ビットに符号化すると、禁止四点は各座標で1がちょうど二個の四点集合となる。素因数の具体値はゲームに影響しない。既存の二値超立方体の二点和衝突型（K1742）とは異なり、全座標が均衡する場合だけ禁止となる。禁止辺総数は (6^k−3·2^k)/24、頂点次数は (3^k−3)/6、Hamming距離hの点対次数は 2^{h−1}−1_{h=k}。完成可能な三点の第四点は bitwise 多数決の反転で一意。

k=1..6 の最大集合総数は 1,4,24,256,5920,361344（有限完全探索）。k=1..4 の空盤Grundy値は 0,1,1,1。k=4 の極大局面は6石80個と9石256個。数学的証明と有限計算の適用範囲は実験READMEを参照。
