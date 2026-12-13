---
id: K2234
title: "一般 budget-b モーメント補題（紙証明）: 飽和 k 点集合が予算 b=C(k,3)−(2n+1−k) の盤に存在するなら、b 個の過剰3点組の和 u₁..u_b が存在し Σuᵢ=k(k−3)/2·S（全割付けで固定）・|uᵢ|≤3n−3・Q·D=2W₃−2(k−2)S²+2Σuᵢ²（Q=Σt²∈[Qmin,Qmax]・Q≡S mod 2）を満たす。b=0/1/2 が K2223/K2226/b2 代数を統一。b2 掃引（k≡1 mod 4・n=n₀(k)−1）k=5..1000 の249盤で60 kill（うち (9,45)(13,148)(29,1840) は residue 系統の既知killの独立確認・残り57盤が新規 sub-boundary kill・独立 brute と25盤完全一致）。第3・第4モーメントの mod-6 条件は新規 kill なし（階層は第2次で飽和・否定的知見）。b3 掃引 k=6..40 の27盤はすべて SURVIVE（kill 0・b3 盤は open）"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-budget2-moment-0410z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- general budget-b moment lemma (unifies K2223 budget-0 / K2226 budget-1 / budget-2 algebra)
- b2 sweep k=5..1000: 60 kills, 57 NEW sub-boundary kills, 3 independent confirmations of residue kills
- third-moment mod-6 condition (c1*S + sum u_i^3 - 3(k-2)SQ = 0 mod 6), no new kills
- fourth-moment mod-6 condition, no new kills; moment hierarchy saturates at second order
- b3 sweep k=6..40 (27 boards): all SURVIVE, no kills; b3 boards remain open
- b2 sweep extended to (1000,2000] (0350z, published-pin re-run): 62 NEW kills, tau(k)=n0(k)-[b2killed] strictly monotone for k=5..2000, sub-boundary anchor rows 60 -> 122
- third-party verification of mom3/mom4 (249 b2 boards invariant), b1 mom3 (17/17 incl. k=4616155 via QR), b3 sweep (27 witnesses + independent fold, all SURVIVE) (0550z)
relations:
- type: extends
  target: K2226
  note: "K2226 §6 の次回課題「budget-b の一般化（b 個の未使用3点組の和と2乗和が固定される）」を実行し、b=0/1/2 を単一補題で統一。K2226 の budget-1 補題は b=1 の特別場合として回収"
- type: extends
  target: K2223
  note: "budget-0 モーメント補題（全単射強制）は b=0 の特別場合（u_i が存在しないので Q·D=2W₃−2(k−2)S² のみ）として回収"
- type: related
  target: K2224
  note: "(13,148) は K2224 residue kill の本補題系統による独立確認（2系統）"
- type: related
  target: K2225
  note: "(29,1840) は K2225 residue kill の本補題系統による独立確認（2系統）"
- type: related
  target: K2231
  note: "0100z キットの (9,45) kill を本系統で再確認。b1 17生存盤への mom3 適用も追加killなし。60 kill の sub-boundary アンカーは K2235 の連鎖 10⁸ に統合"
- type: related
  target: K2233
  note: "b2 代数の基盤恒等式（I6）は K2233 キットの verify_identities.py でも交叉検証済み"
artifacts:
- path: research/experiments/parabola-budget2-moment-0410z-20261213/README.md
  role: proof
  note: "§1 一般補題の陈述と証明の骨子・§2 b2 掃引結果（60 kill・57 NEW+3 CONFIRM）・§3 mom3/mom4・§4 b3 否定的結果・§5 エピステミクス"
- path: research/experiments/parabola-budget2-moment-0410z-20261213/scripts/b2_core.py
  role: verifier
  note: "Qmin/Qmax の厳密算法（和 S・k 個の相異なる整数の2乗和の最小・最大・brute 検証済み）"
- path: research/experiments/parabola-budget2-moment-0410z-20261213/scripts/b2scan.py
  role: verifier
  note: "b2 主スキャナ: (S,w) の折り畳み合同式 w²=Ξ(S)+jD (mod 2D) を cong_solver で求解"
- path: research/experiments/parabola-budget2-moment-0410z-20261213/scripts/b2brute.py
  role: verifier
  note: "独立 b2 チェッカ（合同式ソルバ不使用・(S,w) 直接列挙の別コードパス）・k=5..101 の25盤で b2scan と完全一致"
- path: research/experiments/parabola-budget2-moment-0410z-20261213/scripts/mom3.py
  role: verifier
  note: "第3モーメント mod-6 条件（c₁=1−(k−2)(k−7)/2・実在例 {−3,−1,1,2}@board(3) と {−6,−2,2,3,4}@board(6) で検証）"
- path: research/experiments/parabola-budget2-moment-0410z-20261213/scripts/mom4.py
  role: verifier
  note: "第4モーメント mod-6 条件（DD4=(k²−17k+56)/2・W₄=n(n+1)(2n+1)(3n²+3n−1)/15・実例検証済み）"
- path: research/experiments/parabola-budget2-moment-0410z-20261213/scripts/b3scan.py
  role: verifier
  note: "b3 スキャナ（u₁ 走査 + u₂ への平方類写像 mod 2M・b3brute.py と交叉）"
- path: research/experiments/parabola-budget2-moment-0410z-20261213/output/
  role: data
  note: "b2run_k5_1000.log（60 kill・189 survive・FINAL行）・b2brute_k5_101.out（25盤一致）・b2mom3_k5_1000.log（NEWKILLS=[]）・mom3_b1survivors.log・mom4.log・b3scan_k6_16.log・b3run_k17_40.log・MANIFEST-sha256"
- path: research/experiments/parabola-budget2-xcheck-0434z-20261213/README.md
  role: verifier
  note: "第三者検証キット（0434z・別セッション）: 第3系統2実装による249盤再現・189 witness 全数検証・正の対照の独立全世界列挙"
- path: research/experiments/parabola-budget2-xcheck-0434z-20261213/output/
  role: data
  note: "Phase1（mod 2D 全根走査）・Phase2（独立ソルバ）出力・kill/survive 集合比較（EQUAL: True）・b2run_k5_1000.ref.log（出版ログの verbatim・17,383 bytes・blob sha1 05a98fc8…）"
- path: research/experiments/parabola-b2ext-1000-2000-0350z-20261213/README.md
  role: verifier
  note: "b2 (1000,2000] 延伸キット（0350z・別セッション）: 出版ピン再実行 62 NEW kill・τ 単調性 k=5..2000・アンカー行122行の機械検証（§7）"
- path: research/experiments/parabola-b2ext-1000-2000-0350z-20261213/output/
  role: data
  note: "b2_1001_2000.log（62 kill・188 survive・FINAL行）・b2_1001_1100.log（較正窓25盤）・b2ext_verify.log（fails=0）・MANIFEST-sha256"
- path: research/experiments/parabola-momb1b3-xcheck-0550z-20261213/README.md
  role: verifier
  note: "mom3/mom4・b1・b3 第三者検証キット（0550z・別セッション）: mom3/mom4 追加フィルタで249盤 verdict 不変・b1 17生存盤 mom3 通過（QR 法交叉・k=4616155 は mom3-first+閉形式 Qmax）・b3 27 witness 全数検証+独立 fold 全走査 27 SURVIVE（§8）"
- path: research/experiments/parabola-momb1b3-xcheck-0550z-20261213/output/
  role: data
  note: "b2xmom_mom3/mom4/all.log（kill=60/survive=189 不変）・b1mom_xcheck.out（16盤 ALL OK）・b1mom_qr_xcheck.out（QR vs 列挙16盤完全一致）・b1mom_qr_k4616155.out（S=±772406・出版例一致）・b3xcheck.out（27 witness PASS・独立走査 27 SURVIVE・own witness 27 PASS）・MANIFEST-sha256"
scope: "放物線零和盤 board(n)=[−n,n] 上の任意の予算 b≥0 の盤における飽和 k 点集合の必要条件（紙証明補題）。b2 盤（k≡1 mod 4・n=n₀(k)−1）k=5..1000 の掃引と b3 盤（k≢1 mod 4・n=n_b(k)−1）k=6..40 の掃引への適用"
evidence: "補題（紙証明）: 外点→3点組の単射がちょうど b 個の未使用3点組 u₁..u_b を残す。Σ_used=S（外点和の多重集合={−p}・盤総和0）・Σ_all=C(k−1,2)S より (i) Σuᵢ=k(k−3)/2·S は割付け選択に依らず固定。(ii) uᵢ は相異なる3点の和で |uᵢ|≤3n−3（安全性から3点組和=−t (t∈T) は t∈τ の場合のみで会計健全）。第2モーメント比較 Σ_all sum(τ)²=(k−2)(k−3)/2·Q+(k−2)S²・Σ_used sum(τ)²=W₃−Q より (iii) Q·D=2W₃−2(k−2)S²+2Σuᵢ²。b2 掃引: k=5..1000・k≡1 mod 4 の249盤（b2 盤は k>30 で処女地・repo検索済み）で60 kill: k=9,13,29,45,53,77,97,109,141,157,173,185,205,229,237,269,273,285,301,317,333,361,365,397,405,413,429,449,461,477,493,525,537,541,557,581,589,621,625,653,669,685,713,717,749,757,781,797,801,813,845,877,889,909,925,933,941,973,977,989。うち3盤 (9,45)(13,148)(29,1840) は residue-pigeonhole（0100z/K2224/K2225）で既killなので確認（2系統）・残り57盤が新規 sub-boundary kill（各 kill で s(n₀(k)−1)≥k+1、例: s≥46 at n≥7,116・s≥990 at n≥80,369,600）。正の対照: board(6) 実在飽和5点集合 {−6,−2,2,3,4}・鏡映で補題厳密一致（S=1・u=(−4,9)・j=Q=69）。独立クロスチェック: b2brute.py（ソルバ不使用）で k=5..101 の25盤完全一致。mom3: c₁S+Σuᵢ³−3(k−2)SQ≡0 (mod 6)（c₁=1−(k−2)(k−7)/2・実例検証済み）は b1 17生存盤・b2 189生存盤とも追加killなし。mom4 も追加killなし。b3 掃引 k=6..40（27盤）すべて SURVIVE・kill 0"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: proved
  classification: [counting-bounds, maximal-safe]
  coverage: "補題は全 b≥0・全 k≥4・全 n の全称命題。掃引は b2 盤 k=5..1000（249盤）と b3 盤 k=6..40（27盤）"
  conditions: 標準の飽和・安全定義（K2200 と同一）・b = C(k,3)−(2n+1−k) ≥ 0
  verification: [paper-proof, machine-check, independent-implementation]
  certificate: 一般補題の紙証明 + 実在飽和集合2件での厳密一致 + b2brute との25盤交叉 + mom3/mom4 の実例検証
  independent_check: "b2brute.py は b2scan.py とコードパスを異にする（合同式ソルバ不使用・(S,w) 直接列挙）独立実装で k=5..101 の25盤が完全一致（ミスマッチ 0）。正の対照は board(6) の実在飽和5点集合 {−6,−2,2,3,4}・鏡映 {−4,−3,−2,2,6}（j=Q=69・全恒等式一致）。mom3 は b1 実在 {−3,−1,1,2}@board(3)（78≡0）と b2 実在 {−6,−2,2,3,4}@board(6)（48≡0）で検証。b3scan は b3brute と交叉。第三者検証（0434z・2026-12-13・別セッション）: 独立第3系統2実装（mod 2D 完全剩余系の全根走査で k=5..101・独自因数分解+Tonelli-Shanks+Hensel+CRT ソルバで k=105..1000・出版 cong_solver.py は不参照）で249盤全 verdict が本項と完全一致（kill 60・survive 189・集合は要素単位）・出版 SURVIVE witness 189 個すべてが独立条件チェッカを通過・Qmin/Qmax 独自実装は brute 300 試行一致・board(6) の飽和5点集合は独立全世界列挙でちょうど2集合（出版集合と鏡映）を確認（parabola-budget2-xcheck-0434z-20261213）。b2 (1000,2000] 延伸（0350z・別セッション）: 出版ピン b2scan.py・cong_solver.py byte-exact 再実行で62 kill（§2 台帳に対してすべて新規）・188 survive、τ(k)=n₀(k)−[b2killed] の単調性 k=5..2000 と sub-boundary アンカー122行の厳密単調を機械検証（parabola-b2ext-1000-2000-0350z-20261213・§7）。mom3/mom4・b1・b3 の第三者検証（0550z・別セッション）: b2 kill 規則に mom3/mom4 を追加フィルタとして挿入した再走査（mom3/mom4/both の3モード）で249盤 kill=60/survive=189 不変。b1 16盤は S 全候補列挙で mom3 通過候補 ≥1・出版例 S が候補内で mom3 通過（S 候補数は mom3_b1survivors.log と完全一致）・QR 法（2A·S²≡−N (mod D) の gcd 簡約+独立ソルバ）は16盤で列挙と完全一致。k=4616155 は QR+mom3-first+閉形式 Qmax で S=±772406 が mom3 通過（出版例 S=−772406 と一致）。b3 は出版27 witness すべてが独立条件チェッカを通過（27/27）・独立 fold（(S,u₁) 固定→w²≡Ξ₃+S·D (mod 2D)・2D 完全剩余系テーブル）による全走査で27盤すべて SURVIVE が本項と完全一致・異なる witness 27個も全通過（parabola-momb1b3-xcheck-0550z-20261213・§8）"
  note: "b2 生存189盤・b3 生存27盤は必要条件の通過のみで存在主張ではない。(9,45)(13,148)(29,1840) は確認で新規主張しない。b2 拡張 (1001,10⁴] は出版時点で実行中（未完・採用せず）。b3 盤 k=31..40 は open。K番号は仮番号。11×11 空盤には影響しない。b2 の (1000,2000] は §7（0350z・別セッション）で掃引確定（62 kill・すべて新規）・残る (2000,10⁴] は open。mom3/mom4・b1・b3 の第三者検証は §8（0550z・別セッション）で完了"
---

# K2234: 一般 budget-b モーメント補題と b2 掃引

## 1. 補題（紙証明）

T ⊆ board(n)、|T| = k を飽和集合、b := C(k,3)−(2n+1−k) ≥ 0 とする。
割付けは単射でちょうど b 個の未使用3点組 u₁,…,u_b が残る:

- (i) **Σuᵢ = k(k−3)/2 · S**（割付け選択に依らず固定）。
- (ii) **|uᵢ| ≤ 3n−3**（相異なる3点の和の絶対値最大。
  3点組和 = −t (t∈T) は t がその3点組に含まれる場合のみで会計健全）。
- (iii) **Q·D = 2W₃ − 2(k−2)S² + 2Σuᵢ²**、Q = Σt² ∈ [Qmin, Qmax]
  （和 S の k 個の相異なる整数の2乗和の厳密な範囲）で **Q ≡ S (mod 2)**。
- 系: |S| ≤ 2b(3n−3)/(k(k−3))。

b=0 で K2223・b=1 で K2226 を回収する統一形。
**kill規則**: どの (S, u₁..u_b) も (iii) を満たさなければ飽和集合は不存在。

## 2. b2 掃引 k=5..1000: 60 kill（57 NEW + 3 CONFIRM）

b2 盤 = k ≡ 1 (mod 4)・n = n₀(k)−1（k>30 で処女地）。
折り畳み合同式 w² = Ξ(S)+jD (mod 2D)（w = u₁−u₂・j = Q）を
合同式ソルバで解く。**60 kill / 189 survive**:

- **CONFIRM（3盤・2系統確定）**: (9,45)・(13,148)・(29,1840)
  （residue-pigeonhole 0100z/K2224/K2225 の既知killの独立確認）。
- **NEW（57盤）**: k = 45, 53, 77, 97, 109, 141, 157, 173, 185, 205,
  229, 237, 269, 273, 285, 301, 317, 333, 361, 365, 397, 405, 413, 429,
  449, 461, 477, 493, 525, 537, 541, 557, 581, 589, 621, 625, 653, 669,
  685, 713, 717, 749, 757, 781, 797, 801, 813, 845, 877, 889, 909, 925,
  933, 941, 973, 977, 989。各 kill は sub-boundary 閾値
  s(n₀(k)−1) ≥ k+1（アンカー表は K2235 の chain ログに統合）。
- 正の対照: board(6) 実在飽和5点集合 {−6,−2,2,3,4}・鏡映で
  補題厳密一致（S=1・u=(−4,9)・j=Q=69）。
- 独立クロスチェック: b2brute.py（ソルバ不使用・別コードパス）で
  k=5..101 の25盤完全一致。

## 3. 第3・第4モーメント（追加 kill なし・否定的知見）

- **mom3**: c₁S + Σuᵢ³ − 3(k−2)SQ ≡ 0 (mod 6)、
  c₁ = 1−(k−2)(k−7)/2。実在例2件で検証済み。
  b1 17生存盤・b2 189生存盤とも**追加killなし**。
- **mom4**: DD4·Q + 4S²(k−5) + 3(k−2)Q² ≡ W₄ + Σuᵢ⁴ (mod 6)。
  **追加killなし**。
- **モーメント階層の kill 力は第2次で飽和する**（mod-6 では
  第3次以降常に満たされる）。

## 4. b3 掃引: 27盤すべて SURVIVE（kill 0）

b3 盤 = k ≢ 1 (mod 4)・n = n_b(k)−1。k=6..16（9盤）+ k=17..40（18盤）
= 27盤すべて SURVIVE。b=3 は自由パラメータ2個で必要条件が弱く
フィルタにならない（別手法が必要）。b3 盤 k=31..40 は open。

## 5. エピステミクス

- 補題は紙証明・kill は無条件。生存は必要条件の通過のみ。
- (9,45)(13,148)(29,1840) は「確認」として明記（新規と主張しない）。
- b2 (1001,10⁴] 拡張は実行中・未完（採用しない）。
- 11×11 空盤は UNKNOWN のまま。K番号は仮番号。

## 6. 第三者検証（0434z・2026-12-13）

独立第3系統（mod 2D 完全剩余系の全根走査 k=5..101 + 独自因数分解+TS+Hensel+CRT
ソルバ k=105..1000・出版 cong_solver.py は不参照）で249盤全 verdict が本項と
完全一致（kill 60・survive 189・集合は要素単位）。出版 SURVIVE witness 189 個
すべてが独立条件チェッカを通過（u₁,u₂ 整合含む）。Qmin/Qmax 独自実装は
brute 300 試行一致。正の対照 board(6) は独立全世界列挙で飽和5点集合が
ちょうど2集合（出版集合と鏡映）。
キット: research/experiments/parabola-budget2-xcheck-0434z-20261213/。

## 7. b2 (1000,2000] 延伸（0350z・2026-12-13）

出版ピン b2scan.py・cong_solver.py（0410z キット・byte-exact・sha256 は
MANIFEST で照合）で b2 盤 k=1001..2000（k≡1 mod 4・250盤）を掃引:
**62 kill（§2 の60盤台帳に対してすべて NEW）・188 SURVIVE**
（kill率 24.8% は k≤1000 の 60/249 = 24.1% と整合）。

kill: k = 1005, 1021, 1037, 1053, 1065, 1069, 1101, 1109, 1133, 1153,
1165, 1181, 1197, 1229, 1241, 1261, 1285, 1293, 1309, 1325, 1329,
1357, 1373, 1389, 1417, 1421, 1437, 1453, 1461, 1485, 1501, 1505,
1517, 1549, 1557, 1565, 1581, 1593, 1613, 1637, 1645, 1677, 1681,
1693, 1709, 1725, 1741, 1769, 1773, 1805, 1813, 1821, 1837, 1857,
1869, 1901, 1933, 1945, 1949, 1965, 1989, 1997。

b2ext_verify.py（fails=0）: kill 台帳の新規性（§2 の60と disjoint）・
FINAL行算術・**τ(k) = n₀(k)−[b2killed] は拡張台帳（60+62=122 kill）で
k=5..2000 全範囲で厳密単調**・sub-boundary アンカー行は 60→122 行
（全体で n も s も厳密単調・例: s ≥ 1006 at n ≥ 84,337,756・
s ≥ 1998 at n ≥ 662,675,492）。
キット: research/experiments/parabola-b2ext-1000-2000-0350z-20261213/。
b2 SURVIVE 188盤は必要条件の通過のみで存在主張ではない。
§5 で実行中とされていた (1001,10⁴] 拡張とは別の実行による
(1000,2000] の確定であり、残る (2000,10⁴] は open。
11×11 空盤は UNKNOWN のまま。

## 8. mom3/mom4・b1・b3 の第三者検証（0550z・2026-12-13）

§3（mom3/mom4 否定的知見）と §4（b3 掃引 27盤 SURVIVE）の独立第3系統検証
（依存は 0434z レーンの独立実装キットのみ・出版コードは不参照）:

- **b2 × mom3/mom4**: b2 kill 規則に mom3/mom4 の mod-6 条件を追加
  フィルタとして挿入し249盤を3モード（mom3/mom4/both）で再走査 →
  いずれも **kill=60 / survive=189 不変**（kill 集合も要素単位一致）。
  実例2件（b1 {−3,−1,1,2}@board(3)・b2 {−6,−2,2,3,4}@board(6)）の
  mom3/mom4 値を手計算+assert で確認。
- **b1 × mom3**: 16盤は S 全候補列挙で mom3 通過候補 ≥1・出版例 S が
  すべて候補内で mom3 通過（S 候補数 3,2,1,1,2×12 は出版
  mom3_b1survivors.log と完全一致）。QR 法（2A·S²≡−N (mod D) を
  gcd 簡約+逆元で解く）は16盤すべてで列挙と S 候補集合完全一致。
  k=4616155 は QR + mom3-first 順序 + 閉形式 Qmax で S=±772406 の
  2候補が mom3 通過（出版例 S=−772406 と完全一致）→ **17/17 追加 kill なし**。
- **b3 掃引**: 出版27 witness (S,u₁,u₂,u₃,j) すべてが独立条件チェッカを
  通過（恒等式・Σu=e1・|uᵢ|≤3n−3・Q≡S mod 2・Q∈[Qmin,Qmax]・失敗 0）。
  独立 fold（(S,u₁) 固定→w=u₂−u₃ の w²≡Ξ₃+S·D (mod 2D)・2D 完全剩余系の
  根テーブル事前計算）で27盤を全走査 → **すべて SURVIVE（kill 0）** が
  §4 と完全一致。走査順が異なる witness 27個もすべて条件チェッカ通過。

キット: research/experiments/parabola-momb1b3-xcheck-0550z-20261213/。
依存 b2xcheck.py・b2xfast.py は 0434z 出版版と sha256 一致（byte-exact）。
生存盤は必要条件の通過のみで存在主張ではない（§5 と同一の解釈）。
11×11 空盤は UNKNOWN のまま。

