---
id: K3452
title: "J-PARITY-DUAL（全称・初等: j ≡ h (mod 2)。MASTER-LIN + K-DIV-H から 1 行: j·A1 + k(t+b) = (2k²−1)h の mod 2 で左辺 ≡ j・右辺 ≡ h。K3449 J-PARITY-NEC を双方向化: 「h 偶 ⟹ j 偶」が新規・h ≡ 0 mod 4 の 1209 witness は K-2ADIC・K3449 の双方の範囲外）+ HJ-CENSUS-200（h ∈ {4..200} 完全名簿 4653 の (h,j) 平面全量センサス: (h mod 4, j mod 4) 支持 6 セル・多重度最大 14 at (199,9)・j = 9..64 全実現・j=1・j ≤ 8 は FAMA・J-COVERAGE と完全回帰）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
- search-procedure
- j-family-parametrization
- complete-enumeration
aliases:
- J-PARITY-DUAL (proved, universal, elementary): every primitive (-h,h,0) witness (standard configuration, any class size, k = jh+1) satisfies j = h (mod 2). Proof: MASTER-LIN (K3448) (k-1)A1 + kh(t+b) = (2k^2-1)h^2 with k-1 = jh (K-DIV-H), divided by h, gives j·A1 + k(t+b) = (2k^2-1)h (ML'); A1 = tb+h^2 is odd (primitivity gcd(A1,2h)=1) and t = b (mod 2) forces t+b even, so (ML') mod 2 reads j = h (mod 2) (2k^2-1 is odd). One line, no K-2ADIC. Relation to K3449 J-PARITY-NEC: the h-odd direction gets a second independent proof; the NEW content is h even => j even, which K-2ADIC yields only at h = 2 mod 4 (jh = 0 mod 4) - at h = 0 mod 4 neither K-2ADIC nor K3449 constrains j parity (e.g. (h,j)=(4,1) gives k=5 = 1 mod 4, passing K-2ADIC), and the census confirms all 1209 h = 0 mod 4 witnesses have j even.
- HJ-CENSUS-200 (finite, complete): full (h,j) census of the complete witness roster h in {4..200} (4653 witnesses, 197 bands; per-band completeness per K3432 CASEA-WINDOW + K3451, so the census is complete for ALL j at h <= 200): 4653/4653 pass J-PARITY-DUAL (parity table: (h even, j even) 2359, (h odd, j odd) 2294, no other cell); the (h mod 4, j mod 4) support is exactly 6 of 16 cells: (0,0)=708, (0,2)=501, (1,3)=1149, (2,0)=585, (2,2)=565, (3,1)=1145 - the two odd cells are forced by K3449 (jh = 3 mod 4: h=1 => j=3, h=3 => j=1 mod 4), the even-cell parity by J-PARITY-DUAL, and j mod 4 in {0,2} is not further constrained (both occur at both h = 0 and h = 2 mod 4); 4366 distinct (h,j) pairs with multiplicity distribution 4205x1, 108x2, 29x3, 11x4, 2x5, 5x6, 1 each of 7/8/9/11/12 and max 14 at (h,j) = (199,9) (96.3% of pairs are singletons); j=1 regresses FAMA-COVERAGE exactly (27 bands, 84 witnesses) and j <= 8 regresses J-COVERAGE exactly (band counts 27/20/32/60/16/13/18/27 = 213, witness counts 84/48/68/87/23/22/23/36 = 391, per-j identical); the h <= 120 mod-4 subtable 452/432/517/430 regresses K3449's published distribution; every j in {1..64} is realized (densest j=12 with 35 bands, j=9: 16 bands/39 witnesses with 14 in the single band (199,9)); max j = 40075596427512 at h=192 (the max-k witness, k = 192*40075596427512 + 1).
- CONJ-ALLJ (conjecture, finite evidence only): every j >= 1 is realized by some witness. Evidence: all j <= 64 realized within h <= 200, plus sporadic huge j (up to 4.0e13). OPEN - no construction known.
relations:
- type: depends_on
  target: K3448
  note: MASTER-LIN と K-DIV-H が証明の全前提（k−1 = jh の代入と h での除算）
- type: depends_on
  target: K3449
  note: J-PARITY-NEC の双方向化（h 奇方向の第 2 独立証明・h 偶方向が新規）。J-COVERAGE・jparity-1831 が回帰基準。未解決 1（(h,j) 平面の一般被覆理論）を進展更新
- type: depends_on
  target: K3451
  note: 完全名簿 h ∈ {4..200}（2822 witness）がセンサスのデータ基盤。多重度解析は K3451 未解決 3（j > 8 の族構造）の実測地図
- type: related
  target: K3432
  note: 名簿 h ∈ {4..120}（1831）と CASEA-WINDOW 完全性がセンサスの前提
artifacts:
- path: research/experiments/hjcensus-1150z-20261226/README.md
  note: 定理・証明・センサス結果・再現手順
- path: research/experiments/hjcensus-1150z-20261226/scripts/hjcensus.js
  note: 完全名簿 5 ファイルからの (h,j) 全量センサス・定理回帰・出版表回帰・多重度解析
- path: research/experiments/hjcensus-1150z-20261226/outputs/hjcensus-200.json
  note: 全センサス結果（per-j 表・per-h プロファイル・多重度分布・mod4 表・回帰フラグ）
scope: J-PARITY-DUAL は全称（前提は MASTER-LIN + K-DIV-H + 原始性 + t ≡ b (mod 2) のみで、witness 定義に常に含まれるため全 witness に適用可）。HJ-CENSUS-200 は h ∈ {4..200} の有限完全センサスで、j の値を問わず h ≤ 200 では完全（K3451 の名簿完全性による）。h > 200・(h,j) 多重度の一般理論・全 j 実現予想（CONJ-ALLJ）は OPEN。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 1 行手証明（(ML') の mod 2）+ 完全名簿 4653 全件で J-PARITY-DUAL 違反 0（BigInt）+ parity 表が (0,0)/(1,1) の 2 セルのみ・(h mod 4, j mod 4) 占有が理論どおり 6 セル + FAMA-COVERAGE（27/84）・J-COVERAGE（213/391・j 別一致）・jparity-1831（452/432/517/430）の 3 出版表との完全回帰 + 決定性（乱数不使用）
---

## J-PARITY-DUAL の証明（全称・初等・1 行）

MASTER-LIN（K3448）: (k−1)A1 + kh(t+b) = (2k²−1)h²。K-DIV-H で k−1 = jh
を代入して h で割ると

```
j·A1 + k(t+b) = (2k²−1)h        … (ML')
```

A1 = tb+h² は奇（原始性 gcd(A1,2h) = 1 より）。t ≡ b (mod 2) より
t+b は偶。(ML') の mod 2: 左辺 ≡ j·1 + k·0 ≡ j、右辺 ≡ (2k²−1)·h ≡ h
（2k²−1 は奇）。よって **j ≡ h (mod 2)**。∎

K3449 との関係:
- h 奇 ⟹ j 奇: K3449 は K-2ADIC 経由で証明済み。本証明は K-2ADIC を
  使わない第 2 の独立証明。
- **h 偶 ⟹ j 偶（新規）**: K-2ADIC（h 偶 ⟹ k ≡ 1 mod 4 ⟹ jh ≡ 0 mod 4）
  から出るのは h ≡ 2 mod 4 の場合のみ。h ≡ 0 mod 4 では K-2ADIC も
  K3449 も j の偶奇を決めない（(h,j) = (4,1) は k = 5 ≡ 1 mod 4 で
  K-2ADIC を通る）。完全名簿の h ≡ 0 mod 4 witness 1209 個は
  すべて j 偶で、J-PARITY-DUAL の新規の内容と一致する。

## HJ-CENSUS-200（有限・完全）

完全名簿 h ∈ {4..200}・4653 witness・197 帯の (h,j) 平面全量センサス
（per-h 完全性は K3432 CASEA-WINDOW + K3451 により j の値を問わず保証）。

- J-PARITY-DUAL: 4653/4653 違反 0。parity 表は (偶,偶) 2359・(奇,奇) 2294。
- (h mod 4, j mod 4) の支持は 16 セル中 6 セル:
  (0,0)=708・(0,2)=501・(1,3)=1149・(2,0)=585・(2,2)=565・(3,1)=1145。
  h 奇の 2 セルは K3449（jh ≡ 3 mod 4）が決定、h 偶の偶奇は
  J-PARITY-DUAL が決定。j mod 4 ∈ {0,2} は h ≡ 0, 2 mod 4 の両方で
  出現し、これ以上の mod 4 制約は（ witness 上には）ない。
- 多重度: 4366 (h,j) 対。分布 1:4205・2:108・3:29・4:11・5:2・6:5・
  7/8/9/11/12/14: 各 1。最大 14 は (199,9)。96.3% は単独帯。
- 回帰: j=1 = FAMA（27/84）・j ≤ 8 = J-COVERAGE（213 帯/391 witness・
  j 別計数完全一致）・h ≤ 120 mod4 副表 452/432/517/430 = K3449 出版分布。
- j = 9..64 の全 j が実現（ギャップなし）。j ≤ 64 で最密は j=12 の 35 帯。
  j=9 は 16 帯 39 witness（(199,9) の 1 帯に 14）。
- max j = 40075596427512（h=192・max-k witness と同一:
  k = 192·40075596427512 + 1 = 7694514514082305）。

## 未解決（次課題）

1. (h,j) 平面の一般被覆理論: 偶奇・mod 4 の先（どの (h,j) が witness を
   持つかの特徴付け）。6 セル内部での被覆密度の法則は未解決。
2. 多重度の一般理論: (h,j) の witness 多重度は族方程式
   (jt+jh+1)(jb+jh+1) = (jh+1)((jh+1)²+(jh)²) のフィルタ通過解の個数。
   多重度の非有界性（max 14 を超える例の存在）は OPEN。
   → K3460 で進展: 27 at (223,1)（Family A 単一帯・C_1(223) =
   224·99905 = 2^5·5·7·13·29·53 の除数分割に対応）。非有界性は OPEN。
   → K3461 で進展: MULT-STRUCT により mult(h,1) = #{F | N(h,1):
   window ∧ 2-進内部 ∧ primitivity} − ラダー失敗 と除数計数に帰着
   （h=223: 33 − 6 = 27）。FAMA-NEC も除数レベルで完全分解。
   非有界性は OPEN。
3. CONJ-ALLJ: 全 j ≥ 1 の実現（j ≤ 64 全実現 + 巨大 j の散発実現が
   証拠。構成的証明は未知）。
4. h > 200 へのセンサス延長（名簿延長と同時に）。
   → K3460 で解決: h ∈ {201..240} に延長（(h,j) 対 1714・多重度分布
   1:1657・2:35・3:11・4:4・5:3・6:1・9:1・10:1・27:1・j ≤ 64 のうち
   53 個がこの区間で実現・最大 j 記録 128001095117115 at h=233）。
5. 11×11 への接続の有無の記録（UNKNOWN 不変・verdicts 不消費）。
