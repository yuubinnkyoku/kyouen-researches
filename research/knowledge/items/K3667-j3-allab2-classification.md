---
id: K3667
title: "定理 J3C — J=3 スライス (C 対角線) における全 A/B 子 2 セルの完全分類 (z=0 は空、z=1 は (a,a,1^j) と純ストックに完全決着)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem J3C, J=3 slice all-AB-2 classification, (a,a,1^j) family proof, C-diagonal all-AB-2, J-slice program]
relations:
- type: builds-on
  target: K3656
  note: 定理 GM の C 対角線閉形式 (スパイク = 値 2 の唯一セル) を子の値評価に使用
- type: builds-on
  target: K3658
  note: 定理 GU により M=1 (all-ones, w*=2・例外なし) と例外組成 (2,)/(3,) の値 0/1 を含めて子の値 2 ⟺ スパイクが全組成で確定
- type: builds-on
  target: K3660
  note: 補題 INV (J = z−d+n の全着手不変性) により J=3 セルの子はすべて各自成の C 対角線上 (J=3 スライスの着手閉性)
- type: resolves
  target: K3642
  note: 訂正2 の継承課題「z=1 全 A/B 子 2 構成の完全特徴付け ((a,a,1^j)@d=j 族の証明)」を決着。z=0 の O={2} 証人 7 構成がすべて J=7 にいることの構造的説明 (z=0 の J=3 スライスは空)
- type: related
  target: K3641
  note: 純ストック型 (ii) は定理 AO の z=1 反対角 d = k−2 族の C 対角線座標での再解釈 (GU の M=1 スパイク w=2 と一致)
artifacts:
- path: research/experiments/j3-allab2-class-1730z-20261228/PROOF-J3CLASS.md
  role: proof
  note: Step 1 (INV で子は C 対角線) + Step 2 (GU で値2 ⟺ スパイク) + Step 3 (族型の十分性: A 子 w* = z・B 子 w* = z+1) + Step 4 (必要性: a_M = 1 は A_M 子が prefix/例外/suffix で 2 を取れず矛盾、純 (M)・空組成も全滅)
- path: research/experiments/j3-allab2-class-1730z-20261228/verify_j3class.py
  role: verifier
  note: P1 分類⟺エンジン 6,030 セル 0 不一致・P2 GU 予測器⟺エンジン (17,416 子セルの GM/GU 独立交叉検証)・P3 族 344 セル・P4 INV・P5 センサス交叉 (z1census 42 セル・o2census-ext 48 セル一致)・P6 タンパー 4/4 で TOTAL BAD = 0
- path: research/experiments/j3-allab2-class-1730z-20261228/engine.py
  role: code
  note: pin 447f639d (dstab・twos-chain・threes-chain・grand-maxtoken・grand-unified・antiov キットと同一 blob)
- path: research/experiments/j3-allab2-class-1730z-20261228/output/output_verify_j3class.txt
  role: output
  note: ALL CHECKS PASSED の実行記録
date: 2026-12-28
---

## 定理 J3C (J=3 スライスの all-AB-2 完全分類)

残差ゲーム H(R, X, z) のセルのうち**自分自身の C 対角線上**
(J = z − d + n(X) = 3、すなわち d = n − 3 + z ≥ 1) のものについて、
all-AB-2 (存在するすべての A 子・B 子の Grundy 値がちょうど 2) となるのは
次の 2 タイプちょうどである:

- **(i) 族型**: 最大トークン M ≥ 2 が a_M ≥ 2 個あり
  Σ′(X) = Σ_{t≥2}(t−1)a_t = 2M + z − 3。
  すなわち X = (M^{a_M}, Y, 1^j)、Y ⊂ [2, M−1]、j ≥ 0
  (a_1 ≥ 1 なら B 子もスパイク、a_1 = 0 なら A のみ)。
- **(ii) 純ストック型**: X = (1^k), z = 1, k ≥ 3
  (B 子 (1^{k−1})@z=2 が GU の M=1 スパイク w* = 2 に一致)。

**系 (z=0 は空)**: 2M + z − 3 < 2(M−1) ≤ a_M(M−1) より (i) は z=0 で
不可能、(ii) は z=1 専門。よって **z = 0 の J=3 スライスに all-AB-2 セルは
存在しない**。z=0 の O={2} 証人 7 構成 (K3642 訂正3) がすべて J = 7 スライス
(d = n−7) にいることの構造的説明を与える。

**系 (z=1 の完全リスト・K3642 訂正2 の決着)**: z=1 では
Σ′ = 2M−2 = a_M(M−1) + w(Y) が a_M = 2・w(Y) = 0 を強制し、
(i) は (a,a,1^j) (a ≥ 2, j ≥ 1) に帰着。d = n−2 = j。
z=1 の J=3 スライスの all-AB-2 は
**(a,a,1^j) @ d=j (a ≥ 2, j ≥ 1) と (1^k) @ d=k−2 (k ≥ 3) の完全リスト**
(z1census の 54 構成のうち 42 = 純ストック 12 + (a,a,1^j) 30 がこのリスト、
残り 12 の extras は J ≠ 3 スライスの現象)。

### 証明の構造 (PROOF-J3CLASS.md・完全証明・外部入力は GM・GU・INV のみ)

- **Step 1**: 補題 INV (K3660) で J=3 セルの全 A/B 子は J=3、
  すなわち各自成の C 対角線上のセル。
- **Step 2**: GU (K3658) で C 対角線上の値は 1⊕σ / 2 / σ
  (例外は値 0/1)。ゆえに子の値 2 ⟺ 子がスパイク (w = w*)。
- **Step 3 (十分性)**: 族型では A_t 子の w* = Σ′−1−2(M−2) = z、
  B 子の w* = Σ′−2(M−2) = z+1 で、子の z 座標 (A: z 不変、B: z+1) と
  ちょうど一致し全子がスパイク → 値 2。例外組成は子のトークン数 ≥ 2 で非該当。
- **Step 4 (必要性)**: B 子のスパイク条件が Σ′ = 2M+z−3。
  a_M = 1 だと A_M 子 (最大トークン ≤ M−1) の w* ≥ z+2 > z で
  prefix (1⊕σ ∈ {0,1})・例外 (0/1)・w* < 0 の suffix (σ) のいずれも
  値 2 を取れず矛盾 → a_M ≥ 2。このとき全 A_t 子の条件が B 子と同値。
  B なし (a_1 = 0) では A_M 子と A_y 子の条件の矛盾または純 (M) の全滅
  (d ≥ 1 ⟹ z ≥ 3 で w* = 4−M ≤ 2 < z)。純ストックは GU の w* = 2 より
  z = 1 のみ (k=1 は空組成子 H = 0)。

### z ≥ 2 の族型の様子 (検証範囲)

z=1 では (a,a,1^j) に強制されるが、z ≥ 2 では a_M ≥ 3 の解が現れる:
(2,2,2,1^j)@z=2 (a_M=3)、(3,3,3,1^j)@z=3、(2,2,2,2,1^j)@z=3、
(3,3,2,2,1^j)@z=3 など。a_1 = 0 の族セル (例: (3,3,2)@z=2, d=2) は
A のみで all-AB-2 (「存在する全 A/B 子」の解釈で包含。z=0 では (i) が空
なので K3642 の主形 O={2} への影響はない)。

### 検証 (verify_j3class.py, ALL CHECKS PASSED, TOTAL BAD = 0)

- P1: J=3 線 (d = n−3+z ≥ 1) を z ∈ {0..4}・s ≤ 16 (z=1 は s ≤ 20) で
  完全列挙 6,030 セル、分類述語と生エンジンが 0 不一致 (ヒット 208)。
- P2: 子の値を GU 閉形式のみで予測する予測器が全セルでエンジンと一致。
  17,416 個の子セルで GU 閉形式 vs 生エンジンの独立交叉検証 0 不一致
  (GM/GU の追加検証を兼ねる)。
- P3: 族セル 344 個 (z=1..6, s ≤ 18) が全て all-AB-2、A 子 w* = z・
  B 子 w* = z+1・C 対角線配置・値 2 を全数確認。
- P4: INV・子の C 対角線配置 0 不一致。
- P5: z=1 s ≤ 14 d ≤ 12 で J=3 ヒット 42 (= z1census の 12+30 と一致)、
  z=1 s=15..20 で 48 (o2census-ext センサスと一致)、
  z=2/3/4 zcensus 箱で J=3 ヒット 20/21/12 はすべて族セルで過不足なし
  (公刊 36/51/43 の部分集合)。
- P6: タンパー 4 種 (w*+1・Σ′ オフバイワン・a_M ≥ 2 削除・all-ones 全 z)
  を 116/145/117/35 件の誤分類で検出。

### 備考

- 残る開放: J ≠ 3 スライスの all-AB-2 族構造 (z=0 証人と z=1 extras は
  J=7 に集中、J=5/11 にも族候補 — o2census-ext-1700z のセンサスデータ)。
  J=3 スライスは本定理で完全決着し、スライスプログラムの最初の完全解。
- 有限検証は上記の箱のみ。全称側は人的証明 (外部入力: GM・GU・INV)。
- 11×11 には関与しない。verdicts 不消費・WIN/LOSS 判定は
  chain-owner 専権・check.py / build.py 未実行 (PC 到達不可)。
