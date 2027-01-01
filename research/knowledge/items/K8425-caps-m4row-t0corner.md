---
id: K8425
title: "CAPS クロス除数問題 t=0 列の小 a コーナー完全決定: Theorem T0-CORNER (a ∈ {2,3,4,5} の全 k・全整数 v ≥ 0 で d_k(0)|(a,v) の完全ゼロ/符号表・21行。機械完全: per-(a,k) 完全多項式恒等式 + Cauchy 境界 + Sturm 独立照合) + Lemma T-DEG-SMALL (a ∈ {2,3} では NumL の t 次数は 5 ≠ a+1・d_5(0)|(a,v) = 240v³・d_k ≡ 0 ⟺ k ≥ 6 — K8400 LEAD-T0 の「次数 a+1」「k ≥ a+2 で ≡0」は a ≥ 4 でのみ成立する精度注記) + Corollary V0-TOP (全 a ≥ 2 で d_{a+1}(0)|(a,0) = −(a+1)!・hand proof) + Corollary LEAD-T0-EXT (c_a 公式の a ∈ {4,5} 拡張) + Corollary CORNER-NEG (a=4 は t=0 列全体が ≤ 0・クリーン体制は (5,2) で初出現) + 帯外追加ゼロ (4,2)@v=1 (T2-EXACT 帯タイト性の a=4 での破れ) + AK1-UNIV (全 k ≥ 2 が a=k+1 負値例外を持つ: k=2 は v=1 のみ・k=3,4 は v ≥ 1 全域負・k ∈ [5,8] は {1,2} (既証明)・k ∈ [9,13] は観測 — K8418 K-EXACT-FIXED 括弧書き「k ∈ {2,3,4} は例外なし」を訂正)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, small-case-closure, machine-complete, cauchy-bound, sturm-certificate, closed-form, k-exact-fixed, ak1-exception-row, extra-zero, domain-precision]
relations:
  - extends K8404
  - extends K8406
  - extends K8414
  - extends K8418
  - extends K8420
  - extends K8424
  - corrects K8418
  - refines K8400
  - depends-on K8404
  - depends-on K8406
  - related K8422
  - related K8423
artifacts:
  - research/experiments/caps-m4row-t0corner-20270101/README.md
  - research/experiments/caps-m4row-t0corner-20270101/scripts/verify_t0corner.py
  - research/experiments/caps-m4row-t0corner-20270101/output/t0corner_verification.json
  - research/experiments/caps-m4row-t0corner-20270101/MANIFEST.sha256
scope: |
  t=0 列 d_k(0)|(a,v) の既刊全称定理群 (T1 a ≥ 4・T_k-EXACT
  (k ≤ 8) a ≥ 6 側・LEAD-T0・V4-LOW a ≥ 8) はすべて a ≥ 6 を
  中心に構成され、小 a コーナー a ∈ {2,3,4,5} は未開拓だった。
  本項目はコーナーを全 k・全整数 v ≥ 0 で完全決定する。
  スライス構成は K8424 までの系列と異なり k ≤ 8 固定ではなく
  a 固定 (行) であり、t=0 列の「行方向」の最初の完全決定である。

  **Theorem T0-CORNER (機械完全・21 行)**: 各 a ∈ {2,3,4,5} について
  d_k(0)|(a,v) ≡ 0 は k > KMAX(a) でちょうど成立し (KMAX = 5,5,5,6)、
  k ∈ [1, KMAX(a)] の各 (a,k) について d_k(0)|(a,v) の全整数
  v ≥ 0 におけるゼロ集合と符号は次の表の通り (0 = ゼロ、−/+ は
  区間内の全整数でその符号、∞ は v → ∞):

  | a,k | 閉形式 (因数分解) | チャート |
  |---|---|---|
  | 2,1 | v(4v³−24v²+40v−21) | 0@{0}, −@[1,3], +@[4,∞) |
  | 2,2 | 2v(28v³−56v²+16v+3) | 0@{0}, −@{1}, +@[2,∞) |
  | 2,3 | 6(24v⁴+14v³−30v²+2v−1) | −@{0}, +@[1,∞) |
  | 2,4 | 48v²(2v²+9v−3) | 0@{0}, +@[1,∞) |
  | 2,5 | 240v³ | 0@{0}, +@[1,∞) |
  | 3,1 | 2v(v−1)(2v²−12v+15) | 0@{0,1}, −@[2,4], +@[5,∞) |
  | 3,2 | 4v(14v³−34v²+9v+7) | 0@{0}, −@{1}, +@[2,∞) |
  | 3,3 | 12v²(12v²+5v−21) | 0@{0}, −@{1}, +@[2,∞) |
  | 3,4 | 24(4v⁴+18v³−8v²−2v−1) | −@{0}, +@[1,∞) |
  | 3,5 | 240v³ | 0@{0}, +@[1,∞) |
  | 4,1 | −3v(v−1)(v−2) | 0@{0,1,2}, −@[3,∞) |
  | 4,2 | −6v(7v−2)(v−1) | 0@{0,1}, −@[2,∞) |
  | 4,3 | −36v(3v²+3v−2) | 0@{0}, −@[1,∞) |
  | 4,4 | −24v(3v²+21v+8) | 0@{0}, −@[1,∞) |
  | 4,5 | −120(3v²+3v+1) | −@[0,∞) |
  | 5,1 | ≡ 0 (K8404) | 全 v で 0 |
  | 5,2 | 16v(2v−1)(v−1) | 0@{0,1}, +@[2,∞) |
  | 5,3 | −24v(4v²−15v+5) | 0@{0}, +@[1,3], −@[4,∞) |
  | 5,4 | −192v(7v−3)(v+1) | 0@{0}, −@[1,∞) |
  | 5,5 | −240v(11v²+22v+6) | 0@{0}, −@[1,∞) |
  | 5,6 | −720(2v³+6v²+4v+1) | −@[0,∞) |

  証明の構造 (機械完全・有限センサスではない): (1) 各 (a,k) で
  d_k(0)|(a,v) を v の多項式として補間点数 > 次数で完全同定 (G1)、
  (2) 実根はすべて Cauchy 境界 B = 1 + max|a_i|/|lead| 以下ゆえ
  v > B で符号一定、境界までの全整数を厳密評価 (G2)、「全 v ≥ 0」
  は厳密帰結、(3) Sturm 列による独立経路で単位区間毎の実根数
  パリティが符号反転と厳密一致 (G3)。

  **Lemma T-DEG-SMALL (hand proof)**: a ∈ {2,3} では ∏_{j=4}^{a−1}
  が空積となり t2 = 2(t−1)t·∏_{i=0}^{2}(tv−i) が唯一の t⁵ 項
  (lead 2v³) を持ち、他の5項は t 次数 ≤ 4。よって NumL の t 次数は
  5 ≠ a+1 で、d_5(0)|(a,v) = 5!·2v³ = 240v³ (完全恒等式)、
  d_k ≡ 0 ⟺ k ≥ 6。**K8400 LEAD-T0 の精度注記**: 「t 次数 = a+1」
  「k ≥ a+2 で d_k ≡ 0」は a ≥ 4 でのみ成立 (a=4,5 は kit G4 で
  恒等式確認済み・c_a 公式も a ∈ {4,5} にそのまま拡張)。a ∈ {2,3}
  では消失閾値は k ≥ 6 > a+2 で、k = a+2 行 ((2,4), (3,5)) と
  k = a+3 行 ((2,5)) が非自明に存在する。K8400 kit は a ∈ [6,18] のみ
  検査しており内部矛盾はない。

  **Corollary V0-TOP (全 a ≥ 2・hand proof)**: d_{a+1}(0)|(a,0) =
  −(a+1)!。証明: (1) v=0 では tv = 0 ゆえ t1,t2,t3,t5,t6 は消え、
  t4 = (t−a)t·∏_{j=1}^{a−1}(t−j) も t ∈ [0,a] で消える (t=0 は t 因子・
  t ∈ [1,a−1] は j=t 因子・t=a は (t−a) 因子) ⟹ NumL_a(a,t,0) = 0
  (∀t ∈ [0,a])、(2) t=a+1, v=0 では t4 = 1·(a+1)·a! = (a+1)! のみ
  残り NumL = −(a+1)!、(3) d_{a+1}(0)|(a,0) = NumL(a+1,0)。
  併せて v=0 は k ≤ a で構造的ゼロ。

  **Corollary CORNER-NEG**: 全 a ∈ {2,3,4,5} で t=0 列は厳密負値を
  含む。特に a=4 は全 k ∈ [1,5] 行が負値を取り列全体 ≤ 0。
  非負行は (5,1) (≡0) と (5,2) のみで、「帯外正」クリーン体制は
  (5,2) で初めて出現する。

  **帯外追加ゼロ**: v ≥ 1 かつ band = ⌊(a−1−k)/k⌋ 外のゼロは
  コーナー内でちょうど (4,2)@v=1 の1点 (+退化スライス (5,1))。
  T2-EXACT (K8409) の帯タイト性 (帯外ゼロなし) は a ≥ 6 では
  全称だが a=4 で破れる (a=3,5 の k=2 行はタイト)。

  **AK1-UNIV (部分的定理 + 観測)**: 全 k ≥ 2 が a=k+1 行に負値例外を
  持つ: k=2 (a=3) は v=1 のみ (−16)、k=3 (a=4) と k=4 (a=5) は
  v ≥ 1 全域で負 (−144, −1536 at v=1)、k ∈ [5,8] はちょうど
  {1,2} (T5..T8-EXACT (2) で証明済み)、k ∈ [9,13] は {1,2} 
  (有限観測 v ≤ 120)。**K8418 の K-EXACT-FIXED 括弧書き
  「k ∈ {2,3,4} は例外なし」は全称主張としては誤り** (a=k+1 行は
  T_k-EXACT 定義域 a ≥ 6 の外だが、行自体は負値例外を持つ)。
  正しい読み: a=k+1 例外は k に普遍であり、{1,2} パターンは
  k ≥ 5 で安定、k ∈ {3,4} は全域負、k=2 は v=1 のみ。
  K8422 開放課題 (b)「a=k+1 例外行の一般則」への小 a 側の寄与。

  **AK2-ROWS**: a=k+2 行の違反は k ∈ {2,3} ((4,2): v ≥ 2 全域負・
  (5,3): v ≥ 4 全域負、ともに本項目で証明) と k ∈ [9,11]
  (v=1、有限観測・K8411 G7-KMAP と整合)。k ∈ [4,7] は
  T4..T7-EXACT でクリーン。K8411 G7-KMAP のセンサス下限
  a ≥ 6 より下の違反行 k ∈ {2,3} を補完する。

  **開放課題**: (a) AK1-UNIV の全称化 (k ≥ 9 で {1,2} パターン、
  v=1 での一般 k 閉式 — v=1 では NumL(k+1,t,1) = 0 (∀t ≤ ⌊k/2⌋)
  かつ t ∈ (k/2, k] では 4t1+2t2−2t3−t4 のみ、という構造は
  一般 k の出発点)、(b) (5,3) 型符号反転 (+@[1,3], −@[4,∞)) の
  a ≥ 6 側での対応物の有無、(c) k=a 行の v=0 構造的ゼロと
  band=−1 の整合の一般化 (k=a 行は本コーナーでは (2,2),(3,3),
  (4,4),(5,5) の4行)。
evidence: |
  専用 kit research/experiments/caps-m4row-t0corner-20270101/
  (README.md + scripts/verify_t0corner.py +
  output/t0corner_verification.json + MANIFEST.sha256):
  9 ゲート ALL PASS (~0.2 秒・5,216 チェック)・決定論的
  (再実行で byte-identical、md5 0145dee6ad20fceafbad9f5b72f47565、
  timing は hash 対象外)・stdlib のみ・完全数 (Fraction)・
  fail-closed。
  G1-IDENT 466 (21 行の per-(a,k) 完全多項式恒等式: 補間点 > 次数 +
  20 追加点 + pin 係数 + 因数分解形展開照合。(5,1) は ≡0 を 26 点で) /
  G2-CHART 212 (Cauchy 境界 + 全整数厳密評価による完全チャート照合・
  チャートの分割構造検査) / G3-STURM 101 (独立経路: Sturm 実根数
  パリティ vs 符号反転・境界超 1000 区間に根なし) /
  G4-TDEG 227 (240v³ 恒等式・k ≥ 6 で ≡0 (a ∈ {2,3})・k ≥ a+2 で
  ≡0 (a ∈ {4,5}) の完全恒等式・c_a 公式 a ∈ {4,5} 拡張・V0-TOP
  pin a ∈ [2,8]) / G5-T1X 6 (K8404 クロスチェック + a ∈ {2,3}
  不成立 witness (2,4)=44 vs −36, (3,2)=−4 vs −12) /
  G6-BAND 1,281 (DK-ZEROS 帯 + 帯外追加ゼロ完全センサス (v ≤ 60) +
  v=0 構造 (k ≤ a で 0・k=a+1 で −(a+1)!・k > a+1 行は pin)) /
  G7-CENSUS 2,592 (a ∈ [2,5] × k ∈ [1,8] × v ∈ [0,80] グリッド) /
  G8-AK1 322 (a=k+1 行 k ∈ [2,13]・a=k+2 行 k ∈ [2,11] の例外
  パターン pin・大粒点 v ∈ {30,60,120}) /
  G9-TIE 9 (K8414/K8418/K8420/K8424 出版例外値 + K8418 訂正ピン
  (−16, −144, −1536))。
  捏造テスト 7 種 fail-closed 確認 (diff0 二項符号・engine t1
  選択的破壊 (t 非依存の定数シフトは全 k 階差で消えて検出不能な
  ため t 依存破壊を採用・この教訓自体が本 kit の成果)・LEAD-T0
  指数・V0-TOP pin・K8404 witness・AK1 例外集合・K8418 訂正ピン、
  いずれも検出・exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem T0-CORNER は機械完全 (hand proof 不要の厳密帰結):
  (i) per-(a,k) 多項式恒等式は補間点数 > 次数で完全 (G1)、
  (ii) 「全 v ≥ 0」は Cauchy 境界 (標準定理) + 境界内全整数厳密評価
  + 境界超符号一定の厳密帰結 (G2)、(iii) Sturm は独立経路 (G3)。
  T-DEG-SMALL・V0-TOP は hand proof (6項の次数管理・v=0 構造消滅の
  6行証明) で、機械は完全恒等式・pin で支持。AK1-UNIV・AK2-ROWS は
  k ∈ {2,3,4} (本項目の定理の一部) と k ∈ [5,8] (T5..T8-EXACT
  既証明) を除き有限観測 (v ≤ 120) であり全称主張しない。
  K8418 括弧書きの訂正は関係性 (corrects) で表現し K8418 本体は
  編集していない (K8422 が K8419 に対して採用したのと同一規約)。
  verdicts は不消費。全行 adoption-pending scratch。
  WIN/LOSS 判定は chain owner 専権。
