---
id: K3648
title: 分裂素数二次構成の符号折畳みは7n/4+O(1)を超えない
kind: proposition
status: proved
topics: [geometry, maximum-safe]
aliases: []
relations:
- type: depends_on
  target: K0001
  note: 四点共線を禁止する標準安全性を用いる。
- type: related
  target: K0095
  note: K0095の全パラメータ二次構成に折畳み上界と共線障害を適用できる。
- type: related
  target: K0143
  note: 2n−O(1)を狙う特定の圧縮法を除外する。K0143自体は未解決。
artifacts:
- path: research/experiments/quadratic-sign-folding-obstruction-20261228/report.md
  role: proof
  note: 4-preimage列数の閉形式・安全容量上界・全像衝突上界の証明および射程。
- path: research/experiments/quadratic-sign-folding-obstruction-20261228/scripts/fold_verify.py
  role: verifier
  note: 直接配置列数と閉形式の照合、全平行移動での点衝突・列容量・小素数全像の整数幾何検査。
- path: research/experiments/quadratic-sign-folding-obstruction-20261228/output/fold_verify.json
  role: data
  note: 有限照合の全数・分類および安全なp=5例。
scope: 素数p≡1 mod4、全t∈F_p、n=(p+1)/2の符号折畳み像の部分集合。任意整数盤の最大安全石数ではない。
evidence: 有限体の因数分解と列容量の一般証明、9,964定数項・43,764平行移動の整数実配置照合。
---

# 分裂素数二次構成の符号折畳みは7n/4+O(1)を超えない

## 命題・範囲

p≡1 (mod 4) を素数とし、$f_p(x)=\min([x]_p,p-[x]_p)$（$[x]_p$ は0..p−1の代表元）とする。
座標関数 $X(t)=\alpha(t-h)^2+\beta$ ($\alpha\ne0$), $Y(t)$（任意関数）を折畳み、
$F=\{(f_p(X(t)),f_p(Y(t))):t\in\mathbb F_p\}$ を $n=(p+1)/2$ の整数盤に置く。

$A=-2\beta/\alpha$、$\chi$ を二次指標とすると、4パラメータが写る折畳み列数は

- A=0 なら $C=(p-1)/4$。
- A≠0 なら $C=(p-1-4[\chi(A)=1]-4[\chi(A/2)=1])/8$。

任意の安全 $S\subseteq F$ は $|S|\le p-C$。従って $p\equiv1\pmod8$ なら $|S|\le(7p+9)/8$、$p\equiv5\pmod8$ なら $|S|\le(7p+5)/8$。
これは $|S|\le7n/4+O(1)$ であり、符号折畳みしたp点から定数個のみ削除して2n−O(1)を得る方式を排除する。

さらに $X,Y$ の二次係数が共に非零、二次・一次係数ベクトルが独立なら、折畳み後の点衝突の unordered pair は高々3組。
従って $p\ge37$ では全像Fに4点共線が存在する。
K0095の原式の任意mod p平行移動はp=13,17,29でも全数検査で不安全なので、原式の平行移動＋符号折畳み全像は全p>5で不安全。

## 現在の根拠

4-preimage列を非零平方根の方程式 $r^2+s^2=A$, $r^2\ne s^2$ に8対1で対応させる。
$-1$の平方根iによる可逆変換 $(r+is,r-is)$ から閉形式を得る。
各列のパラメータ数を$m_j$、異なる像点数を$d_j\le m_j$ とすれば、四点共線禁止から
$|S|\le\sum_j\min(3,d_j)\le\sum_j\min(3,m_j)=p-C$。
衝突した点の組は両座標の等号・反対符号を4場合に分け、独立性と二次方程式から高々3組と示す。

再現器はp≤501の全対象素数における全9,964定数項の列数式、および対象12素数・全43,764平行移動の衝突数・列容量を直接照合し全一致。
p=13,17,29の1,299平行移動は全像不安全。p=5では25件中16件安全。
p≥37の全称性は有限計算でなく証明に基づく。
詳細は[証明と有限検査](../../experiments/quadratic-sign-folding-obstruction-20261228/report.md)。

## 限界

符号折畳み以外の圧縮、折畳み像外の新規点追加、個別再配置、他のパラメータ族、任意整数配置の上界は扱わない。
K0143の一般存在問題を解決・反証するものではない。小素数の有限検査はK0095の原式と平行移動のみ（任意の独立スケールを含まない）。
