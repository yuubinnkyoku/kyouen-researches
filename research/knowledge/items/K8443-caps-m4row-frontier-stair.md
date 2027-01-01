---
id: K8443
title: "CAPS クロス除数問題 階段と近対角フロンティアの辞書: Proposition FRONTIER-STAIR (k_frontier(j,v) = A_{j+1}(v) − j — K8401 STAIR-T0 の階段 A_j(v) と K8439/K8440/K8442 の近対角符号フロンティア k_f(j,v) が純粋な再パラメータ化 a=k+j で同一視される無条件恒等式。傾き恒等式 σ_stair = σ_frontier + 1 (16/3 = 13/3+1・54/7 = 47/7+1・35/2 = 33/2+1)、CONJ-FRONT1 ⟺ v=1 階段閉形式 ⌈13(j−1)/3⌉+j、K8442 v=2 剰余則の階段版 A_i(2) = (54(i−1)+e_{(i−1) mod 7})/7 (73/73・LAW-COLA はその系)、v=3 slip law regime 1 の階段版 ⌈(35i−6)/2⌉ (22/22)、K8401 STAIR-GAPS の解決 (7-ギャップの剰余クラス構造 + バンプ窓シフト + 原文 j=17 は j=18 の誤記)、掃引下限 k=10 で cap された表エントリの真値 k_f = 5, 9, 5 — 階段プログラムとフロンティアプログラムの統一)"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, t0-column, sign-structure, staircase-thresholds, frontier-map, near-diagonal-pattern, reparametrization-identity, arithmetic-law, residue-class-law, slip-law, band-width-growth]
aliases: []
relations:
  - related K8401
  - related K8439
  - related K8440
  - related K8441
  - related K8442
artifacts:
  - path: research/experiments/caps-m4row-columns-20270101/README.md
    role: source
    note: 辞書の数値確認 (変換後法則の全点一致) を含むキット
  - path: research/experiments/caps-m4row-columns-20270101/scripts/verify_columns.py
    role: verifier
    note: fail-closed 検証器 (辞書恒等式・変換法則・pin 回帰を検証)
  - path: research/experiments/caps-m4row-columns-20270101/output/columns_census.json
    role: data
    note: 階段・フロンティア表 (辞書で相互導出可能な形で収録)
---

# K8443: 階段と近対角フロンティアの辞書 FRONTIER-STAIR

## 内容

caps m=4 row クロス除数問題の t=0 列を巡る 2 つの研究プログラム —
K8401 の階段 A_j(v) (帯下端の per-j 遷移) と K8439/K8440/K8442 の
近対角符号フロンティア k_frontier(j,v) (対角オフセット j スライスの
最初の負セル) — が、実は同じ対象の 2 つの座標系だったことを恒等式
として確定する。いずれの側の結果ももう一方の側にそのまま変換できる。

## Proposition FRONTIER-STAIR (無条件・hand proof)

定義 (K8401): A_j(v) = min{a ≥ max(6,j) : d_{a+1−j}(0)|(a,v) < 0}。
定義 (K8439/K8440/K8442): k_frontier(j,v) = min{k ≥ 1 : d_k(0)|(k+j,v) < 0}
(数学的な「最初の負」。掃引下限 k ≥ 10 付きの公開表は、真値が 10 未満の
ときエントリが 10 に cap される)。

**主張**: 任意の v ≥ 1, j ≥ 1 について、A_{j+1}(v) が存在することと
k_frontier(j,v) が存在することは同値であり、存在するとき

  k_frontier(j,v) = A_{j+1}(v) − j。

**証明**: a = k + j は {k ≥ 1} → {a ≥ j+1} の全単射で、スライス j の
セル d_k(0)|(k+j,v) は階段 j+1 のセル d_{a+1−(j+1)}(0)|(a,v) と
同一 (k = a+1−(j+1) = a−j)。負セルの集合は同じものを添字付け直した
だけなので min k = min a − j。□

純粋な再パラメータ化であり、いかなる仮定 (帯の連続性・単調性・
多項式性) も不要。価値は、K8401 と K8439 以降が互いを参照せずに
進んでいた 2 プログラムの結果を相互に変換可能にする点にある。

## 系 1: 傾き恒等式

A_j(v) ~ σ·j ならば k_frontier(j,v) = A_{j+1} − j ~ (σ−1)·j、すなわち

  **σ_stair = σ_frontier + 1**。

実測: v=1 は 16/3 = 13/3 + 1、v=2 は 54/7 = 47/7 + 1、v=3 は
35/2 = 33/2 + 1 (regime 1)。K8442 の v=3 漸近傾斜候補 446/27 は
階段側では 473/27 に対応する。

## 系 2: CONJ-FRONT1 ⟺ v=1 階段閉形式

k_frontier(j,1) = ⌈13j/3⌉+1 (j ≥ 5) ⟺ A_i(1) = ⌈13(i−1)/3⌉+i (i ≥ 6)。
K8444 の独立センサス: 階段側 60/60 (i ∈ [6,65]、例外 i ∈ {1,2,3,5} は
ちょうど CONJ-FRONT1 の定義域 j ≥ 5 の外側 j = i−1 ∈ {0,1,2,4})。
K8442: フロンティア側 196/196 (j ∈ [5,200])。2 つの独立実装が
同じ法則を確認。

## 系 3: v=2 剰余則の階段版 (LAW-COLA はその系)

K8442 の k_frontier(j,2) = (47j + e_{j mod 7})/7、e = [28,30,25,27,29,31,26]、
バンプ e=32 at j ≡ 2 (mod 7) ∩ [16,51]、例外 j=1 は、辞書で

  **A_i(2) = (54(i−1) + e_{(i−1) mod 7})/7** (i ≥ 3、例外 A_1 = A_2 = 6、
  バンプ e=32 at (i−1) ≡ 2 (mod 7) ∩ [16,51])

に変換される。K8444: 73/73 (i ∈ [3,75])。K8401 の pin 済み A_j(2)
(j ≤ 26) を含み、j ≤ 151 (K8442 の j ≤ 150 + 辞書) まで有限確定。
特に A_{7m−1}(2) = 54m−11・A_{7m}(2) = 54m−4 (LAW-COLA、K8444 で
m ≤ 10) は e_6 = 26・e_0 = 28 から直ちに従う。

## 系 4: K8401 STAIR-GAPS の解決

K8401 が「ギャップの周期性は観測としてのみ主張 (定理化は未解決)」と
した v=2 階段ギャップの構造は、系 3 の剰余則で完全に決まる:
7-ギャップは (i−1) ≡ 2, 6 (mod 7) の剰余クラスに正確に位置し
(各 7 ブロックに 2 個)、バンプ窓 i ∈ [17,52] では ≡2 クラスの
7-ギャップが +1 シフトして (i−1) ≡ 3 に現れる。i ≤ 26 の位置は
7, 10, 14, 18, 21, 25 — K8401 本文の「j=17」は j=18 の誤記
(同項目の pin 済み値 A_17 − A_16 = 128 − 120 = 8 が 7-ギャップで
ないことから確定)。剰余クラス則自体の全称昇格は K8442 法則の
証明待ち (P_j 符号主張への帰着、K8441/K8442 次課題)。

## 系 5: v=3 slip law regime 1 の階段版

K8442 の slip law k_frontier(j,3) = (33j + g_j)/2 の regime 1
((g_奇, g_偶) = (29,30)、j ≤ 22) は、辞書で

  **A_i(3) = ⌈(35i−6)/2⌉** (i ∈ [2,23]、例外 A_1 = 6)

に変換される (K8444: 22/22)。最初の slip (frontier j = 23) は
階段 i = 24 で発生し、K8444 の窓 (i ≤ 23) のすぐ外 — 両センサスは
整合。K8440 の旧 CONJ-FRONT3 ⌈(33j+29)/2⌉ が j ≤ 22 で完全一致
していた事実も、辞書で「階段 ⌈(35i−6)/2⌉ が i ≤ 23 で成立」と
同じ主張だったことがわかる。

## 系 6: 掃引下限 cap の解決

K8440/K8442 の公開表で k=10 のエントリ (v=1 の j=1,2・v=2 の j=1)
は真値が掃引下限未満であることを意味する。辞書により真値は
階段から確定: **k_f(1,1) = A_2(1) − 1 = 5、k_f(2,1) = A_3(1) − 2 = 9、
k_f(1,2) = A_2(2) − 1 = 5**。v=2 の法則の「例外 j=1 → 10」は
(cap でなく真値としても) 法則値 11 から外れる genuine な例外で、
階段側では A_2(2) = 6 として現れる。

## 系 7: v≥4 の読み替え

NOFRONT-V4 (K8441: j ∈ [2,6]・v ∈ [4,12] でフロンティア空、全称) は
階段側では「A_3(v) .. A_7(v) が存在しない」と読み替えられる
(j=1 は K8430 で A_2(v) も含む)。K8444 は v=4 の j ≥ 8 についても
窓内 (a ≤ 450) で負なしを確認。LEADFLIP-GEN の主導係数符号と
合わせ「v=4 の階段は A_1(4) = 6 のみ」という構造が強く支持される
(A_1(4) = 6 自体は K8444 の有限確認)。

## エピステミックな位置づけ

FRONTIER-STAIR 恒等式自体は**無条件の全称命題** (自明な再パラメータ化
だが、2 プログラムの未接続性を解消する)。変換後の法則のエピステミック
状態は変換元と同じ: v=2 剰余則・v=3 slip law・CONJ-FRONT1 は有限
センサス (K8442: j ≤ 150/140/200、K8444: 独立確認 j ≤ 74/22/64)。
v=1/v=3 階段閉形式の全称昇格は K8401 の EXP-POLY + TIE-UNIV 手法の
(b1,b2) = (2,1) / (4,3) への適用が本命 (次課題)。

check.py/build.py not run (PC unreachable, scheduled task). 11x11 empty
board UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the
chain owner's exclusive right.
