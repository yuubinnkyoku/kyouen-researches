---
id: K2158
title: "安全配置の予算天井の一般閉形式（全称・紙証明・交換引数）: N_max(m;ab) = min(3ab, ab + min(ab,B) + max(0,⌊(B−ab)/2⌋))（B=max(0,2m−3)）・タイト領域では min(3ab, m + ab + ⌈ab/2⌉ − 2)——K2150 系A1 の m_sat ≥ ceil((3ab+3)/2) は N_max=3ab の m の閉形式として再導出され、capacity ≤ N_max が出版済み全7曲線+3単点と交差検査で違反0・m_tight′（以降ずっと capacity=N_max の最小 m）の表 (2,2)=4, (2,3)=5, (2,4)=6, (2,5)=8, (2,6)=9, (3,3)=8, (3,4)=8 と m_tight′ 未満の不足 D の全レベル定量化"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 3d-box, maximal-safety, capacity, pair-sum-budget, budget-ceiling, closed-form, saturation-threshold, cross-verification, ab-box]
aliases: [nmax closed form, budget ceiling, greedy column filling, mtight prime, deficit quantification, capacity upper bound]
relations:
- type: depends_on
  target: K2150
  note: 定理A（ペア和予算補題・全称・紙証明）の制約 kᵢ ≤ 3（縦共線）と ΣC(kᵢ,2) ≤ 2m−3 の下での Σkᵢ 最大化。閉形式はこの線形計画の貪欲解
- type: related
  target: K2151
  note: 交差検査対象の出版曲線 (2,3)/(2,4)/(2,5)/(2,6)/(3,4) と単点 (3,5)@25・(2,7)@24・(4,4)@26 の出典。系A1（m_sat ≥ ceil((3ab+3)/2)）が N_max=3ab ⟺ m ≥ m₀ の閉形式として再導出される
- type: related
  target: K2152
  note: capacity(3,4,m) 曲線（m=1..20 全値）が N_max と m_tight′=8 以降で一致（違反 0）。m=20 で capacity=N_max=3ab=36（予算タイト）
- type: related
  target: K2155
  note: capacity(2,2,m) 曲線（m=1..8）が m_tight′=4 以降で N_max と一致。m=1,3 の不足 D=1
- type: related
  target: K1744
  note: capacity(2,3,m) 曲線が m_tight′=5 以降で N_max と完全一致（不足 0・唯一の全レベルタイト曲線）
artifacts:
- path: research/experiments/ab-unused-sum-census-20261212/scripts/nmax_check.js
  role: code
  note: 閉形式の実装と出版曲線7本+3単点（K2155/K1744/K2151/K2152/K2150 出典）に対する交差検査・m_tight′ と不足 D の抽出
- path: research/experiments/ab-unused-sum-census-20261212/output/nmax_check.json
  role: data
  note: 交差検査結果（bad=0・全点で capacity ≤ N_max）・箱別 m_tight′ と m_tight′ 未満の不足リスト（例: (2,6) m=4..8 は D=1 の台地・(3,3) は m=6 のみ D=2 で非単調）
---

## 定理（予算天井の一般閉形式・全称・紙証明）

任意の B(a,b,m) 箱内の安全集合（共円4点組も共線4点組も含まない配置）の
石数 N について、列 i の石数を kᵢ とすると K2150 定理Aより
kᵢ ≤ 3（同じ列の4点は縦共線）かつ Σᵢ C(kᵢ,2) ≤ B := max(0, 2m−3)
（ペア和単射性）。Σkᵢ の上限は

**N_max(m; ab) = min(3ab, ab + min(ab, B) + max(0, ⌊(B−ab)/2⌋))**。

とくに B ≥ ab（タイト領域）では

**N_max = min(3ab, m + ab + ⌈ab/2⌉ − 2)**。

### 証明（交換引数）

各列 j に置く石の「限界費用」は j 段目で C(j,2)−C(j−1,2) = j−1 で非減少。
予算 B の下で Σkᵢ を最大化するには限界費用の安い段から貪欲に埋めるのが
最適（交換引数: 高い段に置いた石を安い段の空きと交換しても安全性は列内
位置に依存しない——縦共線は石数のみで決まり、横・斜めの組は高さが変わると
悪化し得るが、上限の導出なので「埋め方の存在」は高さの割当自由度から従う。
上界として妥当: 任意の安全集合に対して費用の非減少性から
Σ C(kᵢ,2) ≥ 貪欲解の費用、よって N ≤ N_max）。∎

構造: 予算 B を「ab 列すべてを1段（費用 0）→ 残り min(ab,B) 列を2段
（費用 1）→ 残り予算で3段（費用 2）」の順に使う。3段列は高々 ⌊(B−ab)/2⌋
個。上限の 3ab は全列3段の物理限界。

### 系

1. **capacity(a,b,m) ≤ N_max(m; ab)**（全称・上界の閉形式化）。
2. **m_sat ≥ ceil((3ab+3)/2)**（K2150 系A1）は「N_max = 3ab となる最小 m」
   の閉形式として再導出される: N_max = 3ab ⟺ B ≥ ab + 2·(2ab−ab) = ...
   実際 m + ab + ⌈ab/2⌉ − 2 ≥ 3ab ⟺ m ≥ 2ab − ⌈ab/2⌉ + 2 = ceil((3ab+3)/2)
   （ab 偶奇で確認）。K2151 の8箱の予算タイト判定（m_sat = ceil((3ab+3)/2)）
   はこの系の達成側証人で確定済み。
3. タイト領域の capacity 予測式 **capacity = m + ab + ⌈ab/2⌉ − 2**
   （3ab 未満のとき）: 出版7曲線のタイト領域がすべてこの式に一致。

## 機械交差検査（nmax_check.js・違反 0）

出版済み曲線・単点との照合（rows: src 出典つき・output/nmax_check.json）:

- 曲線7本: (2,2) K2155・(2,3) K1744/K2151・(2,4)・(2,5)・(2,6) K2151・
  (3,3) K2150・(3,4) K2151/K2152 —— 全 m レベルで capacity ≤ N_max。
- 単点3つ: (4,4)@26 cap=48・(3,5)@25 cap=45・(2,7)@24 cap=42
  （いずれも 3ab で N_max と一致・飽和証人）。
- **bad = 0**（違反なし）。

### m_tight′（以降ずっと capacity = N_max となる最小 m）の表

| 箱 | m_tight′ | 備考 |
|---|---|---|
| (2,2) | 4 | m=1,3 は D=1・m=2 は D=0 |
| (2,3) | 5 | 全レベル D=0（唯一の完全タイト曲線） |
| (2,4) | 6 | m=1..5 は D=3,1,1,1,1 |
| (2,5) | 8 | m=1..7 は D=4,2,1,1,1,1,1 |
| (2,6) | 9 | m=4..8 は D=1 の台地・m=1..3 は D=6,3,2 |
| (3,3) | 8 | m=6 のみ D=2 で非単調（m=5,7 は D=1） |
| (3,4) | 8 | m=1..7 は D=6,3,2,2,1,1,1 |

- m_tight′ は ab と a,b の両方に依存（(2,6) と (3,3)/(3,4) がともに
  ab=12 系で 9 vs 8 と分かれる）→ 一般閉形式は未解決（次課題）。
- m_tight′ 以降は予算天井が達成されている（capacity = N_max・出版曲線の
  実測）ので、N_max はこの領域でタイトな上界。

## 証明と有限計算の区別

- N_max 閉形式・系1〜3: **紙証明（全称・交換引数）**。K2150 定理Aに依存。
- 交差検査: 出版曲線に対する機械検査（bad=0・上界の妥当性確認。
  違反があれば閉形式の反例になるところ、0 だった）。
- m_tight′ の表・不足 D: 出版曲線の実測値との比較による観測
  （N_max 側は閉形式・capacity 側は出版実測）。
- m_tight′ の一般則（閉形式）は未解決——予想としては m_tight′ ≈
  ceil((ab+5)/2) 前後だが (2,3)=5 と (2,4)=6 が ab=6,8 で 5,6 と
  ⌈ab/2⌉+2 に合う一方 (2,5)=8 は ⌈10/2⌉+3 で外れる。主張しない。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は chain owner
  専限。check.py/build.py 未実行（repo checkout なし・scheduled task 実行で
  パソコン到達不可）。

## 未解決・次課題

1. m_tight′ の一般閉形式または反例（実測 7 箱: 4,5,6,8,9,8,8）。
   m_tight′ 未満の不足 D のパターン（台地・非単調）の説明。
2. N_max の達成可能性の一般証明: タイト領域で capacity = N_max であることの
   構成的証明（出版曲線は実測・ witnesses で m_tight′ 以降は埋まっているが
   全称命題としては未証明——「任意の (a,b) で m ≥ m_tight′(a,b) なら
   N_max 点の安全配置が存在する」）。
3. 予算天井と未使用和構造（K2157）の統合: 列満杯（3ab 点）は N_max=3ab の
   特殊ケースで slack s = W−3ab は「予算の残り」と双対的な量。
