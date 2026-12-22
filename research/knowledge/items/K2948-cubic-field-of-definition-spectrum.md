---
id: K2948
title: "Frobenius 類の定義体スペクトル: 類 C が F_q 上実現 ⟺ P_C(q)>0 (全素数べき q)。P_C の完全分解で零点は q=2 で 7 類・q=3 で C1,C2,C3・q=5 で C1 のみ、q=4 と q≥7 は零点なし → 存在類数は q=2:18, q=3:22, q=4:25, q=5:24, q≥7:25。最小体は 18 類が q=2・C4,C5,C9,C10 が q=3・C1,C2,C3 が q=4。q=4 の最稀は C1 (1/6635520) と C3 (1/147456)。F_4 の類のうち F_2 からの底変換で来るのは 10 類だけ"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "field of definition spectrum of the 25 Frobenius classes of smooth cubic surfaces"
- "a class C occurs over F_q iff P_C(q) > 0"
- "minimal field of definition of each Frobenius class"
- "which classes exist over F_2, F_3, F_4, F_5"
- "Frobenius 類が F_q 上存在する条件と最小体"
- "分割三次曲面は q=4 または q>=7 で存在する"
relations:
- type: extends
  target: K2910
  note: "exact formula の P_C(q) を『存在の判定式』として読む: 数 = |PGL4|*(|C|/51840)*P_C(q) で前因子は正なので、P_C(q)>0 と実現が同値。零点の場所と最小体を全 25 類で確定"
- type: depends_on
  target: K2917
  note: "P_C の係数と零点列は arXiv Table 1 (ar5iv HTML) と 25/25 一致した転記を使う"
- type: related
  target: K2586
  note: "C1 (分割類) の閾値『q=4 か q≥7』は six-arc の有限幾何 (PG(2,q) の一般位置 6 点、SHAPES ゲート) と独立に一致"
- type: related
  target: K2593
  note: "S_6 11 型の最小体の内訳 (7 型は q=2・2 型は q=3・2 型は q=4) と整合。全体は 18/4/3"
- type: related
  target: K2949
  note: "最小体 witness: 本項の最小体の主張を 25 個の明示的三次式で裏付ける (F2 18・F3 4・F4 3)"
- type: related
  target: K2940
  note: "capstone (分布の総括) の後続: 分布ではなく存在・定義体の層"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/field_spectrum.py
  role: solver
  note: "P_C の整数因数分解・零点・q>=7 の正値性 (7..100 の全数 + q>=100 の係数包絡)・最小体・census 照合 → field_spectrum.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/field_spectrum.json
  role: data
  note: "per_class 25 行 (factorisation, zeros, min_q, P_at_4, probability)、per_q 18 値、census_crosscheck (f2/f3)、integer_positivity、contradictions=[]"
- path: research/experiments/w3q-sixer-stabilizer-20261218/class_power_map.py
  role: solver
  note: "25 類のべき乗写像 n=1..6、A_q、底変換の像、平方根・立方根 → class_power_map.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/class_power_map.json
  role: data
  note: "power (n=1..6)、roots、A_2..A_9、base_change 2->4/2->8/3->9 の像と非底変換類"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "FIELDSPEC/* 10 ゲート、POWERMAP/* 8 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_minimal_witnesses.json
  role: data
  note: "独立検査の Part B: P_C(2)=0 の 7 類が台帳の missing_over_f2 と一致、最小体の内訳 18/4/3、P_C1 の因数分解の数値一致"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_field_answers_20261222.md
  role: log
  note: "opencode CLI の muse-ember-1.1-free と deepseek-v4.1-flash-free による批判と新方向の提案 (q=3 は Das の仮定でない、因数分解形の指摘など)"
---

## 設定

`q` を素数べき、`C` を `W(E6)` の 25 共役類の一つとし、`P_C(q)=q^4+a_C q^3+b_C q^2+c_C q+d_C` を
K2910/K2917 の exact formula の多項式とする:

```
|{S 滑らかな三次曲面 /F_q : Frob_S ∈ C}| = |PGL_4(F_q)| · (|C|/51840) · P_C(q).
```

## 主張

### 1. 存在の判定式

任意の素数べき `q` に対し、**`C` が `F_q` 上実現する ⟺ `P_C(q) > 0`。**

- 前因子 `|PGL4(F_q)|·|C|/51840` は正、`P_C(q)` は整数。exact formula は滑らかな三次形式
  (射影形式) の個数を数えるので、`P_C(q)>0` は少なくとも 1 つの滑らかな `F_q`-曲面が
  類 `C` を持つことと同値。`P_C(q)=0` なら 1 つも存在しない。
- **`q=3` も含む**: K2910 の公式に `q≠3` の制限はなく、K2911 の F_3 第2標本検定
  (統合 N=1354, exact TV .0222, p .924)、K2917 の arXiv Table 1 零点列 25/25 一致
  (q=3 を含む) がある。`model.json` の `excluded: characteristic 3` は W(E6)/27 直線/
  sixer 辞典の設定であって、類分布公式の制限ではない。
- `q=3` の census はこの判定式と独立に整合する: 19 個の (t1,t2) バケットのうち
  零点バケット `(7,7)=C1`, `(3,7)=C2`, `(-1,7)=C3` がちょうど観測されず (観測 0)、
  4 つ目の未観測 `(5,7)=C16` は正の期待値 0.0693 で未標本。観測 15/19 バケット、
  21/25 類 (存在するはずの 22 類のうち C16 のみ未標本)。

### 2. P_C の完全分解

25 個すべてが整数係数の 1 次・2 次・3 次因子の積に分解する (q の 4 次式で、
既約残差が 3 次になるのは C9 と C12 のみ; 他は 1 次・2 次因子のみ)。
`output/field_spectrum.json` の `per_class[*].factorisation` は積が P_C と厳密一致する形で保存。

| 類 | P_C(q) | 零点 (素数べき) | 最小 q | P_C(4) |
|---|---|---|---|---|
| C1 | `(q-2)(q-3)(q-5)^2` | 2,3,5 | 4 | 2 |
| C2 | `(q+1)^2(q-2)(q-3)` | 2,3 | 4 | 50 |
| C3 | `(q-2)(q-3)(q^2-2q-7)` | 2,3 | 4 | 2 |
| C4 | `(q+1)^3(q-2)` | 2 | 3 | 250 |
| C5 | `(q+1)(q-2)(q^2+1)` | 2 | 3 | 170 |
| C9 | `(q-2)(q^3-q^2-2q-6)` | 2 | 3 | 68 |
| C10 | `q(q-2)(q^2+q+2)` | 2 | 3 | 176 |

**残り 18 類は q≥2 のどの素数べきでも零点を持たない** (q=2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32 で確認)。
全 25 類の分解は `field_spectrum.json` の `per_class[*].factorisation_text` を参照。

### 3. 存在類数と零点

| q | 2 | 3 | 4 | 5 | 7 以上 |
|---|---|---|---|---|---|
| 存在する類の数 | **18** | **22** | **25** | **24** | **25** |
| 欠ける類 | C1,C2,C3,C4,C5,C9,C10 (7) | C1,C2,C3 (3) | なし | C1 のみ | なし |

- `P_C(q)>0` がすべての整数 `q≥7` で成り立つ: `7≤q≤100` の全 25×94 組を直接確認
  (最小値は C1 の q=7 で 80)。`q≥100` は `|a|≤15,|b|≤81,|c|≤185,|d|≤150` より
  `P_C(q) ≥ q^4-15q^3-81q^2-185q-150 > q^4-16q^3 = q^3(q-16) > 0`。よって
  素数べき `q≥7` で全 25 類が実現する。
- `q=4` で全 25 類が実現 (零点なし; 最小の P_C(4) は C1 と C3 の 2)。

### 4. 最小体 (定義体)

各類の実現する最小の素数べきは:

- **q=2**: 18 類 (C6,C7,C8,C11,C12,C13,C14,C15,C16,C17,C18,C19,C20,C21,C22,C23,C24,C25)
- **q=3**: C4, C5, C9, C10
- **q=4**: C1, C2, C3

q=5 で初めて現れる類はない。これは K2593 の S6 型の最小体 (7 型 q=2・2 型 q=3・2 型 q=4) と整合する。

### 5. 分割類 C1

`P_C1(q)=(q-2)(q-3)(q-5)^2` より、**27 直線すべてが有理な滑らかな三次曲面 (分割類 C1) が
存在するのは q=4 または q≥7 のとき、かつそのときに限る**。これは K2586 の six-arc の
有限幾何 (PG(2,q) に一般位置の 6 点 = 3 点共線なし・6 点が円錐曲線上にないものが存在する
のは q=4 か q≥7; q=5 では 6-arc 3100 個すべてが円錐曲線) と独立に一致する。
`q=4` の証人は Fermat 曲面 (K2537)、`q=5` の不在は Segre の定理 (q 奇数の (q+1)-arc は円錐曲線)。

### 6. q=4 の確率 (探索のコスト)

`Pr[C](4)=|C|P_C(4)/(51840·4^4)`、分母 13271040。稀な順に
**C1: 1/6635520 ≈ 1.51e-7**, **C3: 1/147456 ≈ 6.78e-6**, C16: 1/6144 ≈ 1.63e-4,
**C2: 25/24576 ≈ 1.02e-3**, C9: 17/6912, C11: 425/165888。
(K2949 の C3/F4 探索はこの確率に基づく。12,409 形式で発見。)
25 類の q=4 確率の和は 1。

### 7. census との照合

- **q=2 census** (`census_f2.json`: samples 2200, smooth 662, consistent 654):
  観測されたのは 16 類 (18 類のうち C16 と C17 が未標本; 期待個数 0.0568 と 0.8516)。
  観測類はすべて `P_C(2)>0` の 18 類に含まれ、`P_C(2)=0` の 7 類は 1 つも観測されない。
  残り 2 類は K2901 の構成 witness で補われている (= witness_table の 18 F2 行)。
  **矛盾ではない** (期待個数 < 1 の 2 類が偶然未標本)。
- **q=3 census** (`census_f3.json`: smooth 674): 上記のとおり未観測 4 バケットのうち
  3 つが零点バケットで、どれも観測 0。期待個数は exact 0 (size 比例なら 0.0130 / 3.5104 / 0.5851
  だが、exact 予測では 0)。残る `(5,7)` は C16 で期待 0.0693。
  (size 比例との対比がこの判定式の効きを示す。)

### 8. べき乗写像と底変換

基底変換 `F_q → F_{q^n}` は Frobenius を `g → g^n` に送るので、類の上では
`[g] → [g^n]` (n 乗写像) が働く。全 25 類の n=1..6 の置換表を `class_power_map.json` に計算した
(t_k(g^n)=t_{nk}(g) を使用)。とくに:

- `A_2` (q=2 で存在する 18 類) の平方の像は **10 類**
  `{C1,C2,C4,C6,C8,C9,C11,C12,C14,C15}`。よって **F_4 の 25 類のうち 15 類は F_2 からの
  2 次底変換では来ない**。
- **C2 は F_2 から底変換で来る**: 平方根は C5, C18, C19 で、C18 と C19 は q=2 に存在する
  (C18 の F_2 witness を F_4 で読むと C2 になる; K2949)。
- **C3 は F_2 から 2 次底変換で来ない**: 平方根は C4 のみで、C4 は `P_C4(2)=0` で F_2 に
  存在しない。一方 C3 は `A_2` の 3 乗の像 (12 類) に含まれるので、`F_8` へは F_2 から
  底変換で来る (立方根は C7, C12, C3, C10 で、このうち C7 と C12 は q=2 に存在)。
- `A_3` の平方の像は 11 類 (C1,C2,C3,C4,C6,C8,C9,C11,C12,C14,C15)。
- べき乗写像はモノイド作用 `power[n*m] = power[n] ∘ power[m]` を満たす (ゲートで確認)。

## 検証

- ゲート `FIELDSPEC/*` (10 個) と `POWERMAP/*` (8 個)、テスト `FieldSpectrumTests`,
  `PowerMapTests`。
- `field_spectrum.json` の `contradictions` は空。
- 独立: `verify_minimal_witnesses.json` (Part B) が P_C(2)=0 の 7 類・最小体 18/4/3・
  `P_C1=(q-2)(q-3)(q-5)^2` と値 (0,0,2,0,80) を独立に再計算して一致。
- 和則 `Σ_C |C|P_C(q)=51840q^4` が走査した全 18 個の q で成立。

## 限界

- 判定式は exact formula (Das, arXiv:2002.11183, Thm 1.1 / Table 1; K2910, K2917) に
  依拠する。arXiv 表の係数・零点列は直接照合済みだが、定理の証明を再検証したわけではない。
- census による直接裏付けは q ≤ 5 (と trace レベル q=7,11,13,17,19,23) に限る。
- 「存在」は滑らかな三次曲面 (射影形式) の存在。同型類の個数や Aut の分布は別問題。
- 底変換の議論は類のレベルの話 (`[g]→[g^n]`) で、与えられた曲面が定義体に降下するかは
  別 (本項の A_q は存在の集合)。
- `P_C` の零点を「素敵な因数分解」と読むのは記述的な観察で、C1 以外の因子の幾何的意味は
  未解釈。
