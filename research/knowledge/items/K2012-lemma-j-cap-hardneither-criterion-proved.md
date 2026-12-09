---
id: K2012
title: "補題J（blocked側cap）: 補題A/Bの被覆深さℓ^{2k−j}と 6w = s⁺−s⁻・2r = s⁺+s⁻ の組み合わせにより、奇単位は決定されていればblocked側が決して ℓ^k に達しない（K1994系Eのsoft分類2件を正誤: ℓ≡1 mod 4・j=0 と t=2・j=0 は実現点では常にhard）。2単位のsoft性は j=t−1 ちょうど。系F″（両側cap-hard基準: 各側にsoft 2単位でない決定単位が1個あればhard-neither類）と命題G″（C奇数 ⟹ 全MIXED類hard-neither・完全還元、≡3 mod 4条件は不要）、系I（PURE類validity律: PURE0⟹both、hard単位ありのPURE+1⟹ちょうどflip/PURE−1⟹ちょうどmain、MIXED類はboth点を実現しない、neither点はMIXED類のみ）"
kind: proposition
status: proved
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, neither]
aliases: [Lemma J blocked-side cap, cap-hardness, Corollary F-double-prime, Proposition G-double-prime, Corollary I PURE validity law, K1994 Corollary E erratum]
relations:
- type: depends_on
  target: K1994
  note: 補題A（奇単位）・補題B（2単位）の被覆深さ ℓ^{2k−j}（σ=+1 なら s⁻ 側）と v_ℓ(aL)=0・j=min(v_ℓ(w),v_ℓ(r)) 構造が補題Jの前提
- type: depends_on
  target: K1996
  note: 補題A'（ℓ=3 単位: 決定なら j∈[1,k−1]・blocked側付値は j ちょうど）により奇単位のcap-hard性は ℓ=3 も含む
- type: extends
  target: K1994
  note: 系Eのsoft分類2件（j=0・ℓ≡1 mod 4、t=2・j=0）は実現点では起こり得ないことの正誤（本文§2）。系F（全決定単位hard）を両側cap基準 系F″ へ精密化
- type: generalizes
  target: K1998
  note: 命題G″は命題Gの条件「C奇数かつ全素因数≡3 mod 4」から「C奇数」のみを残し一般化（ℓ≡1 mod 4 の奇素因数があっても全MIXED類はhard-neither）
- type: related
  target: K1992
  note: e4閾値PASS分岐3つ（neg(2137,1220)/neg(46804,28013)/pos(8753,850)）が命題G″の条件（C奇数）でall-hardになる構造的説明
- type: related
  target: K1999
  note: e7センサスのhard計数16,646はK1994系E基準（保守側）。K2013がcap基準の計数39,390・all-hard 40分岐へ更新
artifacts:
- path: research/experiments/e8-sharpened-hardneither-20261209/scripts/e8_sharpened_hardneither.js
  role: verifier
  note: S8bで命題G″（C奇数40分岐すべてcap-all-hard・違反0）とF″直接検査（実現点56点すべてneither・違反0）、S9で精密系Iクロス表（定理保証セルは違反でbad、違反0）を機械検証
- path: research/experiments/e8-sharpened-hardneither-20261209/README.md
  role: derivation-record
---

# 補題J（blocked側cap）と系F″・命題G″・系I（K2012）

## 0. 設定

K1994/K1996/K1998の設定を引き継ぐ。分岐 (sign, p, q)、C = p ∓ q > 0、
gcd(C, pq) = 1。単位は C = 2^t·∏ℓ^k の各素数冪。s⁺ = r + 3w、
s⁻ = r − 3w。z類 (g, z)、j = v_ℓ(g)、決定単位は j < k で σ ∈ {±1} が
決まる単位。補題A（奇 ℓ ≠ 3）/補題B（2単位・pq奇数）/補題A'（ℓ=3）の
被覆深さ: σ = +1 ⟹ ℓ^{2k−j} | s⁻、σ = −1 ⟹ ℓ^{2k−j} | s⁺。
「blocked側」とは被覆されない側（σ=+1 なら s⁺ = main側、
σ=−1 なら s⁻ = flip側）。scooped分岐（95候補では全分岐）では全単位が
補題のスコープ内。

## 1. 補題J（blocked側cap）

**補題J.** ℓ^k ‖ C を補題Aスコープの奇単位（ℓ ≠ 2, 3）とし、
j = v_ℓ(g) < k（決定単位）とする。このとき類の任意の実現点において
blocked側の付値は k 未満、すなわち σ=+1 なら v_ℓ(s⁺) ≤ k−1、
σ=−1 なら v_ℓ(s⁻) ≤ k−1。

**証明.** σ=+1 とする（σ=−1 は対称）。補題A(b)より v_ℓ(s⁻) ≥ 2k−j ≥ k+1
（j ≤ k−1）。もし v_ℓ(s⁺) ≥ k と仮定すると、s⁺−s⁻ = 6w・s⁺+s⁻ = 2r より

  v_ℓ(6w) ≥ min(v_ℓ(s⁺), v_ℓ(s⁻)) ≥ k,   v_ℓ(2r) ≥ k.

ℓ ∤ 6, 2 なので ℓ^k | w かつ ℓ^k | r。補題Aより v_ℓ(aL) = 0 なので
j = v_ℓ(g) = min(v_ℓ(aL·w), v_ℓ(r)) = min(v_ℓ(w), v_ℓ(r)) ≥ k、
j < k に矛盾。□

**2単位版.** 2^t ‖ C（補題Bスコープ・pq奇数）、j < t とする。
blocked側が 2^t に達する（v₂(blocked) ≥ t）のは j = t−1 のとき、
かつそのときに限る。

**証明.** σ=+1 とすると被覆側 v₂(s⁻) ≥ 2t−j ≥ t+1。もし v₂(s⁺) ≥ t なら
v₂(6w) ≥ t（1 + v₂(w) ≥ t）とかつ v₂(2r) ≥ t（1 + v₂(r) ≥ t）。
よって v₂(w) ≥ t−1 かつ v₂(r) ≥ t−1、v₂(aL) = 0 より
j = min(v₂(w), v₂(r)) ≥ t−1。j < t と合わせて j = t−1。
逆に j = t−1 のとき v₂(blocked) = t ちょうどが実現する
（(0.4) と j ≥ 1 ⟹ w 偶数 ⟹ v₂(w²+1) = 0 より v₂(blocked) ≤ t、
e8観測で t=2, j=1 ⟹ 2、t=3, j=2 ⟹ 3）。t=2, j=0 は上の論法で
v₂(blocked) ≥ 2 が j ≥ 1 を強制し不成立、常にhard。t=1 は j=0=t−1 で
genuinely soft（v₂(blocked) ≥ 1 は 6w・2r の因子2から自動）。□

**cap-hard性の分類（hardOfCap）.** 決定単位について:
- 奇単位（ℓ ≠ 3 は補題J、ℓ = 3 は補題A'（blocked側付値は j ちょうど））:
  **常にhard**（j と ℓ mod 4 によらない）。
- 2単位: **hard ⟺ t ≥ 2 かつ j ≤ t−2**、soft ⟺ j = t−1。

## 2. K1994系Eへの正誤

K1994系Eは「j = 0, ℓ ≡ 1 (mod 4): w² ≡ −1 (mod ℓ^k) が起こり得、soft」
「t = 2 は j = 0 のとき w の偶奇に依存（点依存）」としていた。補題Jにより
いずれも実現点では起こり得ない:

- ℓ ≡ 1 (mod 4), j = 0 の脱出 v_ℓ(s⁺) ≥ k は ℓ^k | w を強制し、
  v_ℓ(w²+1) ≥ k−j ≥ 1 と矛盾（ℓ | w なら v_ℓ(w²+1) = 0）。
- t = 2, j = 0 の被覆到達は j ≥ 1 を強制し矛盾。

よってこの2件はsoftではなく常にhard。系Eのhard判定
（ℓ≡3 mod 4 または j ≥ 1、2単位 t≥3 かつ j ≤ t−2）は保守側であり、
系Eに基づく従来の計数（e7: hardF = 16,646）は下界だった。
系Eのsoft概念が実現するのは 2単位 j = t−1 の場合のみ。
（本正誤はK1994の補題A/B・命題・系D・系Fには影響しない。
系Fの主張「全決定単位hard ⟹ hard-neither類」はそのまま正しい。）

## 3. 系F′・系F″（両側基準）

**系F′（両側hard基準）.** scooped分岐のMIXED類が、σ=+1側に
K1994系E意味でhardな決定単位を1個以上、かつ σ=−1側に1個以上持つならば
hard-neither類である。

**系F″（両側cap-hard基準）.** 同様に、各側に cap-hard でない決定単位が
1個以上なければならない、すなわち: σ=+1側の決定単位のうち
soft 2単位（j=t−1）でないものが1個以上 ∧ σ=−1側も同様、ならば
hard-neither類である。分岐は2単位を高々1個しか持たないので、
F″-softな側とは「その側の決定単位が 2単位 j=t−1 ただ1個」の側である。

**証明（F″、F′は同様）.** 実現点 (w, r) を取る。cap-hard な σ=+1 決定単位
ℓ^k は main 側をブロックする: 奇単位は補題J/A'、2単位 j ≤ t−2 は
(0.4) より v₂(s⁺) ≤ 1+j+v₂(w²+1) で、j ≥ 1 ⟹ w 偶数 ⟹ ≤ 1+j ≤ t−1 < t、
j = 0 は t = 2 なら2単位版cap、t ≥ 3 なら ≤ 2 < t。対称に cap-hard な
σ=−1 単位が flip 側をブロックする。MIXED類は両符号の決定単位を持つので
C ∤ s⁺ かつ C ∤ s⁻、点はneither。□

系F（K1994、全決定単位hard）と系F′は系F″の特別の場合
（K1994系Eのhard ⟹ cap-hard）。

## 4. 命題G″（C奇数 ⟹ all-hard）

**命題G″.** C が奇数（t = 0）ならば、当該分岐のすべてのMIXED類は
hard-neither類である。特に（K1996系D' と合わせ）

  大域neither自由 ⟺ すべてのMIXED類が未実現（完全還元）。

**証明.** C 奇数より2単位は存在せず、決定単位はすべて奇素数冪で
cap-hard（§1）。MIXED類は両符号を持つので系F″の仮定を満たす。□

K1998命題Gの条件「全素因数 ≡ 3 (mod 4)」は不要になる
（命題G″は命題Gの一般化）。e8機械検証: 95候補中の奇C分岐40個すべて
cap-all-hard、違反0（K2013）。これにより all-hard（完全還元目標）は
21分岐から**40分岐**へ増える。

## 5. 系I（PURE類validity律）

**系I.** scooped分岐において、PURE類の実現点は:

(i) **PURE0**（全単位neutral・j ≥ k）: すべて **both**
（補題A/B(a)・A' のneutral被覆 ℓ^k | s⁺ かつ ℓ^k | s⁻）。

(ii) **PURE+1**（全決定単位 σ=+1）で cap-hard な決定単位を1個以上持つなら
**ちょうど flip**。flip側は全単位で被覆（決定単位は深さ 2k−j ≥ k+1、
neutral単位は両側）で C | s⁻、main側は cap-hard 単位がブロック。
**PURE−1** は対称に **ちょうど main**。

(iii) PURE+1 で決定単位が soft 2単位（j=t−1）ただ1個（cap-open）なら
flip|both（main側は原理的に到達可能）。PURE−1 は対称に main|both。
e8有限観察: cap-open PURE類は全列挙で 692 + 692 類、窓内実現 9 + 9 類、
その実現点はすべて both（146 + 146 点）。

(iv) **MIXED類はboth点を実現しない**（証明: MIXED類は σ=+1 と σ=−1 の
決定単位を持ち、それは相異なる2単位なので少なくとも一方は奇単位、
ゆえに cap-hard で自分の側をブロックする）。

**系（K1994系Dの精密化）.** neither点の類はMIXEDに限る
（K1994系Dの証明と同様、C ∤ s⁺ より σ=+1 以外の blocker は
neutral/σ=−1 と矛盾）。

## 6. エピステミック状態

- 補題J・2単位版・系F′/F″・命題G″・系I(i)(ii)(iv) は紙証明（proved）。
- 系I(iii) の cap-open 場合の both性（v₂(blocked) = t ちょうどの普遍性）は
  有限観察のみ（一般主張しない）。cap-open 類が main 点を実現する可能性は
  排除していない。
- 95分岐への適用・計数（hardF″ = 39,390、all-hard 40分岐・新規19、
  直接検査違反0）はe8キットによる有限計算（K2013）。
- all-hard分岐の「大域neither自由 ⟺ 全MIXED類未実現」は還元であり
  大域neither自由の証明ではない（実現判定は長期レーン）。
- 11×11空盤はUNKNOWN（消費しない）。verdicts不消費。
  WIN/LOSS裁定はchain ownerのみ。
