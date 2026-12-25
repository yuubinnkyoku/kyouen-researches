---
id: K3291-odd-mstar
kind: theorem-package
status: proved
topics: product-code, minimum-weight, closed-form, arithmetic-optimization, all-odd-regime, census-formula, slice-recovery, gap-criterion, general-k
aliases: [ODD-MSTAR, THM-ODD-MSTAR all-odd general k>=2 closed form M* = N·max(F1,F2) F1 = (D-4)/D F2 = (C-2)(D-2)/(CD) D = max d_i C = second largest d_i multiplicity-inclusive hence min(Prod E_d_i) = (N-M*)/2 closed form proof zero-negative tuples max = one gentle step on largest dim even-negative tuples max = two largest dims at bottom (each |alpha_i|/d_i <= (d_i-2)/d_i remaining factors <= 1) 4+ negatives and negative+gentle combos strictly below F2, COR-GAP identity F1-F2 = 2(D-C-2)/(CD) gap criterion D-C >= 4 slice-only (largest-axis doubles m_D·C(D,2) words) D-C = 2 tie (slice + mixed extras m_D·C(D,2)+m_D·m_C·C·D words) D-C = 0 mixed-only (C(m_D,2)·D^2 words) complete closed-form census classification determined by the gap alone, resolves K3288 open (3,3,3)/(3,5,5) mixed-beats-slice condition as D=C case and extras as D-C=2 tie, upgrades K3290 finite optimization to closed form, enumspot 12 cases 20692980 words incl (9,9,9) 2^24, cfopt 316 tuples k=2..6 agreement with K3290 optimization]
relations:
  - type: resolves-open
    target: K3290
    note: "open_questions「M* を達成するタプルの閉形式構造 (どの因子を何段下げ・符号反転するかの一般則・混合語がスライスを下回る次元条件の陽な特徴付け)」の全奇部分を完全解決。M* = N·max((D−4)/D, (C−2)(D−2)/(CD))・分類は D−C のギャップのみで決まる。"
  - type: resolves-open
    target: K3288
    note: "open「全奇混合 min 語の一般則」の条件式を COR-GAP として閉形式化 (K3290 が有限最適化で解決済みの内容の閉形式アップグレード)。(3,3,3)/(3,5,5) 型 = D=C (混合のみ)・extra 30/35/70 型 = D−C=2 (tie)。"
  - type: depends_on
    target: K3290
    note: "THM-GENMIN/THM-ODDCEN の最適化 characterization とセンサス公式を閉形式の独立検証基準として使用 (cfopt 316 タプルで完全一致)。"
  - type: related
    target: K3235
    note: "全奇レジーム min 語のスライス/混合分類が次元ギャップ D−C のみで決まるという一行判定。"
artifacts:
  - research/experiments/oddmstar-2145z-20261225/README.md
  - research/experiments/oddmstar-2145z-20261225/scripts/verify_oddmstar.py
  - research/experiments/oddmstar-2145z-20261225/outputs/verify_oddmstar.json
  - research/experiments/oddmstar-2145z-20261225/outputs/verify_oddmstar.log
open_questions: "偶数因子を含む次元での M* 閉形式 (α = 0 因子・|α| = d の −1 因子・積 = N の除外 rep が絡む) は未着手。全奇での min 語の Aut 作用への接続 (K3235/K3288 の min-slice recovery が混合のみレジーム (D=C) でどう変わるか) は未着手。k=1 の閉形式 (min E_d = 2) は自明だが本項目の k>=2 に含まれない。"
date: 2026-12-25
session: 2026-12-25 2145z fastlane
---

# ODD-MSTAR: 全奇積符号の最小重量閉形式とギャップ判定（K3291）

K3290 が最小重量を有限算術最適化 M* = max{Πα_i < N} に帰着
させたのに続き、全奇次元では M* が**閉形式**で書け、min 語の
スライス/混合分類が**次元ギャップのみ**で決まることを示す。
K3288 open「(3,3,3)/(3,5,5) 型がスライス予測を下回る条件式」
の最終的な答えである。

## THM-ODD-MSTAR (全称証明)

**主張**: d_i 全奇・k ≥ 2 に対し
M* = N·max(F1, F2)、F1 = (D−4)/D、F2 = (C−2)(D−2)/(CD)。
D = max d_i・C = 2 番目に大きい d_i (重複込み・昇順ソートの
末尾 2 つ)。よって min(ΠE_{d_i}) = (N − M*)/2 は閉形式。

**証明**: A_i = {d_i, d_i−4, ..., 2−d_i}。非ゼロ語の条件は
Πα < N (K3290 THM-GENMIN)。Πα < N で正の積は:
(i) **負因子 0 個**: 各因子 α_i ≤ d_i・Π = N でない以上
少なくとも 1 因子が厳密に低下。因子 (d_i − 4t)/d_i は
1 − 4t/d_i ≤ 1 − 4/d_i (t ≥ 1) で、1−4/d は d の増加関数。
よって最大は「最大次元を 1 段だけ下げる」F1 = (D−4)/D。
(D = 3 のとき F1 < 0 でこの族は空だが、負の値は F2 未満
なので max(F1, F2) の値には影響しない。)
(ii) **負因子偶数個**: 負因子の |α_i|/d_i ≤ (d_i−2)/d_i
(最下段 |2−d_i| = d_i−2 が最大)・非負因子は ≤ 1。
(1−2/d) は d の増加関数なので、2 個の負因子の最大積は
「最大 2 次元を最下段に落とす」F2 = (C−2)(D−2)/(CD)。
4 個以上の負因子・「負 2 個 + 他因子の緩やかな低下」は
F2 に (1 未満の因子) を掛けるので厳密に F2 未満。∎

## COR-GAP (分類の一行判定)

F1 − F2 = (D−4)/D − (C−2)(D−2)/(CD) = **2(D−C−2)/(CD)**
(通分で機械検証・gapalg 105 ペア)。全奇次元の差は偶数なので:
- **D − C ≥ 4**: F1 > F2 → min 語はスライス型のみ
  (最大軸のダブル・タプル = m_D 個・m_D·C(D,2) 語)。
- **D − C = 2**: F1 = F2 → tie。スライス型 (m_D·C(D,2) 語)
  と混合型 (最大 2 次元を最下段に落とすタプル・
  m_D·m_C·C·D 語) が共存 → extra が現れる。
- **D − C = 0**: F2 > F1 → min 語は混合型のみ
  (最大次元から 2 つ選ぶ組 C(m_D,2)・各 D² 語)。

これが K3288 観察の完全な説明になる:
(3,3,3)/(3,5,5)/(3,3,3,3) 型 (混合がスライス予測を下回る)
= D=C ケース、(3,3,5)/(3,5,7)/(5,5,7) 型 (extra 30/35/70)
= D−C=2 tie ケース。センサス数値まで閉形式で出る
(obsreg2: 27/25/40/56/91/54 語を再導出)。

## 機械検証 (oddmstar-2145z-20261225)

verify_oddmstar.py (stdlib のみ・決定的) 4 チェック:
- cfopt: 316 全奇タプル (k=2..6・次元 3..25) で閉形式の
  M*/min・センサス・分類が K3290 の有限最適化と完全一致。
- gapalg: F1−F2 恒等式と符号分類 (105 (C,D) ペア)。
- enumspot: 12 案例 20,692,980 語の全語列挙 ((9,9,9) は
  2^24 = 16,777,216 語) で min・min 語数が閉形式と完全一致。
  新規大次元案例: (9,9,9) min 144・243 語 (混合のみ)・
  (5,9,9) min 80・81 語・(5,5,5,5) min 200・150 語・
  (3,7,9)/(5,7,9) tie 36+63 語・(3,3,11) slice-only 55 語。
- obsreg2: K3288/K3289 観察 6 案例 (27/25/40/56/91/54) を
  閉形式のみで再導出。
ALL PASS・決定性 (別 cwd 再実行・log byte-identical・
94.4s/103.8s)。

## エピステミックな位置づけ

- THM-ODD-MSTAR / COR-GAP は**全称証明** (因子の不等式
  議論)。検証器は独立検証 (最適化一致 316・列挙一致 2,069 万
  語・恒等式 105 ペアで反例 0)。
- 偶数因子込みの M* 閉形式 (α = 0・|α| = d の −1 因子・
  積 = N 除外 rep) は open として分離。
- 全奇 min 語の Aut 接続 (D=C レジームでの min-slice
  recovery の変更) は open として分離。
