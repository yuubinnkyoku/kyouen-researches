---
id: K1978
title: "E3パターン分解の構造補題: (R) 全分岐点で r² ≡ 9w² (mod C)（gcd(C,pq)=1は原始性から証明可能）、(漏れ無性) T2/T3により各被覆単位は点ごとに片側を完全被覆し、パターン β（r ≡ βw mod C）は被覆単位ごとの ±3 のCRT組み合わせ（v₂(C)=1時は2リフト）で過不足なく列挙（8|pqとなる分岐は110中0、max v₂(pq)=2）、(T4') 実効単位数 ≤ 1 の分岐はneither不可能（不可能分岐がT4の8から15へ拡大、新規7分岐はすべて C=2·奇素数冪型: s⁺ ≡ s⁻ (mod 2) なので2は両側を割り独立被覆単位にならない）、(S1/S2/S3) パターンPell方程式 X² − 4aL·bL·C²·t² = N_β = 4(aL−bLβ²)cL の局所合同式 x² ≡ N_β は mod aL は x = 2β·bL·r₀（種点の分岐方程式から一行）、mod odd(bL) は x = 4C²·i（i = w₀、i² ≡ −1 mod odd(pq)）、mod C² は v_ℓ(N_β) ≥ 3k ≥ 2k（ℓ^k‖C、β² ≡ 9 mod ℓ^k を使用）で、それぞれ構造的に常に可解"
kind: proposition
status: proved
topics: [circle-4, branch-structure, master-equation, flip-dichotomy, census, pell-equation]
aliases: [lemma R, effective unit refinement T4-prime, pattern decomposition leak-freeness, local solvability lemmas S1 S2 S3]
relations:
- type: extends
  target: K1975
  note: T4の不可能条件を実効単位数で精緻化（T4'）: v₂(C)=1の2は独立被覆単位ではなく、単位数は奇素数冪単位数（+2^t, t≥2）。T4の8不可能分岐はすべて実効単位数≤1と再分類され、C=2·奇素数冪型7分岐が新規追加。パターン分解の漏れ無性はT2（奇素数冪の片側完全被覆）とT3（2部付値）が直接の根拠
- type: related
  target: K1977
  note: T4'により95候補分岐が確定し、K1977のpos(89,17)（実効単位2つ: 8と9）は候補に残る。S1/S2/S3によりK1979の局所可解性センサスの結果（全リフト可解）が構造的必然であることが説明される
- type: related
  target: K1974
  note: 補題Rはmain/flip統一判定（C|s±）の下での分岐点の普遍合同式で、被覆単位解析の基盤
- type: related
  target: K1947
  note: gcd(C,pq)=1（110/110）と v₂(pq) ≤ 2（max=2、8|pqは0分岐）は110分岐表上の有限検証。T4の8|pqケースは空であることが確定
artifacts:
- path: research/experiments/e3-neither-patterns-20261209/scripts/e3_neither_patterns.js
  role: verifier
  note: analysisステージ（S0入力ピン・S1補題R+census較正・S2 T4'分類・S3パターン局所可解性センサス+S1/S2/S3構造検証・S5 pos(89,17)深掘り・S6チャンク計画）。TOTAL_BAD=0、2回実行byte-identical
- path: research/experiments/e3-neither-patterns-20261209/output/run1/analysis.log
  role: log
  note: S1: 補題R 336キー全点・gcd(C,pq)=1 110/110・max v₂(pq)=2。S2: 不可能15分岐のC因数分解と実効単位。S3: 756割当・808リフト・S3=600/600 S1=600/600 S2=600/600
- path: research/experiments/e3-neither-patterns-20261209/README.md
  role: derivation-record
---

# E3 パターン分解の構造補題（K1978）

## 補題R（分岐点の普遍合同式）

**命題**: 110原始分岐（K1947）のいずれかのラベル形分岐方程式
aL·w² − bL·r² = cL の全整数点 (w,r) で r² ≡ 9w² (mod C)。

**証明**: mod C で aL = 9pq ± 2C² ≡ 9pq、cL = ∓2C² ≡ 0。分岐方程式より
pq·(9w² − r²) ≡ 0 (mod C)。原始性から gcd(C,pq)=1:
共通素因数 ℓ が C = |p−q| [pos] と pq を割れば ℓ|p, ℓ|q となり gcd(p,q)=1 に矛盾、
C = p+q [neg] の場合も同様（ℓ=2 では「C=p+q 偶 かつ pq 偶」は p,q とも偶のみで
gcd に矛盾し、p,q とも奇なら pq は奇で前提が成立しない）。よって 9w² ≡ r² (mod C)。□

機械検証: census 668行（336キー）全点、10×窓発見412点全点で検証（TOTAL_BAD=0）。

## パターン分解の漏れ無性

分岐点のパターンを β（r ≡ β·w (mod C) を満たす mod C の類）で記録する。
K1975 T2（各奇素数冪単位 u = ℓ^k‖C は s⁺ か s⁻ の片側を完全に割る）と
T3（2^t, t≥2 も 8∤pq なら片側を被覆）により、各被覆単位は点ごとに必ず片側を
割る: u|s⁺ なら β ≡ −3 (mod u)、u|s⁻ なら β ≡ +3 (mod u)。
よって実現されうるパターンは被覆単位ごとの ±3 の符号選択（2^k 通り）のCRT像で
尽くされる。v₂(C)=1 のときは 2 が s⁺s⁻ の片側だけを割ることはなく
（s⁺ ≡ s⁻ mod 2）、mod 2 の自由度として β と β+odd(C) の2リフトが現れる。
T4の漏れケース 8|pq となる分岐は110中0個（v₂(pq) ≤ 2、max=2）で、
パターン列挙は110分岐すべてで漏れがない。

## T4'（実効単位精緻化）

**命題**: 被覆単位（奇素数冪 ℓ^k‖C、および 2^t (t = v₂(C) ≥ 2)）の個数が
**1以下の分岐は neither 点を持たない**（全点が main か flip の少なくとも
一側で有効）。

**証明**: v₂(C)=1 のとき s⁺ = r+3w と s⁻ = r−3w は 6w 違いで同奇偶。
T3より v₂(s⁺s⁻) ≥ 1（v₂(pq) ≤ 2）なので両側偶、すなわち **2 は両側を割る**。
よって奇単位 u が割る側には自動的に 2·u = C の因数が乗り、C|s⁺ または C|s⁻。
単位数≥2でも片側に偏れば有効だが、単位数≤1なら偏りは必然。
v₂(C)=0 のときは単数そのものが片側を完全被覆（T2/T3）。□

**帰結**: 不可能分岐は15（旧T4の8 + 新規7）。新規7分岐はすべて
C = 2·奇素数冪型（v₂(C)=1 で2が独立単位にならない）:
neg(25,13) C=38=2·19、neg(29,17) C=46=2·23、neg(53,41) C=94=2·47、
neg(65,41) C=106=2·53、neg(277,145) C=422=2·211、neg(3977,2105) C=6082=2·3041、
neg(1368457,710905) C=2079362=2·1039681。
旧8: pos(2,1) C=1、neg(1,1) C=2、neg(5,4) C=9、neg(52,29) C=81、
neg(436,293) C=729、pos(25,2) C=23、pos(16690,593) C=16097、pos(257,34) C=223。
残り **95分岐がneither候補**。

## 補題S1/S2/S3（局所可解性の構造）

パターン β の点では r = βw + Ct（t ∈ Z）。分岐方程式への代入で
Pell形 X² − Δ·t² = N_β、ただし X = 2(aL−bLβ²)w − 2bL·β·C·t、
Δ = 4aL·bL·C²、N_β = 4(aL−bLβ²)cL。整数解の必要条件として
x² ≡ N_β (mod m)（m | Δ の各素因数冪）がある。

- **S3 (mod aL)**: x = 2β·bL·r₀ が常に解。種点 (w₀,r₀) の分岐方程式
  bL·r₀² + cL = aL·w₀² から x² − N_β = 4aL(β²·bL·w₀² − cL) ≡ 0 (mod aL)。□
- **S1 (mod odd(bL))**: 種点で aL ≡ ±2C²、cL = ∓2C² より
  w₀² ≡ −1 (mod odd(pq))（gcd(C,pq)=1、奇部で2可逆）。
  x = 4C²·i（i = w₀ mod odd(pq)）とすると x² ≡ −16C⁴ ≡ N_β (mod odd(bL))
  （N_β ≡ 4aL·cL ≡ −16C⁴）。□
- **S2 (mod C²)**: β ≡ ±3 (mod ℓ^k) より aL−bLβ² ≡ pq(9−β²) ± 2C² ≡ 0
  (mod ℓ^k)。よって v_ℓ(N_β) ≥ k + 2k = 3k ≥ 2k で N_β ≡ 0 (mod ℓ^2k)、
  x = 0 が解。□

よって mod aL・mod odd(bL)・mod C² の局所合同式は**どの分岐・どのパターンでも
構造的に可解**（K1979のセンサス結果の説明）。neither の非存在は局所合同式では
証明できず、大域（Pell軌道）問題である。

## 機械検証（e3-neither-patterns-20261209）

- 補題R: census 336キー全点 + 10×窓412点全点、TOTAL_BAD=0。
- gcd(C,pq)=1: 110/110。max v₂(pq)=2（8|pq は0分岐）。
- T4': 不可能15 / 候補95 の分類表（C因数分解つき）。
- S1/S2/S3: 95候補の混合リフト600/600で等式検証（純粋パターンは自明）。
- 決定論的、2回実行byte-identical（MANIFEST-sha256.txt 参照）。

## エピステミック状態

- R・漏れ無性・T4'・S1/S2/S3 は紙証明つき全称命題（本項目の証明が正本）。
  機械検証は補強であって証明の代替ではない。
- v₂(pq) ≤ 2・gcd(C,pq)=1 の110分岐での検証は有限確認（一般原始分岐では
  gcd(C,pq)=1 は上の証明で全称成立、v₂(pq) は一般には非有界）。
- 11×11 空盤は UNKNOWN（本項目は消費しない）。
- check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・慣例開示）。

## 次の課題

- 95候補分岐のneitherの大域判定: Pell方程式 X² − 4aL·bL·C²·t² = N_β の
  各パターンの解の存在・軌道の窓内外分布（局所可解性は全体で可解だった）。
- T4'の逆: 実効単位数 ≥ 2 で必ず neither が実現するか（pos(89,17) は実現例、
  他94分岐では10×窓内で未発見 → 窓外か非存在かは open）。
