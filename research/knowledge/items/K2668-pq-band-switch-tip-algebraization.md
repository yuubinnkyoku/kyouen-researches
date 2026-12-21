---
id: K2668
title: "定理 PST（PQ 帯の (p,q) 半角代数化: 7 条件多項式（E2 のみ線形、他は a(p)(q²−1)+b(p)q 形で根の積 −1）+ 普遍補題 Res_q(F,G) = −(a_F b_G − b_F a_G)²・シジー 2 本（15 ペア機械検証・手証明 3 行）+ 3 切替点の厳密 Sturm 認証（σ1: 5p⁴+18p²−3 = 0・published 25t⁴−6t²−15 は (1−p²)⁴ 倍で (5u²+18u−3)(−3u²+18u+5) と厳密因数分解され余因子は (0,1) に根なし、σ2: 3p⁴+2p³−2p²+2p−1 = 0、σ3: 4p³−5p²−4p+3 = 0、s1 = 0.689017323/0.818705715/0.837873969）+ 新規 2 条件 E4: 2x4 = h2+h3（下端 σ3〜s1*）・B: 2x2 = h4+h3（killer 上端 σ2〜s1*・published 0.82 スライス高端の正体）+ 帯 tip の完全代数化 2 独立ルート（det(T1,T2) = 2(p³+p²+p−1)・det(E4,B) = 2(p−2)(p³+p²+p−1)、s1* = s1³+2s1²−2 の唯一実根 = 0.839286755、s2*² は 4z³−8z²+6z−1 の根（resultant 4096(4z³−8z²+6z−1)²））+ **erratum: published 帯 tip 0.838920650 は M=120 グリッド検出アーティファクト**（真の上限は s1*。0.8390〜0.8392867 に failure 実在、M=120 手順の正確な再現で 0.838920650 を再生成、帯幅 ~15(s1*−s1) < spacing ~7e-3 でグリッドが帯を消失）+ tip の慣習依存性（18 点多重集合では tip は failure、dedup 16 点では tip 自身は非 failure で帯は開・s1* は sup であって max ではない））"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
- pq-family
relations:
- type: depends_on
  target: K2662
  note: 残課題「killer 曲線（帯上端 s1 ≳ 0.81）と tip の代数的特徴づけ」を解決し、tip 0.838920650 は erratum 対象と確定（真の上限は s1* = 0.839286755...）。E1/E2/E3・pqedge.log スライス・spanmin モデルを引用し、新条件 E4/B・3 切替点・普遍補題・tip の 2 ルートを追加。E2/E3 切替点 s1x = 0.689017 は published 25t⁴−6t²−15 と厳密同値（σ1）と昇格
- type: related
  target: K2646
  note: 帯構造・「s1 > s1* で failure なし」は本項では数値検証どまり。全称証明は K2646 の C3 方式（2 変数セル完全列挙）が次段階候補であり、E4/B/E1/E2/E3 の (p,q) 多項式形はセル境界の厳密化に直接使える
artifacts:
- path: research/experiments/pq-switch-tip-1045z-20261219/scripts/pqswitch.py
  role: proof
  note: 検証本体（7 条件の cleared 方程式と登録形の一致・半角変換の float 検証・15 ペア resultant/シジー・Sturm 一意根・s1/s2 空間 resultant・tip 2 ルート・regime map 13×5・published 8 スライス再現・midpoint bracket ±1e-9・M=120 erratum 再現・no-failure scan・整数/Fraction 演算・stdlib only・決定的・2 回実行 byte 一致）
- path: research/experiments/pq-switch-tip-1045z-20261219/outputs/pqswitch.log
  role: evidence
  note: 全検証ログ（PQSWITCH OK・222 行・決定的）
- path: research/experiments/pq-switch-tip-1045z-20261219/proof.md
  role: proof
  note: 導出（半角分子表・7 条件の (a,b) 導出（E4 は全展開例）・普遍補題の 3 行証明・切替点・tip 2 ルート・z-cubic・erratum 機構・慣習依存性・エピステミック状態）
- path: research/experiments/pq-switch-tip-1045z-20261219/README.md
  role: doc
  note: 成果サマリ・何が厳密で何が数値かの明示
- path: research/experiments/pq-switch-tip-1045z-20261219/MANIFEST-sha256
  role: doc
  note: 全 4 ファイル sha256
- path: research/log/2026-12-19-pq-switch-tip-1045z.md
  role: log
  note: セッション記録
aliases:
- THEOREM PST (PQ band (p,q) algebraization, 1045z): with p = tan(alpha/2), q = tan(beta/2), every band edge/degeneration condition except E2 is a root-pair-reciprocal quadratic a(p)(q^2-1)+b(p)q = 0 with (E1: a=-p, b=3p^2-3) (E3: p, 1+3p^2) (E4: 1-2p, 2p^2+2p-2) (B: 1-p^2, 2+2p^2) (T1: p, 2) (T2: 1, 2+2p+2p^2); E2 (2x2=x1+x4) is linear: (p^2+3)q-2p = 0. UNIVERSAL LEMMA (hand proof + 15-pair machine check): for F = a_F(q^2-1)+b_F q, G = a_G(q^2-1)+b_G q, det = a_F b_G - b_F a_G: Res_q(F,G) = -(det)^2, a_G F - a_F G = -det q, b_G F - b_F G = det(q^2-1); the exact switch locus of any pair is the single polynomial det = 0. SWITCH POINTS (Sturm-unique root in (0,1)): sigma1 = E2 and E3: 5p^4+18p^2-3 = 0, s1 = 0.689017322998188 (the published 25t^4-6t^2-15, t = tan alpha, cleared by (1-p^2)^4, factors as (5u^2+18u-3)(-3u^2+18u+5), u = p^2, cofactor has no root in (0,1), so exact agreement in the canonical range); sigma2 = E3 and B: 3p^4+2p^3-2p^2+2p-1 = 0, s1 = 0.818705714785426; sigma3 = E1 and E4: 4p^3-5p^2-4p+3 = 0, s1 = 0.837873968787400; order sigma1 < sigma2 < sigma3 < s1*. NEW CONDITIONS: E4 (2x4 = h2+h3) is the low edge for sigma3 < s1 < s1*; B (2x2 = h4+h3, the killer) is the high edge for sigma2 < s1 < s1* (the previously unidentified 0.82-slice high edge in pqedge.log); both are the rung-3 column subset K = rungs [1,2,3,3,4]. TIP (two independent routes): det(T1,T2) = 2(p^3+p^2+p-1) (degeneration line alpha=2b meets the merged K-tie T2) and det(E4,B) = 2(p-2)(p^3+p^2+p-1) (low E4 branch and high B branch cross); p* = 0.543689012692076, s1* = 0.839286755214161 = the unique real root of s1^3+2s1^2-2 = 0 (exact resultant), s2* = 0.477656250512816, z = s2*^2 a root of 4z^3-8z^2+6z-1 (Res = 4096(4z^3-8z^2+6z-1)^2, exact); T1 = T2 = E4 = B = 0 at (p*,q*). ERRATUM: the published tip s1 = 0.838920650 is a grid-detection artifact, not the band end: failures exist at 0.8390/0.8392/0.83925/0.83928 (all above it), the exact M=120 procedure reproduces 0.838920650, and the mechanism is the band width ~15(s1*-s1) dropping below the M=120 grid spacing ~7e-3. CONVENTION SUBTLETY: the tip lies on the degeneration line (rung2 = rung4); under the 18-point multiset convention the tip realizes the merged K-tie (T2) and IS a failure, under the deduplicated 16-point convention the K witness collapses and the tip is NOT a failure (band open at the top, s1* is the supremum). NUMERIC (deterministic float model): band = [s2_E4(s1), s2_B(s1)] for sigma3 < s1 < s1*, E4/B curve crossing at s1* (diff 1e-16), midpoint failure bracket to +-1e-9, no failures found for s1 in {0.8394,...,0.95} on dense grids; regime map at 13 sample s1 values confirms all three switches; all 8 published pqedge.log slices reproduced by the new curve formulas.
---

# K2668: PQ 帯の (p,q) 半角代数化・3 切替点・帯 tip・tip の erratum

## 命題

半角座標 p = tan(α/2), q = tan(β/2)（0 < q < p < 1、sin = 2t/(1+t²)、
cos = (1−t²)/(1+t²)）で、共通分母 Dn = (1+p²)(1+q²) のもとで rung 座標の
分子はすべて Z[p,q] の整係数多項式である（帯域では α+β < π/2 が数値実証
済みなので h₃ = +cos(α+β)）。

**定理 PST-1（7 条件、厳密・機械検証）**: 帯の境界・退化条件は次の
7 多項式で、E2 以外はすべて「根の積 −1」の 2 次形式
a(p)(q²−1) + b(p)q = 0 に帰着する:

| 条件 | 幾何 | a(p) | b(p) | 役割 |
|---|---|---|---|---|
| E1 | 2x₄ = x₃ | −p | 3p²−3 | 下端（s1 < σ3） |
| E2 | 2x₂ = x₁+x₄ | （線形）(p²+3)q−2p = 0 | | 上端（s1 < σ1） |
| E3 | 2x₂ = x₃ | p | 1+3p² | 上端（σ1 < s1 < σ2） |
| E4 | 2x₄ = h₂+h₃ | 1−2p | 2p²+2p−2 | 下端（σ3 < s1 < s1*）新規 |
| B | 2x₂ = h₄+h₃ | 1−p² | 2+2p² | killer 上端（σ2 < s1 < s1*） |
| T1 | α = 2β | p | 2 | 退化線 rung2 = rung4 |
| T2 | 2x₂ = h₂+h₃ | 1 | 2+2p+2p² | 退化線上の合流 K-tie |

E4 と B は同一部分集合 K = rungs [1,2,3,3,4]（±h₃ ペア）の
span(K) = max(x₃ − min(x₁,x₂,x₄), max(h₁,h₂,h₄)+h₃) の x 側・h 側の
tie である。

**定理 PST-2（普遍補題、手証明 + 15 ペア機械検証）**:
F = a_F(q²−1)+b_F q、G = a_G(q²−1)+b_G q、det = a_F b_G − b_F a_G に対し

- Res_q(F, G) = −(det)²
- a_G F − a_F G = −det·q
- b_G F − b_F G = det·(q²−1)

証明（3 行）: F の根は r, −1/r（積 −1）。F(r) = 0 より r − 1/r = −b_F/a_F、
よって G(r)/r = a_G(r−1/r)+b_G = det/a_F。G(−1/r) = −G(r)/r² なので
Res(F,G) = a_F²·G(r)G(−1/r) = −(det)²。シジーは展開そのもの。
系: 2 条件の切り替わり跡は単一多項式 det = 0 で、すべてのペアワイズ
resultant は（符号を除き）完全平方。

**定理 PST-3（切替点・tip、Sturm 認証）**: いずれも (0,1) 内の根は
Sturm でちょうど 1 つ（分数端点・厳密）:

| 点 | 多項式 | p | s1 |
|---|---|---|---|
| σ1 = E2∧E3 | 5p⁴+18p²−3 | 0.399489416914319 | 0.689017322998188 |
| σ2 = E3∧B | 3p⁴+2p³−2p²+2p−1 | 0.520072913415584 | 0.818705714785426 |
| σ3 = E1∧E4 | 4p³−5p²−4p+3 | 0.542010238147186 | 0.837873968787400 |
| tip = T1∧T2 = E4∧B | p³+p²+p−1 | 0.543689012692076 | 0.839286755214161 |

σ1 と published 25t⁴−6t²−15（t = tan α = 2p/(1−p²)）は (1−p²)⁴ 倍で
(5u²+18u−3)(−3u²+18u+5)（u = p²）と厳密因数分解され、第 2 因子は
(0,1) に根を持たないため正準域で厳密同値（K2662 の s1x 昇格）。
tip への 2 独立ルート: det(T1,T2) = 2(p³+p²+p−1)（退化線と合流 K-tie
の交点）と det(E4,B) = 2(p−2)(p³+p²+p−1)（下端 E4 枝と上端 B 枝の
交点。p = 2 は (0,1) 外）。s1 座標では s1* は
**s1³+2s1²−2 = 0 の唯一実根**（Res_p(p³+p²+p−1, s1p²−2p+s1) =
4(s1³+2s1²−2)）。s2*² は **4z³−8z²+6z−1 = 0 の根**
（T1 代入で tip の 3 次式は q の 6 次式 q⁶+2q⁵−7q⁴+4q³+7q²+2q−1 に
なり、Res_q(6 次式, z(1+q²)²−4q²) = 4096(4z³−8z²+6z−1)²）。tip では
T1 = T2 = E4 = B = 0（多項式恒等式として厳密、数値 ~1e-16）。

**erratum（検出手順の再現は決定的）**: K2662 の帯 tip 0.838920650 は
M=120 グリッド検出のアーティファクトである。failure は
0.8390・0.8392・0.83925・0.83928（すべて published 値の上）に実在し、
published 検出手順（M=120 グリッド + band 存在の二分 [0.82, 0.85]）を
再実行すると 0.838920650 が再現される。機構: tip 近傍の帯幅
~15(s1*−s1) が M=120 spacing ~7e-3 を下回る時点でグリッドが帯を
見失う。真の上限は s1* = 0.839286755... である。

**tip の慣習依存性**: tip は退化線 α = 2β 上にある（rung2 = rung4）。
18 点多重集合慣習では tip 点は合流 K-tie（T2）を実現し failure。
dedup 点集合慣習（published pqedge.py の実装）では K witness は
5 点を必要として崩壊し、tip 点自身は failure ではない（gap = 0.602）。
この慣習では帯は上端で開集合であり、s1* は sup であって max ではない。
両慣習とも退化線の外では一致し、s1 > s1* の全テスト点で帯は空。

## 対象範囲

PST-1〜3・erratum の多項式部分は半角パラメータ化が有効な全 PQ クラス
（K2662 TPQ2 の正規化座標系）で厳密。ただし「これら 7 条件が帯を
尽くす」「s1 > s1* で failure が存在しない」「σ2 < s1 < s1* で
帯 = [s2_E4, s2_B]」は数値検証（決定的 float モデル・regime map
13×5・midpoint bracket ±1e-9・targeted scan・no-failure scan
0.8394〜0.95・published 8 スライス再現）であり、全称証明ではない。

## 現在の根拠

- 条件多項式: cleared 幾何方程式 = 定数倍 × 登録形（bivariate 整数
  係数、E4 は全展開を proof.md に記録）。
- 普遍補題: 手証明（proof.md）+ 15 ペアの Res = −det²・シジー 2 本を
  Bareiss resultant（整数/Fraction）で検証。
- 切替点・tip: Sylvester/Sturm（分数端点）で (0,1) 内根数 1 を認証、
  分数二分で 15 桁。s1/s2 空間 resultant は整数演算。
- erratum: published 手順の正確な再実行（決定的）で 0.838920650 を
  再現 + 帯幅/spacing 機構の数値確認。
- 決定性: seed 20261219 固定・2 回実行で outputs/pqswitch.log が
  byte 一致。spanmin 自己テスト 120 ケース（brute force と一致）。

## 限界

- 帯構造と tip 超過の非存在は数値どまり（競合部分集合の完全列挙に
  よる全称証明は長期レーンの root 証明。E4/B/E1/E2/E3 の (p,q) 多項式
  形は K2646 方式のセル境界厳密化に直接転用可能）。
- tip の failure/非 failure は点集合慣習（多重集合 vs dedup）に依存。
  両者を明記した。前回 probe の「tip で gap 4.4e-16」は多重集合慣習
  の浮動小数点挙動（rung2/rung4 の非衝突）だったことが確定。
- σ2/σ3 の s1 最小多項式（resultant で 16s1⁴−32s1³+48s1²+32s1−48・
  32s1³−24s1²−31s1+24 まで定数倍で既知）の Q 上既約性は未検討。
- Lean 形式化は未実施。
- 開示: check.py/build.py 未実施（repo checkout なし・慣例開示）・
  verdicts 不消費・11×11 空盤 UNKNOWN 不変。
