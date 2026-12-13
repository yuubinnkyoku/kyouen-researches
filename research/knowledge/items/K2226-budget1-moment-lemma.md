---
id: K2226
title: "放物線零和盤のbudget-1モーメント補題（紙証明）: 予算1の盤（外点数=C(k,3)−1・k≢1 mod 4 の n_max）では未使用3点組uがちょうど1個残り、全割付け選択で sum(u)=S·k(k−3)/2（S=sum(T)）と sum(t²)=2n(n+1)(2n+1)/(3D)+2S²[k²(k−3)²/4−(k−2)]/D（D=k²−5k+8）が強制される。|S|≤6n/(k(k−3)) 内に整数Sがなければ盤はkill。この方法で (6,12)・(7,20)（完全列挙で確認）・(22,780)（residueでは死なない盤）・k=31..40 の8盤など計22盤をkill（k=4..10⁴ の走査で7486盤kill・生存は12盤のみ: k=4,8,11,12,16,19,28,56,143,1362,2679,7887）。slack盤 n=12,20 の探索なし証明 s(12)≥7・s(20)≥8。先験的下界 n≥780 で s≥23・n≥2262 で s≥32 から n≥4959 で s≥41 まで連鎖。moment と residue は独立な手法で (22,780) はmomentのみ・(28,1651) はresidueのみがkill（非可換）。二重頑健盤は (16,287)・(19,493) のみ"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-budget0-moment-0200z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- budget-1 moment lemma (paper proof: forced unused-triple sum and sum of squares)
- moment kills on budget-1 boundary boards including (22,780) and k=31..40
- search-free proofs of slack boards s(12)>=7, s(20)>=8
- a priori s(n) >= 23 for n >= 780 up to s(n) >= 41 for n >= 4959
relations:
- type: extends
  target: K2223
  note: "K2223（budget-0 モーメント補題）の予算1版。budget-0 では全単射が外点↔3点組を強制したのに対し、budget-1 では単射がちょうど1個の未使用3点組を残し、その和と2乗和が全割付け選択で同一の値に固定される"
- type: related
  target: K2224
  note: "k=10,14,15,18,20 の境界盤は residue pigeonhole（K2224）と本補題の両方でkill（手法間交差確認）。(12,115) は residue q=14 でkill済みだが本補題では生存（S=0・Σt²=22,330）"
- type: related
  target: K2225
  note: "k=23,24,26,27,30 の境界盤は residue pigeonhole（K2225）と本補題の両方でkill。(22,780) は residue では q≤8 で死なず本補題でのみkill・(28,1651) は residue q=3 でkillされるが本補題では生存（S=±1）→ 手法は非可換"
- type: refines
  target: K2200
  note: "slack 盤 n=12・n=20（K2200 §2 の slack リスト）の k=6・k=7 不可能性の探索なし証明。s(12)≥7・s(20)≥8 は K2189/K2191 の完全探索で既知だが本項は紙証明を与える"
artifacts:
- path: research/experiments/parabola-budget0-moment-0200z-20261213/README.md
  role: proof
  note: "§7（budget-1 拡張）: 補題の証明・kill表・生存表・非可換性・先験的下界・エピステミクス"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/b1moment.mjs
  role: verifier
  note: "主スキャナ（BigInt完全・整数性+正確なBigIntパリティ+範囲注記）。v1のNumber変換パリティバグ（k=7887で偽kill）は修正済み・開示済み"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/verify_b1moment.py
  role: verifier
  note: "独立Python検証（構造的に異なるコード）: kill 21盤+parity kill 1盤+生存6盤の全件一致・実在飽和4点集合3件での補題不変量検証（全割付け列挙で unused-sum が S·k(k−3)/2 に一致）・(6,12) 完全列挙177,100件で不在確認・失敗 0"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/sanity_b1.mjs
  role: verifier
  note: "完全列挙による健全性検査: (4,3) 正の対照（飽和4点集合3件発見・すべて補題の予測 (S,Σt²) と一致）・(5,7) K2223整合・(6,12) 177,100件不在・(7,20) 22,481,940件不在"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/b1moment_k4_10000.log
  role: data
  note: "k=4..10⁴（k≢1 mod 4・7498盤）の走査ログ: 7486 kill（7485整数性+1パリティ k=232）・生存12盤"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/verify_b1moment.log
  role: data
  note: "Python独立検証の実行ログ（total failures: 0）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/sanity_b1_bruteforce.log
  role: data
  note: "完全列挙sanityのログ（(4,3) 3件発見・(5,7)/(6,12)/(7,20) 不在）"
scope: "放物線零和盤 board(n)=[−n,n] 上の budget-1 盤（k≢1 mod 4 の n_max(k)=(C(k,3)+k−2)/2）における飽和集合の必要条件。補題は紙証明・kill判定は整数算術（機械・BigInt完全・2実装交叉）。生存は必要条件の通過で存在主張ではない"
evidence: "補題（紙証明）: 飽和性は外点→3点組の単射を強制し、予算1では未使用3点組uがちょうど1個。Σ_used=S（全単射の多重集合等式）と Σ_all=C(k−1,2)S より sum(u)=S·k(k−3)/2 が全割付けで固定。第2モーメント比較から Σt²=2n(n+1)(2n+1)/(3D)+2S²[k²(k−3)²/4−(k−2)]/D。|sum(u)|≤3n より |S|≤6n/(k(k−3))。整数Sが存在しなければkill。kill 22盤: (6,12)(7,20)(10,64)(14,188)(15,234)(18,416)(20,579)(22,780)(23,896)(24,1023)(26,1312)(27,1475)(30,2044)(31,2262)(32,2495)(34,3008)(35,3289)(36,3587)(38,4236)(39,4588)(40,4959)（整数性）+(232,1027295)（パリティ）。(6,12)(7,20) は完全列挙でも不在確認。実在対照: board(3) の飽和4点集合3件はすべて補題予測と一致（S=−3,−2,−1・Σt²=23,18,15・unused-sum=−6,−4,−2=S·2）"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: proved
  classification: [counting-bounds, maximal-safe]
  coverage: "k=4..10⁴ の budget-1 境界盤（7498盤）を走査・k≤40 は全盤個別検証（2実装交叉）・(6,12)(7,20) は完全列挙で直接確認"
  conditions: 標準の飽和・安全定義（K2200 と同一）・k ≥ 4（k=3 は自明・k(k−3)=0）
  verification: [paper-proof, machine-check, independent-implementation, complete-enumeration]
  certificate: 補題の紙証明 + BigInt算術の2実装交叉 + 小盤の完全列挙による健全性確認
  independent_check: "verify_b1moment.py（Python・全kill/生存主張一致・実在飽和集合での不変量検証・(6,12)完全列挙）+ sanity_b1.mjs（(4,3)(5,7)(6,12)(7,20)完全列挙）"
  note: "生存12盤（k=4,8,11,12,16,19,28,56,143,1362,2679,7887）は必要条件の通過のみで存在主張ではない。(16,287)(19,493) は residue（K2224/K2225）でも生存する二重頑健盤。v1スキャナのNumber変換パリティバグ（k=7887偽kill）は発見・修正・開示済み（教訓: Σt²>2⁵³ で Number 変換は不可）"
---

# K2226: budget-1 モーメント補題

## 1. 補題（紙証明）

T ⊆ board(n)、|T| = k を飽和集合とし、盤が budget-1
（#外点 = 2n+1−k = C(k,3)−1。k ≢ 1 (mod 4) のとき n_max(k) = (C(k,3)+k−2)/2
でちょうど実現）とする。各外点 p は sum(τ) = −p なる3点組 τ でブロックされ、
相異なる外点は相異なる3点組を必要とする（3点組の和は1値）ため、割付けは
単射になり、**ちょうど1個の未使用3点組 u** が残る。

**第1モーメント**: 使用3点組の和の多重集合は {−p : p 外点} に一致するので
Σ_used = S（S := Σ_{t∈T} t・盤の総和は0）。一方 Σ_all = C(k−1,2)·S。
したがって **sum(u) = S·(C(k−1,2)−1) = S·k(k−3)/2**。この値は
割付けの選択に依らない（どの選択でも Σ_used = S のため）。

**第2モーメント**: Σ_all sum(τ)² = (k−2)(k−3)/2·Σt² + (k−2)S²、
Σ_used sum(τ)² = n(n+1)(2n+1)/3 − Σt²。差し引きて（D := k²−5k+8）:

  **Σt² = 2n(n+1)(2n+1)/(3D) + 2S²·[k²(k−3)²/4 − (k−2)]/D**

**大きさの制約**: u は T の3点組なので |sum(u)| ≤ 3n、すなわち
**|S| ≤ 6n/(k(k−3))**（k ≥ 4）。

**kill規則**: |S| の範囲内に整数 S で Σt² が整数になるものがなければ、
その盤に飽和集合は存在しない。追加の必要条件: Σt² ≡ S (mod 2)
（t² ≡ t mod 2）・k 点の相異なる整数で和 S・Σt² が実現可能な範囲。∎

## 2. kill（機械算術・2実装交叉・(6,12)(7,20)は完全列挙でも確認）

| k | n | 証人 | 備考 |
|---|---|---|---|
| 6 | 12 | 整数性 | 完全列挙177,100件で不在確認・slack盤 n=12 の探索なし証明 s(12)≥7 |
| 7 | 20 | 整数性 | 完全列挙22,481,940件で不在確認・slack盤 n=20 の探索なし証明 s(20)≥8 |
| 10 | 64 | 整数性 | 0100z residue q=9 と独立一致 |
| 14,15,18,20 | 188,234,416,579 | 整数性 | K2224 residue kill と独立一致 |
| **22** | **780** | **整数性** | **residue では q≤8 で死ななかった盤（新規・k=22 計数可能域 n≤779）** |
| 23,24,26,27,30 | 896,1023,1312,1475,2044 | 整数性 | K2225 residue kill と独立一致 |
| 31,32,34,35,36 | 2262,2495,3008,3289,3587 | 整数性 | 新規（k>30 の初のkill・residue掃引不要） |
| 38,39,40 | 4236,4588,4959 | 整数性 | 新規 |
| 232 | 1,027,295 | パリティ | 整数性は通るが Σt² と S の偶奇が不一致（S=±40・Σt² 奇） |

k=4..10⁴ の走査（7498盤）: **7486 kill・生存 12盤のみ**。

## 3. 生存盤（必要条件の通過・存在主張ではない）

| k | n | S候補 | Σt² |
|---|---|---|---|
| 4 | 3 | 0, ±1, ±2, ±3 | 14, 15, 18, 23（実在3件は S=−3,−2,−1） |
| 8 | 31 | 0, ±4 | 1,302, 1,696（0100z residue q=14+ でkill[未出版]） |
| 11 | 87 | ±3 | 12,539（0100z residue q=4 でkill[未出版]） |
| 12 | 115 | 0 | 22,330（K2224 residue q=14 でkill） |
| 16 | 287 | 0 | 172,200（二重頑健） |
| 19 | 493 | ±3 | 586,373（二重頑健） |
| 28 | 1651 | ±1 | 9,211,801（K2225 residue q=3 でkill） |
| 56 | 13,887 | ±16 | 1,247,311,816 |
| 143 | 238,666 | ±20 | 918,171,699,502 |
| 1362 | 210,084,640 | ±174 | 6,689,024,843,415,486,916 |
| 2679 | 1,600,481,928 | ±558 | 763,056,085,030,948,881,628 |
| 7887 | 40,868,538,490 | ±631 | 1,464,056,141,079,105,932,925,751 |

**非可換性**: (22,780) は moment のみがkill・(28,1651) は residue のみがkill。
**二重頑健盤**: (16,287) と (19,493) のみ（residue q≤12/11・moment とも通過）。
次の一手はこの2盤（第3モーメント Σt³·[(k−2)(k−7)−2] = −12e₃（S=0時・
数値検証済み）や高q residue・枝刈り付き直接探索）。

## 4. 先験的下界の前進

- **n ≥ 780 で s(n) ≥ 23**（k=22 を n=780 でkill・k≤21 は n≥673 で既に不可能）。
- n ≥ 2262 で s ≥ 32・2495 で 33・**2744 で 34**（k=33 は K2223 budget-0 kill）・
  3008 で 35・3289 で 36・3587 で 37・**3903 で 38**（k=37 は K2223）・
  4236 で 39・4588 で 40・**4959 で 41**。
- 各連鎖で kill n は前段の閾値以上（780 ≥ 673・2262 ≥ 2043・…・4959 ≥ 4588）。

## 5. 健全性の検証構成

- **実在対照**: board(3) の飽和4点集合は完全列挙で3件（{−3,−2,−1,3}・
  {−3,−2,1,2}・{−3,−1,1,2}）。全割付け列挙で unused-sum が S·k(k−3)/2
  と一致（−6, −4, −2）・Σt² が公式と一致（23, 18, 15）。補題は実在例で
  完全に再現される。
- **完全列挙**: (6,12) 177,100件・(7,20) 22,481,940件・いずれも飽和集合0件
  （killと一致）。(5,7) 3003件0件は K2223 と一致。
- **2実装交叉**: kill 22盤・生存6盤（k≤40 + 232 + 7887）で JS と Python
  （構造的に独立）が完全一致（失敗 0）。
- **開示**: v1 スキャナは Σt² を Number 変換しており k=7887（Σt² ≈ 1.5·10²⁴
  > 2⁵³）で偽のパリティkillを出した。BigInt完全化で修正し、k=7887 は生存と
  確定した（教訓: 巨大整数の偶奇判定に Number 変換を使わない）。

## 6. 今後

- 生存12盤の数論的特徴づけ（いつ二次合同式 2A·S² ≡ −N (mod D) が小さい解を
  持つか）→ paper rule 化で k>10⁴ の全称化。
- (16,287)・(19,493) の第3モーメント・高q residue・直接探索。
- budget-b の一般化（b 個の未使用3点組の和と2乗和が固定される）。
