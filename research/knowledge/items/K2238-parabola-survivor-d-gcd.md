---
id: K2238
title: "b1 budget-1 境界盤の g = gcd(2A,D) の完全決定（Theorem B+）: g = (4 if 4|k else 2)·(7 if k≡6 mod 7 else 1) ∈ {2,4,14,28}・k=4..299,999 の 224,997 盤で機械検証。Theorem D: g_not_div_N kill は k≡6 mod 7 の完全な類（n_b≡5 mod 7 ⟹ 7∤N）で、K2236 の (10⁸,10⁹] 掃引の g_not_div_N kill 96,974,329 と窓内類の個数が厳密一致。19 moment-survivor（k=115,965,452 含む）の D 構造統合表: 全 D 奇素因数が分裂素数・Theorem C 全 PASS・survivor の g ∈ {2,4}・7 は survivor の g/D に不出現"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-survivor-d-table-0600z-20261213/
topics: [geometry, maximal-safe, counting-bounds, number-theory, parabola]
aliases:
- complete determination of g = gcd(2A,D) on budget-1 boundary boards: 2-part by k mod 4, 7-part by k mod 7 (Theorem B+ sharpening K2233 Theorem B)
- g_not_div_N kill class is exactly k = 6 mod 7 (Theorem D): n_b(k) = 5 mod 7 there, so 7 never divides N; conversely 4 | N always
- K2236's published g_not_div_N count 96,974,329 equals #{k in [94906269,1e9]: k=6 mod 7, k not = 1 mod 4} exactly (machine count)
- consolidated D-structure table of all 19 moment-survivors: odd prime factors all split in Q(sqrt(-7)), Theorem C all PASS (first tabulation for k=115,965,452), survivors' g in {2,4} with no factor 7
relations:
- type: extends
  target: K2233
  note: "Theorem B（g の奇部分 ∈ {1,7}）を完全決定に精密化（Theorem B+）。2進部分は v₂(D)=1/≥2（k mod 4）と v₂(2A)=1/2（k mod 4）の min、7進部分は 7|A ⟺ 7|D ⟺ k≡6 mod 7。A mod 7 は k mod 7 上 (2,2,1,6,2,1,0)"
- type: related
  target: K2236
  note: "Theorem D は K2236 の (10⁸,10⁹] 掃引の kill 理由ヒストグラム（no_inrange_root 581,845,969 / g_not_div_N 96,974,329）の g_not_div_N 部分を合同類の純粋な数え上げとして完全説明（窓内 #{k≡6 mod 7, k≢1 mod 4} と厳密一致）"
- type: extends
  target: K2231
  note: "K2231 §1 の観察 g=2^a·7^b を完全決定まで閉じた。将来の b1 掃引は k≡6 mod 7 類（境界盤の 1/7 = 14.3%）をスキップ可能"
- type: related
  target: K2235
  note: "較正窓 [4,10⁷] の 18 生存盤の D 因数分解・(S,Q) 候補を出版ログから埋め込み第1原理で再検証（n_b・moment 合同式 D|N+2A·S²・パリティ Q≡S mod 2・出版因数分解と係数単位一致）"
artifacts:
- path: research/experiments/parabola-survivor-d-table-0600z-20261213/README.md
  role: proof
  note: "§1 19盤統合表・§2 Theorem B+（証明概略+機械検証）・§3 Theorem D（証明概略+K2236 統計との厳密一致+掃引高速化）・§4 エピステミクス・§5 再現"
- path: research/experiments/parabola-survivor-d-table-0600z-20261213/scripts/survivor_d_table.py
  role: verifier
  note: "独立検証器（出版キットコード不使用・survivor データは出版ログから埋め込み）。19盤表化 + Theorem B+/D の 224,997 盤検証 + 窓内類の数え上げ。Python 3 標準ライブラリのみ"
- path: research/experiments/parabola-survivor-d-table-0600z-20261213/output/run.log
  role: data
  note: "19盤の表（ThB/ThC/合同式/パリティ全 OK）+ 構造サマリ + Theorem B+/D 検証（不一致 0）+ 窓内数え上げ 96,974,329 一致（ALL_OK=True・wall 29.0s）"
- path: research/experiments/parabola-survivor-d-table-0600z-20261213/output/survivor_d_table_summary.json
  role: data
  note: "機械可読サマリ（19盤の行データ: D 因数分解・奇素因数の p mod 7 と (−7|p)・g 因数分解・Theorem C 明細）"
- path: research/experiments/parabola-survivor-d-table-0600z-20261213/MANIFEST-sha256
  role: data
  note: "キット全ファイルの SHA-256"
scope: "b1 budget-1 境界盤（k ≢ 1 mod 4・n_b(k)=(C(k,3)+k−2)/2）の g=gcd(2A,D) の完全決定と g_not_div_N kill の類決定、および既知 19 moment-survivor の D 構造の統合表化"
evidence: "Theorem B+: v₂(D)=1（k≡2,3 mod 4・k(k−5)=2·odd）・v₂(D)≥2（k≡0 mod 4）・v₂(2A)=1（k≡2,3 mod 4）・v₂(2A)=2（k≡0 mod 4・A≡2 mod 4）・奇部分∈{1,7}（K2233 ThB）・7|A ⟺ k≡6 mod 7（A mod 7 = (2,2,1,6,2,1,0)）・7|D ⟺ k≡6 mod 7（v₇(D)=1）を合わせると g = (4 if 4|k else 2)·(7 if k≡6 mod 7 else 1)。k=4..299,999（224,997 盤）で不一致 0。Theorem D: k≢6 mod 7 なら g∈{2,4} かつ v₂(N)=1+v₂(n(n+1))≥2 で常に g|N。k≡6 mod 7 なら C(k,3)≡6・k−2≡4 (mod 7) より n_b≡(6+4)·2⁻¹=12≡5 (mod 7)・n(n+1)(2n+1)≡5·6·11≡1 (mod 7) より 7∤N・g∈{14,28} より g∤N（無条件 kill）。k=4..299,999 で (N%g≠0) ⟺ (k≡6 mod 7) 不一致 0・n_b≡5 (mod 7) 不一致 0。窓 [94,906,269,10⁹] で #{k≡6 mod 7, k≢1 mod 4} = 96,974,329 = K2236 出版 g_not_div_N kill 数（厳密一致）。19盤表: D 因数分解が出版と係数単位一致（Pollard rho+試除の独立実装）・全奇素因数 p mod 7 ∈ {1,2,4} かつ (−7|p)=+1・Theorem B/C 全 PASS・moment 合同式 D|N+2A·S² を出版 (S,Q) 候補全てで再検証・パリティ Q≡S (mod 2)・survivor の g ∈ {2,4}（k≡0 mod 4 は 4・それ以外 2）で 7 は g にも D にも不出現（k≡6 mod 7 は全数 kill されるため生存盤に存在し得ない、の構造的裏付け）"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: proved
  classification: [counting-bounds, number-theory]
  coverage: "budget-1 境界盤の全範囲（k ≢ 1 mod 4）で g と g_not_div_N kill の類が完全決定。掃引の高速化: k≡6 mod 7 類（境界盤の 1/7）はスキップ可能。19 survivor の D 構造は表化完了"
  conditions: 標準の飽和・安全定義（K2200 と同一）・budget-1（外点数 = C(k,3)−1）・moment 拘束下の正確勘定（K2227 補題・K2226/K2231 系譜の合同式 2A·S² ≡ −N (mod D)）
  verification: [machine-check, symbolic-proof]
  certificate: Theorem B+/D の記号証明（mod 4/7 合同計算）+ 224,997 盤の機械検証（不一致 0）+ K2236 出版 kill 統計 96,974,329 との厳密一致（独立数え上げ）+ 19 survivor の D 因数分解・Theorem A/B/C・moment 合同式の全再検証
  independent_check: "survivor データ (k,n,S,Q) は出版ログ（cal.log・K2236/K2237）から埋め込み、定義（n_b・D・A・N）は K2233 の式から独立実装。D 因数分解は Pollard rho+試除の独立実装で出版因数分解（qr_theorem.log・K2235/0434z xcheck）と係数単位一致。窓内類の数え上げは純粋な整数数え上げで K2236 の統計と照合"
  note: "Theorem B+/D は記号証明で全称（有限検証は健全性確認）。生存盤は必要条件の通過のみで存在主張ではない（k=4 のみ実在・k=115,965,452 は q=3 で KILL 済み）。将来の b1 (10⁹,10¹⁰] 延伸掃引は k≡6 mod 7 スキップで約 14.3% 高速化可能。11×11 空盤は UNKNOWN のまま（放物線盤の計数下界のみに影響）。K番号は仮番号"
---

# K2238: 生存盤 D 構造の統合表と g = gcd(2A,D) の完全決定（Theorem B+/D）

## 1. 主結果

1. **Theorem B+（g の完全決定）**: すべての budget-1 境界盤
   （k ≢ 1 mod 4）で
   g = gcd(2A, D) = (4 if 4|k else 2) × (7 if k ≡ 6 mod 7 else 1)。
   g ∈ {2, 4, 14, 28} のみ。k=4..299,999（224,997 盤）で機械検証
   （不一致 0）。K2233 Theorem B（奇部分 ∈ {1,7}）の精密化。
2. **Theorem D（g_not_div_N kill の類決定）**:
   k ≡ 6 (mod 7) の境界盤はすべて無条件 kill（n_b ≡ 5 mod 7 ⟹
   7 ∤ N ⟹ g ∤ N）。k ≢ 6 mod 7 では v₂(N) ≥ 2 よりこの kill 理由は
   発動不能。**K2236 の g_not_div_N kill 96,974,329 は窓
   [94,906,269, 10⁹] 内の #{k≡6 mod 7, k≢1 mod 4} と厳密一致**
   （kill 理由ヒストグラムの完全説明）。
3. **19 moment-survivor の D 構造統合表**: 全 D 奇素因数が
   Q(√−7) の分裂素数（p mod 7 ∈ {1,2,4}・(−7|p)=+1）・
   Theorem B/C 全 PASS・moment 合同式を出版候補全てで再検証・
   survivor の g ∈ {2,4}（7 不出現）。
   k=115,965,452 の Theorem C PASS は本表が初出。
   実験 README §1 の表・summary.json 参照。

## 2. 証明の概略

- v₂(D): k≡2,3 mod 4 ⟹ k(k−5) = 2·odd ⟹ D = 2(odd+4) ⟹ v₂(D)=1。
  k≡0 mod 4 ⟹ v₂(k(k−5)) = v₂(k) ≥ 2 ⟹ v₂(D) ≥ 2。
- v₂(A): k≡3 mod 4 ⟹ A ≡ 3 mod 4。k≡2 mod 4 ⟹ A odd。
  k≡0 mod 4 ⟹ k(k−3)/2 = 2m(4m−3) even ⟹ A ≡ −(k−2) ≡ 2 mod 4。
  よって v₂(2A) = 1（k≡2,3）/ 2（k≡0）。
- A mod 7 = (2,2,1,6,2,1,0)（k mod 7 = 0..6）⟹ 7|A ⟺ k≡6 mod 7。
  7|D ⟺ k≡6 mod 7（K2233 ThA・v₇(D)=1）。
  奇素数 p|2A かつ p|D なら p|(4D−(2k−5)²) = 7（K2233 ThB）。
  ⟹ g = 2^{1+[4|k]}·7^{[k≡6 mod 7]}。
- k≡6 mod 7 で n_b(k) = (C(k,3)+k−2)/2 ≡ (6+4)/2 = 5 (mod 7)
  （C(k,3) ≡ k(k−1)(k−2)·6⁻¹ = 6·5·4·6 = 720 ≡ 6・2⁻¹ = 4）。
  n ≡ 5 ⟹ n(n+1)(2n+1) ≡ 5·6·11 ≡ 1 (mod 7) ⟹ 7 ∤ N。
  N = 2n(n+1)(2n+1)/3 で 3 は mod 7 可逆。
- k ≢ 6 mod 7 なら g ∈ {2,4}・v₂(N) = 1+v₂(n(n+1)) ≥ 2 ⟹ g|N。

## 3. 応用

- b1 掃引の高速化: k ≡ 6 mod 7 類（境界盤の 1/7 ≈ 14.3%）は
  計算不要で即 kill。b1 (10⁹,10¹⁰] 延伸時の実装に反映可能。
- kill 理由の解釈: g_not_div_N は散発的条件ではなく合同類。

## 4. エピステミクス

- Theorem B+/D は記号証明（全称）。機械検証は健全性確認。
- 生存盤は必要条件の通過のみで存在主張ではない（counting-feasible）。
  k=4 のみ実在・k=115,965,452 は q=3 で KILL 済み（K2236/K2237）。
- 11×11 空盤は UNKNOWN のまま（放物線盤の計数下界のみに影響）。
  K番号は仮番号。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 5. 再現

```
python3 scripts/survivor_d_table.py   # ALL_OK・wall 約29s
```

依存: Python 3 標準ライブラリのみ。
