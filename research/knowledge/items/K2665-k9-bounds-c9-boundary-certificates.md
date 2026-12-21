---
id: K2665
title: "定理 k9bounds（C9 の 6 境界の厳密認証: 交差多項式 6/6 Sturm 一意根・内側 W = D = 2|x_r| / 外側 gap > 0 の整数厳密スポット・幅 2e-12 分離区間・全 6 余因子 Q 上既約・境界根の代数的次数 10/16/8/17/16/10・6 境界すべて非初等・非崩壊で k=7/k=8 の転換が k=9 でも維持・6 本の P がすべて同次数 17 = 2k−1・B4 は P 自身が既約で初等因子ゼロ・deg 17 はラダー初の素次数境界）+ 新手法（s-side ノルム次数証明書: 回文タワーの z-side 判定 N((z*²−4)(z*+2)) が初めて有理平方 2⁴²/5⁶ で inconclusive になった B5 を s* = t*−1/t* 経路 β* = y*²−4 の最小多項式 B = H(S+4) と W = B(S²) の既約性 + 3 ノルム計算で deg t* = 16 に確定）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k9-failure
- k-ladder
relations:
- type: depends_on
  target: K2663
  note: C9 の 6 境界（k9map.json transitions）・3 交換点・2 孤立崩壊点の構造が入力。本項はその境界の局所厳密認証と代数的同定を担い、C9 の境界を float 二分から厳密認証へ昇格
- type: depends_on
  target: K2661
  note: k8bounds の手法（交差多項式特定 → Sturm → 厳密スポット → 分離区間 → 初等因子 gcd → 余因子抽出 → 既約性証明書）の k=9 版。1-prime・Dedekind パターン細分・回文タワー+ノルムの 3 証明書を再使用し、z-side が inconclusive なケースへの新規 s-side 証明書を追加
- type: related
  target: K2659
  note: k7bounds。k=7 で 6 境界すべて非初等だった転換が k=8（K2661）・k=9 でも維持されることを確定
- type: related
  target: K2652
  note: k6full（C6 全称機械証明）の手法は候補ごとの全領域 Sturm 符号解析。k9full が次課題で、本項の 6 境界認証はその必需部品
- type: related
  target: K2664
  note: 崩壊点の k-ladder 一般分類（Theorem CG）。本項の非崩壊性 6/6（どの P も t²−2/t²−3 を割らない）は k=9 の 2 孤立崩壊点が境界でないことの傍証として整合
artifacts:
- path: research/experiments/k9-bounds-1230z-20261219/scripts/k9bounds.py
  role: proof
  note: 認証本体（kit k9-prelim-1130z-20261219 の k9prelim.py・k9map.json に依存・整数/Fraction 演算・決定的・stdlib only・selftest 12 項目・s-side ノルム証明書実装）
- path: research/experiments/k9-bounds-1230z-20261219/scripts/k9bounds_explore.py
  role: evidence
  note: float 探索（6 境界の外側 W-winner 候補と内側 rung の特定・検証は k9bounds.py が厳密に行う）
- path: research/experiments/k9-bounds-1230z-20261219/outputs/k9bounds.json
  role: evidence
  note: 6 レコード（交差多項式・Sturm 1/1・符号反対・内側 failure 厳密・外側 gap>0 厳密・幅 2e-12 分離区間・初等因子 gcd・余因子の Sturm/有理根/既約性証明書・回文タワーと s-side 証明書の全データ）
- path: research/experiments/k9-bounds-1230z-20261219/proof.md
  role: proof
  note: 主張 (T1)-(T8)・境界表・既約性証明書 4 種（1-prime・Dedekind・回文タワー z-side・s-side）の証明プロトコル
- path: research/experiments/k9-bounds-1230z-20261219/README.md
  role: evidence
  note: 成果要約・新現象・スコープ・検証プロトコル
---

# K2665: k9bounds — C9 の 6 境界の厳密認証

## 主張（すべて機械検証・6/6・kit `research/experiments/k9-bounds-1230z-20261219/`）

C9 の 3 区間 × 6 境界 t*（K2663 の float 地図）について:

1. **交差構造の同定**（外側 W-winner 候補 vs 内側 2|x_{vr}|）:
   | 境界 | t* | 外側候補 Q | 内側 | s | P の因子分解 | deg(t*) |
   |---|---|---|---|---|---|---|
   | B1-enter | 1.2089905792 | pair = x₉−x₂ | 2x₇ | + | t·Im7·C10 | 10 |
   | B2-exit | 1.2280037979 | pair = −x₅ | 2x₉ | + | t·C16 | 16 |
   | B3-enter | 2.8442982013 | pair = x₄−x₃ | 2x₅ | + | t·(t²+1)⁴·C8 | 8 |
   | B4-exit | 2.8639473036 | window = H₃−H₄ | 2x₉ | + | C17 | 17 |
   | B5-enter | 5.2516391813 | pair = −x₇ | 2x₉ | + | t·C16 | 16 |
   | B6-exit | 5.4547104189 | pair = x₉−x₁ | 2x₈ | − | t·Re2·Re4·C10 | 10 |
2. **Sturm**: 各整数交差多項式 P（すべて次数 17 = 2k−1）は (t*±1e-5) と
   (t*±1e-3) の各 bracket に根をちょうど 1 つ持つ。t*±2e-6 の有理
   スポットで符号反対。
3. **厳密スポット**: 内側（failure 側）で W = D = 2|x_{vr}| が斉次化整数
   評価で厳密成立、外側で gap = D − W > 0 が厳密成立。幅 2e-12 の
   厳密分離区間（分数表記）。
4. **非初等性・非崩壊性 6/6**: 初等因子 census（Re/Im((t+i)^n) n ≤ 30・
   t²+1・崩壊二次式 t²−2, t²−3）を反復除去した余因子 C に境界根は属し
   （C の bracket 内 Sturm 根数 1）、どの初等因子も C を割らない。
   **k=7（K2659）・k=8（K2661）の「全境界非初等」転換は k=9 でも
   戻らない**。崩壊二次式はどの P も割らない（2 孤立崩壊点 √3, 1+√2
   が境界でないことと整合）。
5. **既約性と代数的次数**: 6 余因子すべてが Q 上既約（機械検証可能な
   証明書つき）・有理根なし（完全な有理根定理）。境界根の次数は
   10, 16, 8, 17, 16, 10。
6. **C9 構造との整合**: 3 交換点（K2663・いずれも初等）は
   cot(7π/32) ∈ (B1,B2)・cot(3π/28) ∈ (B3,B4)・cot(π/17) ∈ (B5,B6)
   と各区間内にちょうど 1 つ。境界はすべて非初等なので交換点と重ならず、
   3 区間は自明でない幅を持つ。

## 新手法（k8bounds になかったもの）

- **s-side ノルム次数証明書**（B5・新規）: 回文タワー証明書の z-side 判定
  （deg(t*) = 2m ⟺ (z*²−4)(z*+2) ∈ Q(z*)² をノルムの非平方性で否定）
  は N((z*²−4)(z*+2)) = 2⁴²/5⁶ が**有理平方**になり初めて inconclusive。
  代わりに s* = t*−1/t* 経路: β* := y*²−4 = s*² は最小多項式
  B(S) = H(S+4) = 25S⁴−784S³+3808S²−3328S+256（既約）を持ち、
  (a) N(β*+4) = 131072/25 非平方 → Q(y*) は Q(β*) の 2 次拡大、
  (b) W(S) = B(S²)（8 次）既約 → deg(s*) = 8 → β* は Q(β*) の非平方元、
  (c) N(β*(β*+4)) = 2²⁵/5⁴ 非平方 → Q(s*) ≠ Q(y*) → s* ∉ Q(y*) →
  T² − y*T + 1 は Q(y*) 上既約 → deg(t*) = 16 → C16 既約。
  z-side・s-side とも inconclusive なケースの将来の出現は要監視。

## 新現象（k=8 との差分）

- **B4 の P は自身が Q 上既約・次数 17（素数）**: 6 境界で初めて初等因子
  を一切持たない（t 因子なし = P(0) ≠ 0）。境界根の代数的次数が 16 を
  超える初ケースで、deg 17 はラダー初の素次数境界。
- 6 本の P がすべて同次数 17（k=8 は 15/16 混在）。
- 6 境界中 5 つが pair-xspan 構造（k=8 は B1/B2 が window）。k=9 は
  B4 のみ window（H₃−H₄）。
- B3 の (t²+1)⁴ はラダー最高次数の t²+1 冪（k=8 B2 は (t²+1)³）。
- B6 が唯一の s = −1（区間 3 で x₈ < 0・C9 で初めて 2|x₉| が低 t 側に
  なることと整合）。
- B1 の C10 は単一素数では既約にならず Dedekind パターン細分が必要
  （k=8 では B2 のみだった）。

## own bug 開示（出版前修正・出力への影響なし）

k8bounds.py からの機械変換で (i) タワー次数のハードコード deg 6/12
（k=8 の m=3 固定）を一般化 2m/4m に修正、(ii) B2 の
`irred_cert_full_C` 再代入抜けで一時 unresolved になった箇所を修正、
(iii) コメントに残った k=8 由来の誤記（"k=8 collapse quadratics"・
"real z_8"）を訂正。いずれもコメント・コード一般化のみで出力 JSON は
不変（修正後に fresh 2 回実行で byte 一致を確認）。

## 限界・次課題

- 本項は境界の局所認証まで。「failure 集合 = 3 区間 + 2 孤立点」の
  全称証明は k9full（K2652 の C6 機械証明手法の k=9 版・候補ごとの
  全領域 Sturm 符号解析）が次課題。6 境界認証はその必需部品。
- 境界根 6 個の Galois 群の同定（B4 の C17 の群構造など）は未調査。
- verdicts 不消費・11×11 空盤 UNKNOWN 不変・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。
