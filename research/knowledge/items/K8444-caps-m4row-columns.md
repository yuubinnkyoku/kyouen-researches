---
id: K8444
title: "CAPS クロス除数問題 t=0 列の全盤面完全センサス: Census COLUMNS (v=1 a≤345・v=2 a≤575・v=3 a≤405・v=4 a≤450 の 1,755 盤面・412,425 セルを NumL 行→差分表の独立実装で全走査。負集合は全盤面でちょうど連続帯 [a+1−j*(a), a+1]・違反 0 (K8401 BAND-CHARACT 等号を v=1/v=4 は初めて・v=2/v=3 は窓拡張)、帯の下のゼロはちょうど構造ゼロブロック [0, ⌊(a−1)/(v+1)⌋] でブロックと帯の間は厳格正 (DK-ZEROS・全盤面・NumL の t=0 重複度 = ⌊(a−1)/(v+1)⌋+1 と等価)、v=1 階段 A_j(1) を初抽出 (j≤65・閉形式 ⌈13(j−1)/3⌉+j は j∈[6,65] で 60/60・例外 j∈{1,2,3,5})、v=2 階段 j≤75 (K8401 pin 26/26・e則 73/73・LAW-COLA m≤10)、v=3 階段 j≤23 (pin 9/9・閉形式 22/22 = slip law regime 1)、v=4 は負が a∈[6,17] のみ・j*≤1・A_1(4)=6・フロンティア空 (NOFRONT-V4 と整合)、K8401 pin 26+9・K8440 公開表 26+34+8・K8442 法則を独立実装で再現 (60/73/22) + 掃引下限 cap の真値 5/9/5。**有限センサスであり全称定理ではない**)"
kind: computation
status: computed
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, t0-column, sign-structure, band-structure, staircase-thresholds, frontier-map, near-diagonal-pattern, structural-zeros, finite-census, independent-verification, closed-form-conjecture, residue-class-law, band-width-growth]
aliases: []
relations:
  - extends K8401
  - verifies K8401
  - verifies K8440
  - verifies K8442
  - supports K8442
  - related K8443
  - related K8441
artifacts:
  - path: research/experiments/caps-m4row-columns-20270101/README.md
    role: source
  - path: research/experiments/caps-m4row-columns-20270101/scripts/probe_columns.py
    role: source
    note: 決定論的センサス生成器 (再生成で byte-identical)
  - path: research/experiments/caps-m4row-columns-20270101/scripts/verify_columns.py
    role: verifier
    note: fail-closed 検証器 (meta・band 1..4・laws・xcheck・tamper)
  - path: research/experiments/caps-m4row-columns-20270101/output/columns_census.json
    role: data
  - path: research/experiments/caps-m4row-columns-20270101/MANIFEST.sha256
    role: manifest
---

# K8444: t=0 列の全盤面完全センサス Census COLUMNS

## 内容

caps m=4 row クロス除数問題の t=0 列 d_k(0)|(a,v) を、盤面単位で
丸ごと全走査した。公開済み frontier-arith / frontier-deep セマンティクス
の NumL_a(a,t,v) を t = 0..a+1 で評価し、in-place 前進差分表から
列全体 (k = 0..a+1) の符号構造を厳密整数演算で記録する。
**K8442 の O(j) 増分評価器とは独立な実装**であり、アルゴリズム経路が
異なる相互検証になっている。

ウィンドウ: v=1 a ∈ [6,345] (340 盤面)、v=2 [6,575] (570)、
v=3 [6,405] (400)、v=4 [6,450] (445)。計 1,755 盤面・412,425 セル。

## 結果 1: 帯同値 (contiguity) — 違反 0

全 1,755 盤面で、負集合はちょうど連続帯 [a+1−j*(a), a+1]
(j*(a) = a+1−k_lo、k_hi = a+1) と一致した。K8401 BAND-CHARACT の
等号確認 (v=2 a≤200・v=3 a≤160) を v=1 (a≤345) と v=4 (a≤450) は
初めて確立し、v=2 (a≤575)・v=3 (a≤405) は窓拡張した。
包含方向 (K8401) を除けば、等号はいまだ有限確認である
(全称化は A_j の j 単調性に依存)。

## 結果 2: DK-ZEROS 不変量 — 違反 0

全盤面で、帯の下のゼロはちょうど構造ゼロブロック
k ∈ [0, ⌊(a−1)/(v+1)⌋] に位置し、ブロックと k_lo の間のセルは
すべて厳格に正 (ゼロ・負ともになし)。K8442 の帯内ゼロ公式
(スライス表記 k ≤ ⌊(j−1)/v⌋) の列表記版に一致し、さらに
「ブロック外・帯下にゼロなし」「間隙は正」まで確定した。
言い換えると NumL_a(a,t,v) の t=0 における根の重複度は
ちょうど ⌊(a−1)/(v+1)⌋+1 (全盤面)。この重複度公式の全称証明は
K8406 T-FACTOR の積分解から可能そう (次課題)。

## 結果 3: v=1 階段の初抽出

A_j(1) (j = 1..65) を抽出した (K8401 は v=2/v=3 のみ pin 済みで
v=1 階段は未抽出だった)。

  A_j(1) = ⌈13(j−1)/3⌉ + j は j ∈ [6,65] で 60/60 完全一致。
  例外は j ∈ {1,2,3,5} のみ (A = 6, 6, 11, 22)。

FRONTIER-STAIR (K8443) により CONJ-FRONT1 (j ≥ 5) と等価で、
例外 j=5 は CONJ-FRONT1 の定義域外 (frontier j=4) に対応。
K8442 の 196/196 (j ≤ 200) と合わせ、独立 2 実装で同一法則。

## 結果 4: v=2 階段の拡張と LAW-COLA

A_j(2) を j ≤ 75 まで抽出。K8401 pin (j ≤ 26) は 26/26 完全再現。
K8442 v=2 剰余則の階段版 (K8443 系 3)
A_i(2) = (54(i−1) + e_{(i−1) mod 7})/7・e = [28,30,25,27,29,31,26]・
バンプ e=32 at (i−1) ≡ 2 (mod 7) ∩ [16,51] は i ∈ [3,75] で 73/73
(例外 A_1 = A_2 = 6)。LAW-COLA (A_{7m−1} = 54m−11・A_{7m} = 54m−4、
m ∈ [1,10]) は 20/20。本センサスの発見経路では LAW-COLA と
バンプ窓による colB 位置シフト (剰余 3→4→3 のドリフト) として
独立に観測され、K8442 の e 表・バンプ窓 [16,51] と完全に同一の
構造だった (2 つの独立な発見経路が同じ法則に収束)。

## 結果 5: v=3 階段

A_j(3) を j ≤ 23 まで抽出。K8401 pin (j ≤ 9) は 9/9 完全再現。
閉形式 A_j(3) = ⌈(35j−6)/2⌉ は j ∈ [2,23] で 22/22 (例外 A_1 = 6)。
K8443 系 5 により K8442 slip law regime 1 と等価。最初の slip
(frontier j=23 → 階段 i=24) は本窓のすぐ外で、K8442 の反例観測と
整合 (本窓内では K8440 旧法も完全一致していたことになる)。

## 結果 6: v=4 — 階段は A_1 のみ

v=4 では負セルは a ∈ [6,17] のみ: a ∈ {6,7} は帯 [a, a+1] (j* = 1)、
a ∈ [8,17] は上端セルのみ [a+1, a+1] (j* = 0、K8400 T0-BAND-VANISH
の c_a(4) < 0 側と整合)、a ≥ 18 は負なし。A_1(4) = 6 で j ≥ 2 の
階段値は窓内に存在せず、フロンティア表は空。NOFRONT-V4 (K8441) が
j ∈ [2,6] を全称で閉じており、本センサスは j ≥ 7 側の有限証拠
(a ≤ 450) を追加。「v=4 フロンティアは存在しない」構造を強く支持。

## 結果 7: 独立検証と掃引下限 cap の解決

独立実装 (NumL 行 → 差分表) により:
K8401 階段 pin 26+9、K8440 公開フロンティア表 (v=1 j∈[5,30]・
v=2 j∈[2,35]・v=3 j∈[1,8]) 26+34+8、K8442 法則 (v=1 CONJ-FRONT1
j∈[5,64]・v=2 e則+バンプ j∈[2,74]・v=3 regime 1 j∈[1,22])
60/73/22 をすべて完全再現。掃引下限 k=10 で cap された表エントリの
真値は FRONTIER-STAIR で確定: k_f(1,1)=5・k_f(2,1)=9・k_f(1,2)=5。

## キット

caps-m4row-columns-20270101: probe_columns.py (決定論的生成器・
再生成 byte-identical・76秒) + verify_columns.py (fail-closed 検証器:
meta / band 1..4 (全盤面独立再計算・記録一致・帯同値・構造ゼロ位置・
帯下正値・階段一致) / laws (pin・公開表・閉形式・e則・LAW-COLA・
辞書恒等式・cap 真値) / xcheck (セル単位直接有限差分による独立経路
スポットチェック 9 境界 + v=4 境界 + A_2(2) 例外) / tamper 8/8 exit 1)。
`all` で一括 ALL PASS ~77 秒。

## エピステミックな位置づけ

本項目は**明示された有限窓の完了計算**であり全称定理ではない。
帯同値・DK-ZEROS・各閉形式・e則・LAW-COLA はすべて有限窓内の
完全列挙に基づく。恒等式 FRONTIER-STAIR (K8443) のみが無条件全称。
次課題: (a) v=1/v=3 階段閉形式の全称昇格 — K8401 EXP-POLY + TIE-UNIV
を (b1,b2) = (2,1) / (4,3) に適用し per-j 全称化、(b) DK-ZEROS 重複度
公式の K8406 T-FACTOR からの全称証明、(c) 帯同値の全称化 (A_j の
j 単調性の証明)、(d) v=4 の A_j (j≥2) 不存在の全称証明
(LEADFLIP-GEN + T-FACTOR 経由)。

check.py/build.py not run (PC unreachable, scheduled task). 11x11 empty
board UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the
chain owner's exclusive right.
