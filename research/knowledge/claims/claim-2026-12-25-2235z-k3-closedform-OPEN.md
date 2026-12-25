# claim 2026-12-25 2235z: k3-closedform

- **status: OPEN**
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

## 結果（CLOSE 時に追記）