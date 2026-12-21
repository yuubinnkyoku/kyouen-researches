---
id: K2470
title: "文字ツイスト: rounds 88/104--107 の5複体は自明指標の1スライスにすぎない。軌道 O の stabiliser S と向き指標 sgn_O について Z.O = Ind_S^H Z_{sgn_O} だから Frobenius 相互律で (Z.O)^H_eps = Hom_{ZS}(Z_eps, Z_{sgn_O}) は Z か 0、(Z.O)_{H,eps} = Z_{sgn_O}⊗_{ZS}Z_eps は Z か Z/2 で、両側を単一の指標 psi_O = eps·sgn_O が支配する。よって Q_eps = ⊕_{psi-live O} Z/|Stab_O| で位数は指標に依らず K2114 の |H| 可除性と K2420 の局所化は全指標で成り立つが、微分とホモロジーは依らない: H(3,4)/M/G の Z/6 は eps=1 のみで sign では H_2=H_5=Z/3 に置き換わり、Z/9 は次数4から次数7へ移る。t_eps が同型なのは作用が自由なときに限る（live だけでは不十分）"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the character twist of the diamond: for a homomorphism eps: H -> {+-1} and an orbit O with cell stabiliser S and orientation character sgn_O: S -> {+-1}, h |-> sgn(h,sigma), the orbit summand is the induced module Z.O = Ind_S^H Z_{sgn_O}, so Frobenius reciprocity gives (Z.O)^H_eps = Hom_{ZS}(Z_eps, Z_{sgn_O}) = Z if eps|_S = sgn_O and 0 otherwise, and (Z.O)_{H,eps} = Z_{sgn_O} (x)_{ZS} Z_eps = Z in the same case and Z/2 otherwise; a single character psi_O = eps restricted to S times sgn_O governs both sides and the two sides differ only by Z against Z/2"
- "consequences: C^H_eps is free on the psi-live orbits, C_{H,eps} is free there and Z/2 on the psi-dead ones, t_eps(x (x) 1) = sum_h eps(h)(h.x) is a chain map which on an orbit is Z --x|S|--> Z or Z/2 --0--> 0, so Q_eps = C^H_eps/im t_eps = (+)_O Z/|Stab_O| over the psi-live orbits and im t_eps is the diagonal lattice; t_eps is an isomorphism if and only if every simplex stabiliser is trivial, i.e. the action is free, and liveness alone is not enough"
- "eps = 1 is round 88: sgn_O nontrivial on a stabiliser is exactly the dead orbit, so the dead orbits are the psi-dead ones with eps = 1; the twist is not a generalisation for its own sake but the statement that the trivial character was never canonical"
- "the |H|-divisibility of K2114 and the localisation of K2420 do not move: Q_eps has summand orders |Stab_O| for psi-live orbits, all dividing |H|, so for p not dividing |H| Q_eps (x) Z_(p) = 0 and H_*(C^H_eps)(p) = H_*(C_{H,eps})(p) for every character, by round 107's chain-level argument"
- "the homology does move: 52 exactly computed rows (18 trivial, 34 twisted), zero gate failures, torsion-Euler product checked on all 52; C_H and Q differ between characters in 10 of 10 multi-character rows and C^H in 6 of 10"
- "H(3,4)/M/G at eps = 1 has H_0(C^H) = Z, H_4(C^H) = Z/6, H_4(L) = Z/9, H_*(Q) = Z/1152 (deg 0), Z/6 (deg 4), Z/9 (deg 5); at eps = sign it has H_0 = 0, H_4 = 0, H_2 = Z/3, H_5 = Z/3, H_4(L) = 0, H_7(L) = Z/9, H_*(Q) = Z/3 in degrees 2,3,5,6 and Z/9 in degree 8. So the Z/9 is not destroyed but moves from degree 4 to degree 7, and Z/6 exists only for the trivial character"
- "H(3,4)/delta/G is the same picture one size up: eps = 1 gives H_0(C^H) = Z, H_4(C^H) = Z/30; eps = sign gives H_0 = 0, H_4 = 0, H_2 = Z/3, H_6 = Z, and Q_eps = Z/3 (deg 2,3), Z/12 (deg 6), Z/9 (deg 8). The free part is not character-independent either"
- "the doily's sign twist makes C^H acyclic: eps = 1 gives H_0(C^H) = Z on both sides, eps = sign gives 0 in every degree, with Q moving from Z/48 in degree 0 to Z/5 in degree 4"
- "the character group is computed and not sampled: a character to {+-1} is an F_2-valued homomorphism, one BFS records the exponent parity of every element, every Cayley edge yields a relation vector, and the characters are the sign vectors orthogonal to the span of an F_2 echelon basis. Counts: S_6 (|H|=720) 2, PGammaU(4,2) 2 (both boards, kernel of index 2), PSp(4,3) (|H|=25920) 1 because it is simple, Sylow 2-subgroups 8 each"
- "non-elementary torsion beyond K2142's range: Z/8 and Z/128 appear in H_*(Q_eps) on GQ(2,4) Sylow-2 rows where Q_1 has only Z/2, Z/4 and Z/16; over all 52 rows the orders in H_*(Q) are 2, 3, 4, 5, 6, 8, 9, 12, 16, 18, 30, 48, 72, 128, 648, 1152, 1920 at primes 2, 3, 5 only, which are exactly the primes dividing every |H| in play"
- "the free criterion for t_eps was wrong in the first draft of the brief: 't_eps is an isomorphism iff eps|_S = sgn_O for every orbit' is liveness only, and a live orbit with |S| > 1 scales by |S|. Both opencode models refuted it independently with the same witness, C_2 acting trivially on one vertex where t([v]) = 2v. The corrected statement is that t_eps is an isomorphism iff the action is free"
- "the subgroup lattice was measured and rejected on cost: exact Smith forms need the number of K-orbits in the widest degree, about #faces/|K|, which is 17,237 for a C_2 on H(3,4), 6,912 for a C_2 on W(3,3) and 645 for a C_2 on GQ(2,4), against 1--7 for the whole group. The top of the lattice is cheap and the bottom is not, so the lattice is recorded as a cost frontier with sizes and the character axis, which reuses the same orbit partition, is the one taken"
relations:
- type: extends
  target: K2468
  note: "K2468 built the five complexes and showed Q is the obstruction; every one of them was the trivial character. 本項は同じ5複体を任意の eps: H -> {+-1} で構成し、Q の成分位数が psi-live 軌道の |Stab_O| であることを示す。K2468 の H_5(Q)=Z/9 -> H_4(im t)=Z/9 -> H_4(C^H)=Z/6 という完全列は eps=1 の記述として正しく、sign では Z/6 が存在せず Z/9 は次数7に移る"
- type: extends
  target: K2467
  note: "K2467 のゲージ |O|·A[W][O] = |W|·d^H[W][O] と t の対角性 |Stab_O| は文字ツイストでもそのまま成り立つ（t_eps は live 軌道で ×|S|、dead 軌道で 0）。本項はそれを psi-live の判定と合わせて t_eps の核・余核の完全な記述にする"
- type: verifies
  target: K2114
  note: "「kernel と cokernel は |P| で消える」という |H|-可除性は Q_eps の成分位数が |H| を割ることにのみ依存するので、全指標で成立する。本項はそれを psi-live 軌道への制限として精密化する（指標によって live 集合は変わるが、位数は |H| を割り続ける）"
- type: verifies
  target: K2420
  note: "q ∤ |H| で C^H ⊗ Z[1/q] ≅ C_H ⊗ Z[1/q]。本項はこれが全指標で成り立つことを示す（round 107 の鎖レベルの議論は Q の成分位数しか使わない）。ツイストで動くのはホモロジーであって局所化の定理ではない"
- type: related
  target: K2465
  note: "K2465 は不変微分の読みを確定し、H(3,4)/M/G の Z/6 と H(3,4)/delta/G の Z/30 を記録した。本項はそれらが自明指標の値であり、sign 指標では H_4 が 0 になって Z/3 が次数2と5に現れることを示す。K2465 の数値は eps=1 として正しいが、盤の不変量ではない（同じ命題の状態更新ではなく量化範囲の限定なので supersedes は使わない）"
- type: related
  target: K2142
  note: "非初等ねじれ Z/4, Z/9 の機構が未同定とされていた。本項は Z/9 が psi-live 軌道の stabiliser 位数 18 = 2·3^2 の 3 部分として Q に入り、指標を変えると次数が移ることを示す。さらに Z/8 と Z/128 という K2142 の範囲外の非初等ねじれが Q_eps に現れる"
- type: related
  target: K2138
  note: "ブロック形 d = [[A,0],[B,E]] と C = 0 は文字ツイストでも成り立つ（Z/2 -> Z は零写像）。eps_blocks は blocks.blocks の係数系を psi に取り替えたもので、C=0 を毎次数で再確認する"
artifacts:
- path: research/experiments/w3q-character-twist-20261216/twist.py
  role: solver
  note: "characters（F_2 線形代数で Hom(H,{+-1}) を完全に列挙）、eps_coefficients / eps_bundle / eps_blocks（psi ツイストした係数系）、gates_eps（round 107 のゲートを psi 判定に一般化）、witness（手計算複体）、掃引"
- path: research/experiments/w3q-character-twist-20261216/test_twist.py
  role: verifier
  note: "統制26件。手計算4複体との一致、ツイストが空虚でないこと、liveness の反転、4盤全ての指標数（2,2,1,2）と Sylow2 の8個、指標群が積で閉じること、生成元×全群での乗法性（標本でなく厳密）、制限が指標であること、係数鎖が実際に psi-同変であること、eps=1 が round 107 の公開行と全5複体で一致すること、位数を壊すと stab_order が、指標を取り違えると psi_* が、不変列を壊すと im_t_not_L が、C ブロックを壊すと c_block_nonzero が、|H| を偽ると q_has_p_torsion が発火すること、ゲートが例外を投げても掃引が落ちず gate_error として記録されること、列を壊すと BoundaryOutsideCycles で落ちること、dead フラグが軌道単位であること。発火しうるゲート(1)(2)(3)(6)は抑制すると実際にテストが落ちることを変異で確認済み"
- path: research/experiments/w3q-character-twist-20261216/output/twist.json
  role: data
  note: "94行（52計算・42は widest>40 で skipped とサイズを記録）。各行の5複体の型、Q の成分位数、ねじれEuler対、走査数、失敗リスト。集計: failures 0、torsion_euler_checked 52、trivial_rows 18、twisted_rows 34、rows_with_dead 46"
- path: research/experiments/w3q-character-twist-20261216/analyse.py
  role: solver
  note: "README の比較表を再現する。指標ごとに C^H, C_H, Q が変わる行の同定、H_*(Q) に現れる位数と素数の集合、stabiliser 位数の集合、ツイストで Q が消える行・作られる行"
- path: research/experiments/w3q-character-twist-20261216/output/brief.md
  role: log
  note: "opencode に渡した自己完結の brief（Frobenius 相互律の3つの下位質問、t_eps の4つの主張、ねじれEuler積、C_2 の手計算例）"
- path: research/experiments/w3q-character-twist-20261216/output/oc-muse.txt
  role: log
  note: "muse-ember-1.1-free の独立検証。Ind_S^H Z_{sgn_O} の同型を明示的に書き、左右の随伴を場合分けし、Z/2 しか出ない理由を関係式の係数が {0,±2} であることから示し、手計算4複体を再現し、2(d) を C_2 の自明作用の1頂点で反証した"
- path: research/experiments/w3q-character-twist-20261216/output/oc-deepseek.txt
  role: log
  note: "deepseek-v4.1-flash-free の独立検証。同型写像の逆を明示し、有限指数が右随伴性に効くことを確認し、同じく2(d) を反証して『全 stabiliser が自明』を正しい基準とした"
- path: research/experiments/w3q-character-twist-20261216/README.md
  role: source
  note: "定理（Frobenius 相互律と psi_O）、自由作用の正しい判定基準とその誤りの記録、動くもの／動かないものの表、H(3,4) の2つの盤の指標別の値、部分群格子のコスト frontier、限界、opencode の検証"
- path: research/experiments/w3q-character-twist-20261216/audit108/a1_characters.py
  role: verifier
  note: "独立監査役による指標数の別経路計算。生成元の交換子の正規閉包 H' を作り、A = H/H' について |Hom(H,{+-1})| = |{h : h^2 in H'}|/|H'| で数える。Cayley BFS も F_2 線形代数も使わない。16/16行で twist.characters と一致、0 不一致"
- path: research/experiments/w3q-character-twist-20261216/audit108/a2_brute.py
  role: verifier
  note: "eps_blocks を定義から作り直して比較する第2実装。符号付き置換行列 M_k(h)、C^H_eps を M_k(h)-eps(h) の共通核として（各生成元の固定と Q-rank と生成行列の Smith 形で飽和を確認）、C_{H,eps} を関係格子の Smith 形として構成し、移送公式 sum_h eps(h)sgn(h,sigma)h sigma = |S|x_O も検査する。C_4 (4-cycle)・C_2 (triangle)・V_4 (tetrahedron) の全指標で一致"
- path: research/experiments/w3q-character-twist-20261216/audit108/a3_homology.py
  role: verifier
  note: "同じ第2実装の行列から H_*(C^H_eps) と H_*(C_{H,eps}) の Smith 不変量を次数ごとに出し、D.diamond の型と一致することを確認する"
- path: research/experiments/w3q-character-twist-20261216/audit108/findings.md
  role: log
  note: "監査報告と、その後の解決記録。監査は (i) 指標数の独立一致、(ii) eps_blocks の定義との一致、(iii) 偽の 2(d)、(iv) 空虚なゲートテスト5件（ゲート(1)(2)(4)(5)(6)(7)を削除しても20件が通る）、(v) row_for がゲートの例外を捕まえない潜在クラッシュを指摘した。解決側でテストを26件に作り直し、変異でゲート(1)(2)(3)(6)が実際に発火することを確認した"
- path: research/experiments/w3q-character-twist-20261216/run.log
  role: log
  note: "掃引の実行ログと集計"
---

# 文字ツイスト: 5複体は自明指標の1スライスにすぎない

## 命題

`H` を有限群、`C` を各次数が `k`-単体の上で自由な鎖複体とし、向き付きの規約

```
h . sigma = sgn(h, sigma) * h sigma        sgn(h,sigma) = h が sigma の頂点に誘導する置換の符号
```

で `ZH`-加群とみなす（この規約で単体的微分は `H`-同変になる。round 88 以降の規約）。
軌道 `O` に対し `sigma in O`、`S = Stab_H(sigma)`、`sgn_O: S -> {+-1}`、`s |-> sgn(s,sigma)`
とおく。`S` は `sigma` の頂点集合を置換するので `sgn_O` は指標である。このとき
`Z.O = Ind_S^H Z_{sgn_O}`（明示的同型 `Phi(h (x) 1) = h . sigma`）であり、
有限指数部分群への誘導が制限の左右両随伴であることから、任意の `eps: H -> {+-1}` と
`psi_O = eps|_S * sgn_O` に対して

```
(Z.O)^H_eps    =  Hom_{ZS}(Z_eps, Z_{sgn_O})  =  Z     (psi_O = 1)
                                              =  0     (それ以外)
(Z.O)_{H,eps}  =  Z_{sgn_O} (x)_{ZS} Z_eps    =  Z     (psi_O = 1)
                                              =  Z/2   (それ以外)
```

で、他はない。不変側は `f(1) = m` が `eps(s)m = sgn_O(s)m` を満たす必要から、coincidence
しなければ `m = 0`。余不変側の関係式は `(sgn_O(s) - eps(s)) xi = 0` で係数が `0` か `±2`
だから `I ⊆ 2Z`、よって `Z` か `Z/2` で、`Z/4` は出えず `xi = 0` も強制されない。

**系.** `t_eps(x (x) 1) = sum_h eps(h)(h . x)` は well-defined な鎖写像で、軌道の上では
`Z --x|S|--> Z`（psi-live）または `Z/2 --0--> 0`（psi-dead）。したがって

```
Q_eps = C^H_eps / im t_eps = (+)_{psi-live O} Z/|Stab_O|,   im t_eps = diag(|Stab_O|)
```

であり、`t_eps` が同型なのは**全ての単体 stabiliser が自明**なときに限る（作用が自由）。
live であることだけでは足りない: `|S| > 1` の live 軌道は `|S|` 倍で写る。

## 対象範囲

* 上の命題は有限群と、単体の上の置換加群（向き付き作用）からなる有界複体に対するもの。
  一般の自由 `ZH`-加群複体には軌道分解が無く、何も言わない。
* 系の「自由なときのみ同型」は `t_eps` についての主張で、ホモロジーが無ツイストだと
  いう主張ではない。`H(3,4)` のように至る所に大きな stabiliser がある盤でも
  `H_*(C^H_eps)` は指標で変わる。

## 根拠

1. **証明**（上記）。軌道和因子・両随伴・関係式の3点で閉じる。`eps = 1` で round 88 の
   dead orbit に戻る（`sgn_O` が stabiliser 上非自明 $\Leftrightarrow$ dead）。
2. **有限計算** 52行（自明指標18、ツイスト34）。ゲート失敗 0、ねじれEuler積は52行全てで
   一致。`C_H` と `Q` は指標が2つ以上ある10行のうち **10行すべて**で変わり、`C^H` は6行で
   変わる。
3. **回帰** `eps = 1` は round 107 の公開行（`output/diamond.json`）と5複体すべてで
   一致する。これが新コード経路の主たるゲート。
4. **独立検証** `opencode` の `muse-ember-1.1-free` と `deepseek-v4.1-flash-free` が
   それぞれ命題と系 (a)--(c) を証明し、`C_2` の手計算4複体を再現し、
   「`t_eps` が同型 $\Leftrightarrow$ 全軌道 live」という当初の主張を同じ witness で
   独立に反証した。指標の完全列挙は2実装（BFS 再走査版と `F_2` 線形代数版）で一致。
5. **監査** 独立監査役が別経路（生成元の交換子の正規閉包と
   $|Hom(H,\{\pm1\})| = |\{h : h^2 \in H'\}|/|H'|$）で指標数を再計算し16/16一致、
   さらに $C^H_eps$ を $M_k(h)-eps(h)$ の共通核として、$C_{H,eps}$ を関係格子の Smith 形
   として定義から作り直し、$C_4$（4-cycle）・$C_2$（triangle）・$V_4$（tetrahedron）の
   全指標で鎖群とホモロジーが次数ごとに一致した。監査は本項の欠陥3件
   （偽の 2(d)、部分群の指標を全群から制限した重複行、空虚なゲートテスト5件）を指摘した。

## 動くもの、動かないもの

動かない: `Q_eps` の成分位数は `|Stab_O|`（psi-live 軌道）で `|H|` を割るから、
`p ∤ |H|` で `Q_eps (x) Z_(p) = 0`、したがって K2114 の `|H|` 可除性と K2420 の局所化は
**全指標で**成り立つ。動く: 微分とホモロジー。旗艦行では

```
H(3,4)/M/G   eps=1     H_0(C^H)=Z, H_4(C^H)=Z/6, H_4(L)=Z/9, H_*(Q)=Z/1152, Z/6(4), Z/9(5)
             eps=sign  H_0=0, H_4=0, H_2=H_5=Z/3, H_4(L)=0, H_7(L)=Z/9, H_*(Q)=Z/3(2,3,5,6), Z/9(8)
H(3,4)/delta/G eps=1   H_0(C^H)=Z, H_4(C^H)=Z/30
             eps=sign  H_0=0, H_4=0, H_2=Z/3, H_6=Z
```

`Z/9` は消えず次数4から次数7へ移る。`Z/6` と `Z/30` は次数4の自明指標に固有で、
`3` は `|Stab_O| = 18 = 2·3^2` に由来する。自由部分も指標に依る（`delta` 側は次数6に
`Z` を得て、doily は `H_0(C^H) = Z` を失う）。`GQ(2,4)` の Sylow-2 行では `Q_eps` に
`Z/8`, `Z/128` という K2142 の範囲外の非初等ねじれが現れる。

## 限界

* `H_*(Q_eps)` は有限計算であって幾何の導出ではない。どの `Z/|Stab_O|` が生き残るかは
  指標で決まるが、`d^H` の成分（round 107 の `d^H_5[0][1] = -3` の `3` の由来）は依然
  導出していない。ツイストはその問いを鋭くするだけで易しくしない: その成分は
  `|O| A[W][O] / |W|` であり、`|O|` も `A` も `eps` で変わる。
* ゲートの内訳を明示する。liveness（段3）は各軌道代表で全群を走査して再判定する。
  段(1) `im t_eps = L_eps`、段(2) `C = 0`、段(6) `|H|`-素数の局所化、段(3) は
  抑制すると実際にテストが落ちる（発火しうる）。段(4) `Q` の自由部分、段(5) `D` の
  奇数ねじれ、段(7) ねじれEuler不一致は**構造的**で、模型自体が壊れない限り発火しえず、
  検査済みとは主張しない。
* ねじれEuler積は有限アーベル群の有界複体なら常に成り立つ恒等式で、しかも段(7)の右辺は
  `meta["q_orders"]`（= `|H|/|orbit|`、段(3)が独立に再導出する量）から作る。よって
  `q_orders` と `exact_homology` の簿記整合性の検査であって、軌道和因子定理の
  証拠ではない。
* `d^2 = 0` は `H(3,4)` で自明指標でも sign 指標でも空虚なまま。
* 94行のうち42行は予算外（widest>40）で、サイズを記録して残す。しかもその42行は
  体系的に大きな2-群の行（`W(3,3)` と `H(3,4)` の Sylow2、軌道数192--333）であり、
  ツイストが最も働くはずの行がまさに落ちている。計算できた行は全て軌道数の小さい行
  なので、指標依存の知見は複体が小さい範囲で確立したものと読む。`W(3,4)`, `H(3,9)`,
  `q >= 5` は未着手。`PSp(4,3)` の盤は指標が1つしかないのでツイストが空虚。
* 部分群格子は測って捨てた: 厳密 Smith 形は widest 次数の `K`-軌道数（ほぼ `#faces/|K|`）
  を必要とし、`H(3,4)` の `C_2` で 17,237、`W(3,3)` の `C_2` で 6,912、`GQ(2,4)` の `C_2`
  で 645 に対し、全群では 1--7。格子の上は安く下は高いという逆順なので、格子はコスト
  frontier としてサイズ付きで記録し、軌道分割を再利用できる指標の軸を選んだ。
