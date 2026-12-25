# claim 2026-12-25 2235z: k3-closedform

- **status: CLOSED**
- session: 2026-12-25 2235z fastlane（result 2）
- lane: 円整数論（K2569 残枝 Lemma CD・K3317 の次課題「k=3 類の完全解析」）

## claim

k=3（6 点・ちょうど 3 鏡映ペア・不動点なし）c/d 類の完全解析:

1. **K3-EXH**: 全 5 点部分集合が「2 フルペア+1 単点」型であること
   （組合せ論的必然）の定式化と証明。
2. **K3-ND**: LEM-3PAIR（K3317）と K3-EXH により ndiagMin が
   u 端点のみの 1 次元最小化 min_m max(range(A_m∪{a_m}),
   range(A_m∪{b_m})) と厳密一致することの証明と全類機械確認。
3. **K3-NCUT**: ncut5 の閉形式（type d: n = 1 + max(X, Y+y_(2))・
   type c: n = 1 + max(X_+ + x_(2), Yr)）の全称証明と全類機械確認。
4. **K3-RED**: Lemma CD の k=3 制限が 3 区間端点の有限次元不等式に
   同値還元されることの証明。k=3 では minTriple = U_full なので
   3 ペア経路 = H2 と一致し、H2 の c/d 側違反はすべて k ≥ 4 である
   ことの確認。

並走注意: 反映前に最新 main を取り直す。K 番号は K3318 を使用
（K3317 まで使用済み・repo 内 search_commits で K3318 の空きを確認済み）。
kit は既存 cd-structural-2235z-20261225 に addendum として追記
（README・MANIFEST 更新・analyze_k3.js・k3-summary-{odd,even}.json）。

## 結果（CLOSE 時点）

- K3-EXH・K3-ND・K3-NCUT・K3-RED はすべて全称・初等証明で確立
  （K3318 に証明本文）。
- 機械確認（analyze_k3.js・census 逐語移植・決定的・奇数 49 秒・
  偶数 35 秒）: 全 k=3 c/d 類（奇数 55,676・偶数 56,500）で
  E1（ndiagMin == 1 次元最小化）・E2（閉形式 == ncut5）とも
  **0 失敗**・Lemma CD 違反 0・6 点 c/d 類はすべて 3 ペア構造（例外 0）。
- 3 ペア経路違反類（1,984/1,236）・ハード類（1,796/1,124）に
  k=3 は一件もなく、k=3 では U_full = minTriple ≤ 2n−8 が両帯で成立
  （H2 の c/d 側違反はすべて k ≥ 4）。
- K3-RED の右辺の不等式（= Lemma CD の k=3 制限）は全称未証明の
  まま（両帯 112,176 類で違反 0・次課題）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。