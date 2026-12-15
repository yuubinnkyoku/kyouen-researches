---
id: K2403
title: "局所化分裂定理: q ∤ |H| なら C^H⊗Z[1/q] ≅ C_H⊗Z[1/q]（平均化冪等元 e=N/|H|）— よって自由階数は任意の有限群 H で一致し、torsion の q 成分も一致する。K2402 の108/108とK2115のp-primaryはどちらも系。Sylow3/Sylow5 余不変行のうち12行76次数を初めて exact 計算（169ゲート違反0）し、階数加法性 rank H(C)=rank H(C^H)+rank H(C_H) が偽であることも doily 次数0 で確定"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "for q not dividing |H| the averaging element e = N/|H| is an idempotent chain map of C (x) Z[1/q], and C^H (x) Z[1/q] is isomorphic to C_H (x) Z[1/q] on that ring"
- "rank H_k(C^H) = rank H_k(C_H) for every finite group H and every chain complex C, because the rank does not move under (x) Z[1/q] and q can be chosen outside |H|"
- "the q-primary torsion of H_*(C^H) and H_*(C_H) agree for q outside |H|; if H_*(C) is torsion-free then all of their torsion is supported on the primes of |H|"
- "rank H_k(C) = rank H_k(C^H) + rank H_k(C_H) is false: the idempotent splits C into the fixed points and ker N, not into the fixed points and the coinvariants; the doily under its full group gives 1 + 1 at degree 0 against 1"
- "the sixteen Sylow3/Sylow5 coinvariant rows of the eight cap complexes were never computed by rounds 89, 93 or 97; twelve of them, 76 degrees, are exact here"
- "q = 101 divides no group order in the roster, so it carries the rank half of the localisation test on the rows whose exact type is out of budget"
- 局所化分裂定理
- 自由階数は固定複体と余不変複体で常に一致する
- 階数の加法性は偽
- Sylow3/Sylow5 の余不変行は初計算
relations:
- type: depends_on
  target: K2114
  note: "移送対 N: C_H -> C^H と N·i = |G:H| を使う。本項の証明はノルム N = Σ_g g の冪等性 N^2 = |H|N だけで、移送の定理は C^H ⊆ C が部分複体であることと作用が符号付きであることの確認にしか使わない"
- type: extends
  target: K2115
  note: "round 86 は Sylow 行の torsion が p のみであることを24行で観測した。本項の系(iii)はそれを定理にする: H_*(C) が torsion-free（round 84 が8複体で証明済み）なら、q ∤ |H| のとき C^H⊗Z[1/q] ≅ C_H⊗Z[1/q] かつ C⊗Z[1/q] ≅ C^H⊗Z[1/q] ⊕ ker N⊗Z[1/q] なので q-torsion は消える。数値は書き換えない"
- type: extends
  target: K2402
  note: "round 99 は2つの表の自由階数が108/108一致することを測定した。本項の系(i)はその測定を定理にする（任意の有限群 H で rank H_*(C^H) = rank H_*(C_H)）。同時に、素数を |H| の外に取れない場合に torsion が食い違いうる理由も与える"
- type: related
  target: K2118
  note: "K2118 は rank H_*(L) = rank H_*(C^H) を測った。本項は C_H と C^H の側の等式で、L を経由しない。両者を合わせると rank H_*(L) = rank H_*(C_H) が出るが、これは本項の計算で184/184として独立に確認された"
- type: related
  target: K2136
  note: "蛇の拡張類が torsion の型を作るという結果とは別軸。本項は拡張を経由せずに、固定側と余不変側の間にどの素数で一致が強制されるかを決める。Sylow3 の Z/9 と Sylow5 の差は |H| の内側なので本項は何も禁じない"
artifacts:
- path: research/experiments/w3q-localisation-rank-20261216/localise.py
  role: solver
  note: "定理の主張をdocstringに固定し、素数支持・普遍係数予測・疎な mod-q ランク・live ブロックの d^2 残差・鎖ランク不変量を実装。奇数 q では (Z/2)^dead が (x)F_q で消えるので live ブロック A だけを読む"
- path: research/experiments/w3q-localisation-rank-20261216/run.py
  role: solver
  note: "8複体×4部分群=32行を再構築し、較正(108/108)・階数(184/184)・素数支持(184/184)・局所化(756/756)・残差(0)・鎖ランク(自由12行で0)をゲート。型計算は widest live <= 1200 の行だけ、mod-q は 7000 まで"
- path: research/experiments/w3q-localisation-rank-20261216/test_localise.py
  role: verifier
  note: "14テスト。素数支持・普遍係数の1次数シフト・mod-q ランクの密行列照合・mod-q と F_2 の経路差・残差の反例・鎖ランクの反例、加えて階数加法性の反例と torsion-free 仮定の必要性を証人として固定"
- path: research/experiments/w3q-localisation-rank-20261216/output/localisation.json
  role: data
  note: "32行の完全な記録（部分群位数・live/dead・次数ごとの型と予測・mod-q Betti・予測値）。digest は elapsed_seconds を除いた内容の sha256 先頭8桁 = f996382e"
- path: research/experiments/w3q-localisation-rank-20261216/run.log
  role: data
  note: "実行ログ。失敗0、ゲート表、消費時間240.4s"
scope: >-
  有限群 H が鎖複体 C に符号付きで作用する設定。(1) 局所化分裂定理とその3つの系は
  全称命題として証明済み（証明は本文、仮定は |H| が可逆な素数 q の存在だけ）。
  (2) Sylow3/Sylow5 の余不変行の exact 型は、8複体のうち Sylow3 8行と Sylow5 の
  doily/GQ(2,4) 4行の計12行76次数について有限計算（W(3,3) と H(3,4) の Sylow5 4行は
  型エンジンの予算外で、安価なゲートのみ）。(3) 階数加法性の否定は1つの反例で確定。
  (4) Sylow5 の大きな4行の exact 型、ker N のホモロジー、|H| の内側での食い違いの
  機構は未解決。
---

## 設定

`C` を有限単体的複体の鎖複体、`H` を `C` に単体的に作用する有限群とし、作用は
符号付き（`g . σ = sign(g, σ) · gσ`、K2112）でとる。`m = |H|`、`N = Σ_{g ∈ H} g`。

```
C^H = Hom_{ZH}(Z, C)     （固定部分複体、次数ごとの不変元）
C_H = C (x)_{ZH} Z       （余不変複体、次数ごとの余不変元）
```

`N` は鎖写像で、`N^2 = m·N`、`im N ⊆ C^H`。

## 定理（局所化分裂）

素数 `q` が `m` を割らないとき、`e = N/m` は `C (x) Z[1/q]` の冪等な鎖写像で

```
C (x) Z[1/q]  =  C^H (x) Z[1/q]  (+)  ker N (x) Z[1/q]
```

が鎖複体の直和になる。さらに同じ環の上で、固定部分の包含と余不変部分への射影は
互いに逆で

```
C^H (x) Z[1/q]  ≅  C_H (x) Z[1/q] .
```

**証明.** `e^2 = N^2/m^2 = N/m = e`、`e` は鎖写像、`im e = C^H`（`g e(x) = e(x)`、
固定元 `x` は `e(x) = x`）、よって `C = im e ⊕ im(1-e)`、`im(1-e) = ker e = ker N`。
射影 `π : C → C_H` は `π((1-e)x) = π(x) - (1/m)Σ_g π(gx) = 0` を満たし、
`ker π = ⟨gx - x⟩ ⊆ ker e`（`e(gx-x) = 0`）。したがって `π` は `ker N` から `C_H` への
全射で、`ker π ⊆ ker N` より単射。`m` は可逆なので両辺 `Z[1/q]` で割ってよい。∎

符号付き作用でも同じで、指標 `χ` があれば `N` を `Σ χ(g)^{-1} g` に替えるだけ。

## 系

**(i) 自由階数.** 任意の有限群 `H` と任意の鎖複体 `C`、すべての `k` で

```
rank H_k(C^H)  =  rank H_k(C_H) .
```

`rank` は `(x) Z[1/q]` で動かず、`q` は `|H|` の外から選べるので、これは `Z` 上の
等式である。**K2402 が2つの独立なエンジンで測った108/108一致はこの系**であり、
測定ではなく定理になる。

**(ii) q 成分の一致.** `q ∤ |H|` なら `H_*(C^H)` と `H_*(C_H)` の `q` 準素成分は一致する。

**(iii) 素数支持.** `H_*(C)` が torsion-free なら、`C (x) Z[1/q]` が自由なので
`H_*(C^H)` も `ker N` 側も `q`-torsion-free。よって `H_*(C^H)` と `H_*(C_H)` の
torsion はすべて `|H|` の素因子に台を持つ。**K2115 が24行で観測した「Sylow 行は
p-primary」は、round 84 の「8複体の `H_*(C)` は自由」と本系の系**である。

## 偽であること（階数の加法性）

```
rank H_k(C)  =  rank H_k(C^H) + rank H_k(C_H)
```

は**偽**。冪等元が split するのは「固定部分 + `ker N`」であって「固定部分 + 余不変部分」
ではない。最小の反例は doily の全群（位数720）で、次数0 は `H_0(C^G) = Z`、
`H_0(C_G) = Z`、`H_0(C) = Z` なので左辺1・右辺2。`test_localise` の
`test_falsified_additivity` がこの反例を固定している（round 102 以降が再導出しないため）。

正しい相棒は

```
rank H_k(C^H) + rank H_k(ker N) = rank H_k(C)
```

で、これは `C = C^H ⊕ ker N` を `m` で割っただけ。`ker N` のホモロジーは本programmeで
まだ誰も計算していない。

## 新しい計算（Sylow3 / Sylow5 の余不変行）

round 89/93/97 のロスターには `Sylow3`（位数81）と `Sylow5`（位数5）の行があるが、
どれも round 89 の保存済み答えを引いて空行を `continue` していた。奇数位数の群には
死んだ軌道が無い（K2114）ので、これらの行は**自由加群の複体**であり、型エンジンの
窓計算がそのまま使える。

初計算の12行（76次数）。`Z^r` は自由階数、`/Z3` は `Z/3` を表す。

| 行 | 位数 | 型（次数: 型） |
|---|---|---|
| doily/delta/Sylow3 | 9 | 0:0+Z^1, 2:0+Z^2 |
| doily/delta/Sylow5 | 5 | 0:Z, 1:Z/5, 2:Z^2, 3:Z/5 |
| doily/M/Sylow3 | 9 | 0:Z, 1:Z^2 |
| doily/M/Sylow5 | 5 | 0:Z, 1:Z/5⊕Z^2, 3:Z/5 |
| GQ(2,4)/delta/Sylow3 | 81 | 0:Z, 1:Z/3, 3:(Z/3)^2, 4:(Z/3)^4 |
| GQ(2,4)/delta/Sylow5 | 5 | 0:Z, 4:Z^6 |
| GQ(2,4)/M/Sylow3 | 81 | 0:Z, 1:Z/3, 3:(Z/3)^2⊕Z^4, 4:(Z/3)^4 |
| GQ(2,4)/M/Sylow5 | 5 | 0:Z, 3:Z^38 |
| W(3,3)/delta/Sylow3 | 81 | 0:Z, 2:(Z/3)^2, 3:Z^5, 4:(Z/3)^2⊕Z, 5:(Z/3)^4⊕Z/9, 6:Z |
| W(3,3)/M/Sylow3 | 81 | 0:Z, 2:Z/3⊕Z, 4:(Z/3)^2⊕Z, 5:(Z/3)^4⊕Z/9, 6:Z |
| H(3,4)/delta/Sylow3 | 81 | 0:Z, 2:Z/3, 3:Z/3, 4:Z/3⊕Z/9⊕Z^9, 5:(Z/3)^11⊕Z^2, 6:(Z/3)^7⊕Z, 7:(Z/3)^4⊕(Z/9)^4 |
| H(3,4)/M/Sylow3 | 81 | 0:Z, 2:Z/3, 3:(Z/3)^2⊕Z^22, 4:(Z/3)^6⊕(Z/9)^2, 5:(Z/3)^8, 6:(Z/3)^7, 7:(Z/3)^4⊕(Z/9)^4 |

読み取れること。

- 12行の torsion の素数は `{3}` または `{5}` のみ。系(iii)の予測どおり。
- `Z/9`（3進指数2）が `W(3,3)` の Sylow3 次数5 と `H(3,4)` の Sylow3 次数4・7 に現れる。
  round 97 が2進側で `Z/4` を見つけたのと同じ形の「指数が上がる」現象が3進側にもある。
- 固定側との差はすべて `|H|` の内側で起きている。例: `H(3,4)/delta/Sylow3` 次数4 は
  余不変側 `Z/3⊕Z/9⊕Z^9`、固定側 `Z/3⊕Z/3⊕Z^9`（位数27 対 9）。`3 | 81` なので
  定理は何も禁じない。`doily/delta/Sylow3` は逆で、固定側が次数0 に `Z/3` を持つが
  余不変側は持たない。

## ゲート（違反0）

| ゲート | 内容 | 結果 |
|---|---|---|
| calibration | round 93/97 の16行を再実行し型と自由階数を再現 | 型 108/108, 階数 108/108 |
| rank | `rank H_k(C_H)` vs round 86 の不変行 | 184/184 |
| support | torsion の素数 ⊆ `|H|` の素因子 | 184/184 |
| localisation | `q ∤ |H|` で `dim H_*(C_H;F_q)` = 不変型の普遍係数予測 | 756/756 |
| residual | live ブロックの `d^2` が mod q で零（= `(x)F_q` が複体） | 0（20行はサイズで省略） |
| chain-rank | 自由行で `rank d_k + rank d_{k+1} <= dim C_k` | 12/12, 違反0 |
| control | `q | |H|` では一致を強制しない（検出力の確認） | 324件中117件が食い違い |

`q = 101` はロスターのどの群位数も割らないので、型が予算外の4行でも階数の半分の
テストが効く。この4行（`W(3,3)` と `H(3,4)` の Sylow5、各2面）は live 生成元が
2768 と 6844 で、型エンジンの窓 Smith には大きすぎる。

## 証拠の区分

- 定理と系(i)(ii)(iii): 紙証明（本文、6行）。仮定は「`q ∤ |H|` なる素数の存在」だけ。
- 12行76次数の型: 有限計算（round 97 の窓エンジン、round 93/97 の108次数で較正済み）。
- ゲート: 有限計算と独立データの照合。とくに localisation は別モジュールが作った
  不変側の整係数型から予測し、余不変側の mod-q Betti と比較している。
- 階数加法性の否定: 1反例（doily 次数0）。全称命題の否定なので1つで足りる。

## 未解決

1. `W(3,3)` と `H(3,4)` の Sylow5 4行（widest 2768 / 6844）の exact 型。安価なゲートは
   通っている（階数・局所化・支持）が、型そのものは未計算。
2. `ker N` のホモロジー。`rank H_k(C^H) + rank H_k(ker N) = rank H_k(C)` は証明済みだが
   右辺の分解は一度も数値化されていない。
3. `|H|` の内側で固定側と余不変側が食い違う機構。本項は「どこで食い違いうるか」を
   決めただけで、「なぜその次数で食い違うか」は言っていない。
4. `Z/9`（3進指数2）の発生源。2進側の `Z/4` は round 96/97/98 の拡張類で説明が進んだが、
   3進側には対応する計算がまだ無い。
