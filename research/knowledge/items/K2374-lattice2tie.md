---
id: K2374
title: "非制限格子のexact 2-tie完全分類 LATTICE-2TIE-CLASSIFICATION: ペア{q1,q1+d}がZ²全体（定義域制限なし）でexact 2-tie witnessを持つ⟺d∈{±(1,0),(0,±1)}（軸隣接単位ペア）・許容λ帯は(−½,½)。三分割 TRICHOTOMY: T₊^lat>0⟺d²=1・T₊^lat=0⟺d∈{(±1,±1)}∪{±(2,0),(0,±2)}・T₊^lat<0（その他全部）。T₊<0なら全てのλで円の内部に格子点（binder/反射binderがO(1) violator）・T₊=0の対角はλ=0で4点タイ・軸2倍はmidrow killerが全λで内部。よってTIEDIR(Z²)=TIEDIR2(Z²)=4軸方向（K2362定義）で、H1の対角・H2の(1,2)・metallic族などの同着方向はすべて本質的に定義域現象。11×11盤面の220非空帯ペア（K2367 B1）は格子レベル許容ペアと完全一致"
---

# 非制限格子の exact 2-tie 完全分類 (LATTICE-2TIE-CLASSIFICATION)

K2372（原始・g=1）と K2373（任意g）の閉形式を合成すると、
**定義域を一切制限しないZ²全体でのexact 2-tieの完全分類**が
一行で落ちる。THIGH系列（K2366/K2368/K2369/K2371/K2372/K2373）の
格子レベルでの閉じ。

枠組み（K2364）: ペア{q1, q2}・d = q2−q1・v = perp(d)・
A_p = (p−q1)·(p−q2)・B_p = v·(p−q1)・φ_λ(p) = A_p − 2λB_p
（λ witness円: |p−s|²−R²）。**exact 2-tie at λ**: φ_λ ≥ 0 が
Z²全体で成立し、等号がちょうど{q1, q2}（組がφ_λの最小値0で
2-wayタイ）。許容λは開帯 (T₋^lat, T₊^lat) = (−T₊^lat, T₊^lat)。

## 命題

1. **TRICHOTOMY（手証明・K2372/K2373閉形式からの帰結）**:
   - **T₊^lat > 0 ⟺ d ∈ {±(1,0), (0,±1)}**（値は常に½）。
   - **T₊^lat = 0 ⟺ d ∈ {(±1,±1)}（g=1・d²=2・σ₁=1强制）∪
     {±(2,0),(0,±2)}（g=2・d'²=1）**。
   - **T₊^lat < 0（その他すべて）**。
   g=1の証明: T₊ = (1 − σ₁(d²−σ₁))/(2d²)。σ₁ = 0 ⟺ d² = 1
   （K2372 TIE-ONLY-UNIT）が正ケース。積 = 1 ⟺ σ₁ = 1 ∧ d² = 2
   がゼロケース。それ以外は積 ≥ 2（σ₁ ∈ [1, d²−1] の端で
   d²−1 ≥ 2）。g ≥ 2 は K2373 BAND-EMPTY-G2（等号ケース付き）。
2. **LATTICE-2TIE-CLASS（主定理・手証明）**: **非制限格子で
   exact 2-tie が存在する ⟺ d が軸単位ベクトル**。許容帯は
   (−½, ½)。
   - T₊ < 0 のとき: T₋ = −T₊ > 0 > T₊ より、**全ての実数λで
     円の厳格内部に格子点がある**（λ > T₊ なら binder:
     φ = 2B(T₊−λ) < 0・λ ≤ T₊ < T₋ なら反射binder）。
     witness円は1つも存在しない。
   - T₊ = 0 のとき: g=1対角（d=(±1,±1)）は λ=0 でのみ
     φ₀ = A ≥ 0（A = a(a−1)+b(b−1) ≥ 0）だが円上は4点タイ
     {q1,q2,binder,反射binder}。g=2軸2倍（d=±2e_i）は
     **midrow killer u = d/2 が B=0・A=−1 で全てのλの円の
     厳格内部**（φ_λ(midrow) = −1・K2368 midrow洞察の鋭い
     境界ケース）。どちらも exact 2-tie なし。
   - T₊ = ½（軸単位）: λ ∈ (−½,½) で φ > 0（pair外）・
     等号はちょうど{q1,q2}。λ = ±½ は3点タイ（binder追加）・
     |λ| > ½ は内部点あり。
3. **TIEDIR(Z²)（系）**: **TIEDIR(Z²) = TIEDIR2(Z²) =
   {±(1,0), (0,±1)}**（K2362の定義の下で）。非制限格子は
   最小の同着方向集合。**H1の対角方向 (1,±1)・H2の (1,2)・
   metallic族（黄金比・√2族など）の同着はすべて本質的な
   「定義域現象」**: 定義域が binder・midrow・反射の違反点を
  除外してはじめて2-tieが成立する。K2362のRAT-HS（有理法線
   半空間の同着方向有限性）と接続し、Z²自身はその最小元。
4. **COR-BOARD-220（computed）**: 11×11盤面の7260ペアを三分割
   すると **POS = 220 が盤面グラフの軸隣接ペアと集合として
   完全一致**（K2367 B1の盤面非空帯220の正体）。盤面カウント
   （d正規化）: POS 220 / ZERO 398 / NEG 6642・g≥2 2768・
   g=1 4492（後二者はK2367 B1の出版値と一致）。

## grade と次課題

- grade: 命題1・2・3 は手証明（K2372/K2373の閉形式からの
  代数的帰結・violator特定の一行論証・midrow境界ケース）。
  命題4 は computed 完全列挙。恒等式・有限实例は機械検証・
  float 不使用・Fraction のみ・決定論的。
- エピステミック状態: 11×11 空盤は UNKNOWN（不変）。verdicts
  不消費。check.py/build.py 未実行（repo checkout なし・
  fast-lane 慣例・開示）。パソコン到達不可（scheduled task 実行）。
- kit: research/experiments/lattice2tie-classification-0330z-20261215/
  （MANIFEST-sha256 付き、run{1,2,3}.{log,err} +
  lattice2tie-log.json + scripts/lattice2tie.py + README.md）。
  LATTICE2TIE_OK checks=2513 failures=0、3回実行 byte-identical
  （status 行・JSON・stderr の sha256 一致）、~1.4s/run。
  開発中の期待バグ2件を開示（①g=2軸2倍クラスのλ=0は4点タイと
  期待したが midrow killer が全λで円の内部——kit自身のbruteが
  検出・midrow事実を明示assertへ修正、②盤面カウントがd非正規化
  の796でずれ——検出し398へ修正。誤 PASS なし）。
- 意義: **「どのペアが2-tieになりうるか」の格子レベルの問いが
  完全に閉じた**。残る本質的な未解決はすべて定義域側
  （どのDがbinder/violatorを除外するか）に局所化された。
  長期レーンへの接続: 盤面（有界定義域）の非空帯ペアは
  格子レールでは220軸隣接のみが候補で、K2367 B1の220は
  まさにこれ——盤面bboxが1つも新しい候補を生まなかった理由の
  機構解明。金属族の2-tie現象がなぜ半平面Hを必要とするかの
  統一的説明。
- 次課題:
  (a) 定義域側の一般理論: Dがbinder・反射binder・midrowを除外
      するときの帯の端点のO(1)計算（K2373(a)のブックキーピング
      実装と統合）。
  (b) TIEDIR(D)の理論: どの定義域クラスがどの同着方向を許すか
      （K2362のH1/H2/slab/quadrantとZ²の間の一般則。
      TIEDIR(Z²)=4軸は下端・RAT-HS有限性は上端）。
  (c) r人対戦・d次元版: Z^nでの同着方向集合の完全分類
      （2次元の「軸隣接のみ」との対応）。
      【→ K2375 で次元側決着: ZN-2TIE（任意n≥1でexact 2-tie
      ⟺d²=1・TIEDIR(Z^n)=2n軸方向・否定側は明示O(1)証明書
      p±=q1±e_i+k*dで全w⊥dを和恒等式φ(p₊)+φ(p₋)=2(1−a)≤0で
      一括処理）。r人対戦版はK2375(b)へ。】
