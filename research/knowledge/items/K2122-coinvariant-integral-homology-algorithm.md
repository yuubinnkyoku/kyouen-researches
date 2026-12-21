---
id: K2122
title: "余不変複体の整ホモロジーの算法 — 各次数の鎖群に modulus（生存軌道 0・死んだ軌道 2）を与えると H_k は格子の商 A/(K_k + im d) になり、A の基底はスミス標準形の列変換から直接出る"
kind: method
status: active
topics: [geometry, verification]
aliases:
- "an exact algorithm for the integral homology of C_H, the coinvariant complex of a signed Z H-action on a simplicial chain complex"
- "the modulus of the coinvariant chain group is 0 on live orbits and 2 on dead ones: diag(1,...,1,2,...,2) quotients out the live summands and makes every differential ill defined"
- "a cycle of C_H is an f whose d_k f has vanishing live coordinates AND even dead coordinates; keeping only the evenness creates a spurious free class"
- "A = {f : B_k f = 0 mod 2} is a congruence lattice, and its basis is V e_i when S_ii is even and 2 V e_i when S_ii is odd, for a Smith form U B_k V = S"
- "余不変複体の整ホモロジーは格子の商として厳密に計算できる。普遍係数公式は C_H が次数ごとに自由でないので使えない"
- "the modulus is the whole problem: 0 on live orbits and 2 on dead ones, and both halves of the cycle condition matter"
relations:
- type: supports
  target: K2123
  note: "本項の算法で round 89 の整表（30 行既知、2 行は予算外）を計算した"
- type: depends_on
  target: K2118
  note: "死→生ブロックの消滅（C = 0）が modulus 模型の well-definedness そのもの。K2118 の A が無いとこの模型は整合しない"
artifacts:
- path: research/experiments/w3q-coinvariant-integral-20261211/integral.py
  role: solver
  note: "変換付きスミス標準形・核基底・整数ソルバ・modulus 模型の H_*(C_H)・疎な F_2 階数。スミス標準形は U M V を、ソルバは G X を再計算して照合し、食い違えば例外にする"
- path: research/experiments/w3q-coinvariant-integral-20261211/test_integral.py
  role: verifier
  note: "27 テスト。Z/2 を 4 個持つ複体、奇数 torsion と 2-torsion が同居する複体、死んだセルが死んだセルに写る複体、誤った modulus の回帰テスト、疎・密の F_2 経路の一致、空の鎖群"
- path: research/experiments/w3q-coinvariant-integral-20261211/test_property.py
  role: verifier
  note: "種を固定した性質テスト。スミス標準形は minor の gcd という定義と比較し、核基底は消滅性と飽和性で、整数解は既知解からの復元で確かめる"
- path: research/experiments/w3q-coinvariant-integral-20261211/verify.py
  role: verifier
  note: "成果物の再検査。奇数部分・階数・mod-2 Betti を保存された 2 本のベクトルから再計算し、dead-free 恒等を使った行に死んだ軌道が無いことを確認し、digest を再計算する"
---

# 算法

`H` を有限群、`C` を有限単体的複体の整セル鎖複体とし、符号付き作用
`g∘s = sign(g,s)·g s` で `H`-加群とする。K2118 により各次数で

    C_H,k = L_k ⊕ D_k,   L_k = Z^(l_k),   D_k = (Z/2)^(d_k)

で、死んだ軌道が部分複体 `D`、生存軌道が自由な商複体 `L` を与える。本項は
`H_*(C_H)` を**整係数で厳密に**計算する算法を与える。K2118 の主張のうち
「奇数部分は `L` と一致する」は `D ⊗ Z[1/2] = 0` から従うが、round 88 は
`H_*(C_H)` 自体を計算していなかったので検証できていなかった。

## modulus 模型

自由加群を**全ての**軌道の上に取り、関係を死んだ軌道にだけ置く：

    C_H,k = Z^(n_k) / K_k,    K_k = 0^(l_k) ⊕ 2 Z^(d_k),    n_k = l_k + d_k.

`K_k` を `diag(1,...,1,2,...,2)` と取り違えてはいけない。それは生存部分まで
商に落として `(Z/2)^(d_k)` を残し、すべての微分を ill-defined にする。正しい
`K_k` では `d_k` が `C_H,k` 上で well-defined であることが**正確に** `C = 0`
（K2118 の命題 A）と同値になる。

## 周期の条件は二つある

`f ∈ Z^(n_k)` が周期であることは `d_k f ∈ K_(k-1)`、すなわち

* `d_k f` の**生存座標が 0**、かつ
* `d_k f` の**死んだ座標が偶数**.

片方だけでは足りない。偶数性だけを課すと `Z --3--> Z` が `H_2 = Z` を持つ
複体になり、正しい `H_2 = 0` を落とす。round 89 は実際に一度この形で間違え、
`test_chain_map_gate_fires` を回帰テストとして残した。

## A の基底はスミス標準形から出る

`A` は**核と合同条件の両方**であって、順序が重要である：

    A = { f ∈ Z^(n_k) : d_k の生存ブロックが f を 0 に写し、
                        かつ d_k の死んだブロックが f を偶数ベクトルに写す }.

合同条件だけを取ると `Z --3--> Z` に余分な自由類が残り `H_2 = Z` になる（正しくは 0）。
したがって先に生存ブロックの核を取り、その中で死んだブロックの合同条件を課す。
`A` の階数は `n_k - rank(生存ブロック)` であって `n_k` ではない。
生存ブロックの核の中では条件は `B_k` による `2 Z^D` の引き戻しになり、`U B_k V = S` を
とれば `S (V^(-1) f)` の各成分が偶数であることと同値になる。ゆえに基底は

    i 番目 = V e_i   (S_ii が偶数、または i ≥ rank)
             2 V e_i (S_ii が奇数)

で与えられる。あとは

    H_k(C_H) = A / ( K_k + im d_(k+1) ),

`K_k` は `2 e_j`（死んだ `j`）、`im d_(k+1)` は `d_(k+1)` の列で生成される。
`G_B` をその生成元行列として `G_A X = G_B` を整数で解き、`X` のスミス標準形が
`H_k ≅ Z^(p - rank X) ⊕ ⊕ Z/d_i` を与える。双対複体の hyperhomology を持ち出す
必要はない。round 89 はそこから出発して行き詰まった。

## 検証

* すべてのスミス標準形は `U M V` を再計算して照合し、すべての整数解は `G X` を
  再計算して照合する。記帳を間違えれば例外になる。
* 27 の手計算可能なテスト（`Z/2` を 4 個持つ複体、`Z/6` と `Z/2 ⊕ Z/3` の一致、
  死んだセルから死んだセルへの写像、誤った modulus の回帰、疎・密の `F_2`、空の鎖群）。
* `test_property.py` のランダム掃引：300（minor の gcd から定義通りに計算した不変因子と
  比較）・200（核の消滅と飽和）・200（既知解からの整数解の復元）。種は固定。
* 自明部分群で `C_H = C` となり、doily の完全複体で round 84 の `[1,10]` と
  `[1,0,10]` を再現する。

## 限界

`C_H` は次数ごとに自由でないので普遍係数公式
`dim H_k(;F_2) = rank + t_k + t_(k-1)` は**使えない**。実際 32 行のうち 11 行で
破れ、欠陥は最大 11 に達する。これは round 88 が負の `t_k` として記録した現象の
正しい形である。2 進部分の**指数**はこの算法自身しか与えず、独立な第二算法は
本ラウンドでは書いていない。
