---
id: K2648
title: "系 CC3（k=3 一致点の完全決定）: 有効直線上で W(t) = 2|H_i(t)| となる点は t = 2+√3（ρ₁₂・i=2）のちょうど 1 点。(★)₃ は鋭敏（無理点では一致が起きる）。+ pos 高さ集合の 14 区分地図 + K2647 (★)(P3) k=3 の第三独立検証"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- COROLLARY CC3 (coincidence census, 0110z, machine proof on the certified C3 map): the set of points of the valid line where W(t) = 2*|H_i(t)| for some i is exactly {2+sqrt(3)} with i = 2 (2+sqrt(3) = rho_12, the piece-11/12 boundary); certified by exhaustive same-root overlap audit over all pieces: for each piece k the 10 breakpoint atoms (8 comparison polys w_k - 2*H_i, w_k + 2*H_i + the 2 bordering boundary polys) are Sturm-isolated into zones refined to width < 1e-6, and every zone overlap is classified by the rigorous same-root test (g = gcd(P1,P2) nonconstant AND g has a root in the zone intersection, exact Sturm count); 8 overlaps found, all same-root, and the only one inside a valid region is the shared root of w_11 - 2*H_2 and bp_12 at 2+sqrt(3); this sharpens (star)3 of K2647: the rational exclusion W != 2*|H_i| is tight — the coincidence does occur at the irrational point 2+sqrt(3)
- POS HEIGHT MAP (14-piece coordinates, complements the R-coordinate count map of K2647): at piece mid-samples pos = {1,3} on piece 0, {1} on 1-4, {2} on 5, {1,2} on 6, {2} on 7-8, {2,3} on 9-11, {3} on 12, and {} on the tail piece 13 (t >= rho_13 = 4.827..., no rung height below W/2); maxpos = 2 attained on pieces 0, 6, 9, 10, 11 ((P3)3 tight, agreeing with K2647)
- THIRD INDEPENDENT VERIFICATION of K2647's (star)3 and (P3)3 (0110z): a cell sweep with a different atom set and decomposition than both published proofs (0110z C3 463-atom cells / 0040z 62-cell clique decomposition): per piece, 10 atoms = 8 comparison polys + 2 bordering boundary polys (so no root-free cell crosses a piece boundary); zero rational roots among all comparison polys of all pieces; 64 representatives inside valid regions checked (maxpos = 2, 0 violations); plus indep3.py: 378 points (300 random irreducible fractions, denominators <= 1e6, seed 20261219, range (1,30), plus 78 targeted at distances 1e-6/1e-7/1e-8 from all 13 piece boundaries) with ground-truth W by brute_WD (2002-subset exact enumeration, no claim map): 0 violations of both propositions, maxpos = 2
relations:
- type: verifies
  target: K2647
  note: (★)₃・(P3)₃ を第三の独立手法（比較多項式 + 境界多項式のセル掃引・彼らの 62 セル分解や 0110z C3 の 463 原子セルと異なる原子集合）で再証明し、378 点の brute 直接検証も一致。正本は K2647 のまま
- type: depends_on
  target: K2646
  note: 定理 C3 の認証済み W 地図（14 区分主張・13 境界 zone）の再導出の上で比較多項式の符号と共有根を検査
- type: related
  target: K2643
  note: (★)・(P3) の定義と k ≤ 2 全称証明（S10f/S10g）。CC3 は (★) の鋭敏性を示す
- type: related
  target: K2654
  note: k=4/k=5 への拡張（CC4 = 10 点すべて内部・CC5 = 19 点 = 内部 18 + 境界 σ₁）。「一致点は区分境界か」の種予想への回答を含む
artifacts:
- path: research/experiments/star3-proof-0110z-20261219/proof.md
  role: proof
  note: 系 CC3 の主張・pos 高さ集合表・第三独立検証の設計 Step 1–6・被覆論証・開示
- path: research/experiments/star3-proof-0110z-20261219/scripts/star3.py
  role: proof
  note: 本体（セル掃引・同一根認証つき重複監査・piece_of 厳密片側判定・決定的・PROOF COMPLETE）
- path: research/experiments/star3-proof-0110z-20261219/scripts/c3core.py
  role: proof
  note: C3 証明エンジン（被覆監査付き版・c3 kit と同一）。モデル・claim 発見・zone_dyadics を再利用
- path: research/experiments/star3-proof-0110z-20261219/scripts/poly.py
  role: proof
  note: 分数係数多項式機械（Sturm 根分離・C3 kit と同一・無変更）
- path: research/experiments/star3-proof-0110z-20261219/scripts/indep3.py
  role: verification
  note: 独立検証（claim map 不使用・brute W で 378 点直接チェック・seed 20261219）
- path: research/experiments/star3-proof-0110z-20261219/outputs/star3_report.json
  role: evidence
  note: checks=64・maxpos=2・違反 0・致命的重複 0・coincidences 8（同一根認証済み・有効領域内は 2+√3 のみ）・pos_sets
- path: research/experiments/star3-proof-0110z-20261219/outputs/indep3_report.json
  role: evidence
  note: 378 点独立検証・違反 0
- path: research/experiments/star3-proof-0110z-20261219/outputs/run-log.txt
  role: evidence
  note: 実行ログ（区分別 rats/zones/cells/checks・PROOF COMPLETE）
- path: research/experiments/star3-proof-0110z-20261219/README.md
  role: doc
  note: キット概要・K2647 との関係・再現手順・エピステミックな位置づけ
---

## 系 CC3（一致点の完全決定）+ K2647 の第三独立検証

### 背景

並走 0040z セッションが (★)・(P3) の k=3 全称化を K2647 として出版済み
（定理 C3 の 62 セル分解の系・クリーク原子 2H_i − T の符号一定性・
有理ブレークポイント 0・pos ≤ 2 は 62 セル直接計算）。本項目は
同じ命題群を異なる原子集合・異なるセル分解で独立に再証明した上で、
彼らの証明が含まない次の新情報を加える。

### 系 CC3（新規・機械抽出）

有効直線上で W(t) = 2|H_i(t)| となる点は t = 2+√3（区分 11/12 の境界
ρ₁₂ = 3.732050807…）のちょうど 1 点で、そのとき i = 2。

証明の仕組み: 各区分 k の 10 ブレークポイント原子（8 比較多項式
w_k ± 2H_i + 隣接境界多項式 bp_k, bp_{k+1}）を Sturm 隔離し
（zone 幅 < 10⁻⁶・内部有理根で分割）、zone 重複を対毎に厳密分類する。
重複が「同一根」であることの判定は g = gcd(P₁, P₂) が非定数かつ
g が zone 共通部分に根を持つ（Sturm 計数 ≥ 1）こと。全 14 区分で
重複 8 件・すべて同一根と認証・致命的（別根）重複 0。有効領域内
（zone の両側 dyadic の piece_of が区分 k に一致）の一致は
w₁₁ − 2H₂ と bp₁₂ の共有根 2+√3 のみ。2+√3 は無理数なので
K2647 の (★)₃（有理 t で非一致）と矛盾せず、むしろ其の鋭敏性を示す:
(★)₃ の除外は「有理性」による本質的なもので、無理点では一致が
実際に起きる。

### pos 高さ集合の 14 区分地図（K2647 のカウント地図を補完)

区分中央サンプルで pos = #{i : 2|H_i| < W} は:
区分 0 = {1,3}, 1–4 = {1}, 5 = {2}, 6 = {1,2}, 7–8 = {2},
9–11 = {2,3}, 12 = {3}, 13 = ∅（t ≥ 4.827… ではどの rung 高さも
W/2 を超える）。maxpos = 2 は区分 0, 6, 9, 10, 11 で達成。
（区分内で pos は変動しうる; 完全な符号地図は kit の
star3_report.json の pos_sets と各原子の根。）

### K2647 の第三独立検証

- 本体: 上記 10 原子セル掃引で 64 代表点を検査し (★)₃・(P3)₃ を
  再証明（0110z C3 の 463 原子セル・0040z の 62 セルクリーク分解と
  異なる第三の分解）。有理根 0 件を機械確認。
- indep3.py: claim map を使わず brute_WD（2002 部分集合総当たり・
  厳密分数）で W を直接計算し、300 ランダム既約分数
  （分母 ≤ 10⁶・seed 20261219）+ 13 境界の ±10⁻⁶/10⁻⁷/10⁻⁸ の
  78 的定点の計 378 点で両命題を直接検査。違反 0・maxpos 2。
- 決定的: 再実行でレポートはバイト同一。

## 開示

- 定理 C3（K2646）の W 地図に依存。C3 が崩れた場合は本項目も要やり直し。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
  verdicts 不消費。11×11 空盤 UNKNOWN 不変。Lean 形式化未実施。

## 次の課題

- k=4（m = p⁴u）のパラメータ化 → C4 予想のセル完全列挙。
- PQ 族（m = pq）の 2 変数パラメータ化。
- (★)(P3) の k ≥ 4・PQ 族への拡張（rung 高さ辞書の導出から）。
  k=3 の一致点が 2+√3（= 1+√3+1, ρ₁₂）である事実は、
  「一致点は区分境界か」などの一般予想の種になる。
  → K2654 が k=4/k=5 で決定: k=4 は 10 点すべて内部（境界予想は反例）・
  k=5 は内部 18 + 境界 σ₁（failure 区間内勝者交代点）の両型共存。
