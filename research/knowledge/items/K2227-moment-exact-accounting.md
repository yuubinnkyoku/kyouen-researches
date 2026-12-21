---
id: K2227
title: "budget-1盤の正確勘定residue（moment-constrained exact accounting）: 使用3点組の和は外点の符号反転と正確に全単射するため、budget-1盤では全ての剰余 s で tri[s] = ext[−s] + [s = sum(u) mod q] という等式が成り立つ（K2224/K2225の不等式の精密化・紙証明）。これにK2226のモーメント強制（S・Σt²の候補と分布上の合同条件）を組み合わせると、moment単独でもresidue単独でも死ななかった二重頑健盤 (16,287)（q=11）と (19,493)（q=4）がkillされ、(12,115) は q=14→3、(28,1651) は q=3→2 に激減。(8,31)（q=8）・(11,87)（q=4）も独立kill。**5≤k≤40 の素朴鳩の巣境界盤 n_max(k) は k=4 を除き全滅**（k≡1 mod 4 は K2223 紙証明・k≢1 mod 4 は residue/moment/hybrid）。計数可能域は k=16: n≤286・k=19: n≤492 に縮小。先験的下界は n≥287 で s≥17・n≥493 で s≥20 が埋まり、n≥115 で s≥13 から n≥4959 で s≥41 まで無段差の連鎖に"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-budget0-moment-0200z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- exact accounting lemma for budget-1 boards (tri[s] = ext[-s] + [s = sum(u)])
- hybrid moment+residue kills of the doubly-robust boards (16,287) and (19,493)
- all naive-pigeonhole boundary boards n_max(k) dead for 5<=k<=40 except k=4
- a priori chain without gaps: s(n)>=13..41 for n>=115..4959
relations:
- type: refines
  target: K2224
  note: "K2224 の不等式 #{外点 ≡ r} ≤ #{3点組 ≡ −r} は budget-1 盤では等式 tri[s] = ext[−s] + [s = sum(u) mod q] に精密化される（使用3点組↔外点の全単射の帳簿）。moment制約（S・Σt² の合同条件）との組み合わせで列挙は ~1/q² に枝刈りされ q≈16..18 まで到達可能"
- type: extends
  target: K2226
  note: "K2226 のモーメント強制（S候補・Σt²）を分布の合同条件として剰余探索に注入。K2226 で残った二重頑健盤 (16,287)・(19,493) が本項でkillされ、k≤40 の budget-1 境界盤は k=4（実在）を除き全滅"
- type: related
  target: K2223
  note: "k≡1 (mod 4) の境界盤は K2223 の紙証明で既に全滅。よって 5≤k≤40 の全境界盤 n_max(k) が閉じた（k=5 n=7 は完全列挙・K2200 §4 slack 盤と整合）"
- type: related
  target: K2225
  note: "(28,1651) は K2225 の residue q=3 でkill済みだが本項の hybrid では q=2。(22,780) は budget-1 だが moment整数性でkill済み（hybrid不要）"
- type: related
  target: K2230
  note: "本項のハイブリッドの残存生存盤（k=143,1362,2679,7887）への適用は K2230（0200z）が完了（K2228 が k=56 をkill）。生存12盤は k=4 のみ"
artifacts:
- path: research/experiments/parabola-budget0-moment-0200z-20261213/README.md
  role: proof
  note: "§8（hybrid）: 正確勘定補題の証明・kill表・k≤40 境界盤全滅の主張・先験的連鎖・エピステミクス"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/modpigeon_b1.mjs
  role: verifier
  note: "主実装: moment候補計算＋分布の合同条件（joint DPで~1/q²枝刈り）＋正確勘定等式の全数検査。正の対照 (4,3) は全 q で生存（0330zエラータ: momentCandidates の Number 精度は k≥13,779 で破損し auto モードは無効 → §8）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/scripts/verify_modpigeon_b1.py
  role: verifier
  note: "独立Python実装（要素展開+itertools.combinationsの3点組計数・構造的に異なる列挙）: kill 6盤全件一致・(16,287) q=10 は1件生存の一致・実在飽和4点集合3件の整数レベル検証（全割付けで unused-sum = S·k(k−3)/2・正確勘定が全 q=2..12 で成り立つことを直接確認）・失敗 0"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/modpigeon_b1.log
  role: data
  note: "6盤の走査ログ（kill q と S候補・正の対照）"
- path: research/experiments/parabola-budget0-moment-0200z-20261213/output/verify_modpigeon_b1.log
  role: data
  note: "Python独立検証の実行ログ（total failures: 0）"
- path: research/experiments/parabola-k2227-hybrid-thirdparty-xcheck-0250z-20261213/README.md
  role: verifier
  note: "0250z第三者検証（XCHECK-0250Z OK）: X1輸送ピン7/7・X2補題独立再導出・X3第三系統実装（MITM+Kronecker/Newton）でkill6盤・全q計数・証人分布一致・X4出版エンジン再実行byte-exact・X5実在対照6件・X6組み立て+連鎖表全列・X7 k=41..300生存一致"
scope: "放物線零和盤 board(n)=[−n,n] の budget-1 境界盤（k≢1 mod 4 の n_max(k)）における飽和集合の必要条件の組み合わせ（有限完全列挙・無条件）。k=4 n=3 の生存は必要条件の通過のみ（実在6件は別途完全列挙で確認済み・0150zエラータで3→6件に修正）"
evidence: "補題（紙証明）: budget-1 盤では使用3点組の和の整数多重集合は {−p : p 外点} と正確に一致し（全単射）、全3点組 = 使用 + u だから、全ての剰余 s で tri[s] = ext[−s] + [s = sum(u) mod q]。K2224 の不等式はこの等式の落とし。moment制約: 分布 c は Σc_r·r ≡ S・Σc_r·r² ≡ Σt² (mod q)（K2226 の候補表から）。kill 6盤: (8,31,q8)・(11,87,q4)・(12,115,q3)・(16,287,q11)・(19,493,q4)・(28,1651,q2)。検証2系統: modpigeon_b1.mjs（joint DP枝刈り+閉形式3点組計数）と Python（要素展開+総当たり3点組計数・別構造の列挙）が全件一致（失敗 0）。実在対照: board(3) の飽和4点集合6件（0150zエラータ: 当時検証した3件はS<0半分・全6件が等式を満たす）が全 q=2..12 で等式を直接満たす"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: computed
  classification: [counting-bounds, maximal-safe]
  coverage: "k≤40 の budget-1 境界盤のうち moment生存盤 6盤（k=8,11,12,16,19,28）に適用し全件kill。k=4 は正の対照として生存。k=31..40 は K2226 moment整数性でkill済み・k=6,7,10,14,15,18,20,22,23,24,26,27,30 は K2226/K2224/K2225 でkill済み"
  conditions: 標準の飽和・安全定義（K2200 と同一）・budget-1（外点数=C(k,3)−1）
  verification: [paper-proof, machine-check, independent-implementation]
  certificate: 正確勘定補題（紙）+ moment候補（K2226）+ 剰余分布の有限完全列挙（2実装交叉・実在対照 PASS）
  independent_check: "verify_modpigeon_b1.py: kill 6盤全件一致・実在飽和集合の整数レベル等式検証・(16,287) q=10 の生存一致。0250z第三者検証（XCHECK-0250Z OK）: 第三系統実装（MITM列挙+Newton恒等式/Kronecker substitution・出版2実装と無共有）でkill 6盤・全q掃引計数・(16,287) q=10 証人分布・k=5..40組み立て・連鎖表29列・境界未満residue kill 14件を全件再現（誤記1件修正: §4注記 k=s−4→s−1）"
  note: "k=8 n=31・k=11 n=87 のkillは 0100z セッションの residue による先行kill[未出版]と独立一致（当セッションは別手法での再発見として記録・領域主張 k=8: n≤30・k=11: n≤85 は 0100z のまま）。K2200 §4 表への反映は次回統合時"
---

# K2227: moment + 正確勘定 residue のハイブリッド

## 1. 正確勘定補題（紙証明）

budget-1 盤（外点数 = C(k,3)−1）で飽和集合 T をとる。使用3点組の和の
多重集合は {−p : p 外点} と**整数レベルで正確に一致**する（全単射）。
全3点組 = 使用 ∪ {u}（u は K2226 の未使用3点組）だから、任意の法 q・
剰余 s で:

  **tri[s] = ext[(q−s) mod q] + [s ≡ sum(u) (mod q)]**

tri[s] = T の3点組で和 ≡ s のものの個数・ext[r] = 剰余 r の外点数。
K2224/K2225 の不等式（ext ≤ tri）はこの等式の弱い形である。
**等式は budget-1 でのみ成り立つ**（一般の盤では未使用3点組が b 個
あり、tri[s] − ext[−s] = 未使用のうち和 ≡ s の個数になる）。

さらに K2226 の moment強制から、T の剰余分布 c は
Σ c_r·r ≡ S・Σ c_r·r² ≡ Σt² (mod q)（S・Σt² は K2226 の候補表の値）
を満たす必要がある。ある q でこれら3条件を満たす分布が1つもなければ
盤はkill（紙証明2本 + 有限完全列挙）。

## 2. kill 6盤（2実装交叉・失敗 0）

| k | n | kill q | S候補 | Σt² | 意義 |
|---|---|---|---|---|---|
| 8 | 31 | 8 | 0, ±4 | 1,302 / 1,696 | 0100z residue kill[未出版] と独立一致 |
| 11 | 87 | 4 | ±3 | 12,539 | 0100z residue kill[未出版・q=4] と独立一致 |
| 12 | 115 | **3** | 0 | 22,330 | residue 単独では q=14 が必要だった |
| **16** | **287** | **11** | 0 | 172,200 | **二重頑健盤が崩壊・k=16 計数可能域 n≤286** |
| **19** | **493** | **4** | ±3 | 586,373 | **二重頑健盤が崩壊・k=19 計数可能域 n≤492** |
| 28 | 1651 | **2** | ±1 | 9,211,801 | residue 単独では q=3 が必要だった |

正の対照: (4,3) は全 q=2..8 で生存（実在する飽和4点集合と整合。
出版時点で検証した3件は Python で整数レベルの等式検証を全 q=2..12 で PASS。
0150zエラータ: 飽和4点集合は実在6件（残る3件は上記3件の符号反転）で、
6件全てが0150z・0250z両検証で等式+可行分布所属をPASS）。

## 3. k≤40 の素朴鳩の巣境界の完全閉鎖

- k ≡ 1 (mod 4)（budget-0）: K2223 の紙証明で 9 ≤ k ≤ 40 全滅
  （k=5 n=7 は完全列挙で不在）。
- k ≢ 1 (mod 4)（budget-1）: k=6,7 は moment 整数性・k=10,14,15,18,20,23,24,
  26,27,30 は residue+moment・k=22 は moment・k=31..40 は moment・
  **k=8,11,12,16,19,28 は本項の hybrid** — k=4（実在）を除き全滅。

**帰結: 5 ≤ k ≤ 40 のどの k でも、素朴鳩の巣境界盤 n_max(k) に飽和
k 点集合は存在しない**（手法は k によって異なるが、すべて紙証明補題 +
有限完全列挙の無条件結果）。

## 4. 先験的下界（無段差の連鎖）

本項で n ≥ 287 → s ≥ 17・n ≥ 493 → s ≥ 20 が埋まり、連鎖に段差が
なくなった:

| n ≥ | 115 | 148 | 187 | 233 | **287** | 346 | 416 | **493** | 578 | 673 | 780 | 895 | 1022 | 1161 | 1312 | 1474 | 1651 | 1840 | 2043 | 2262 | 2495 | 2744 | 3008 | 3289 | 3587 | 3903 | 4236 | 4588 | 4959 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s ≥ | 13 | 14 | 15 | 16 | **17** | 18 | 19 | **20** | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 |

（各列で k = s−1 がその n でkillされていることによる。k=33/37 は
K2223 budget-0 kill。※初出の「k = s−4」は誤記で、0250z第三者検証が
29列すべての被覆を機械検証した上で s−1 に修正。表の値自体は全列正しい。）

## 5. エピステミクス

- 正確勘定補題・moment補題は紙証明。kill判定は有限完全列挙
  （2実装交叉・実在対照 PASS）で無条件。
- k=4 n=3 の「生存」は必要条件の通過であり、実在6件（0150zエラータ）は
  完全列挙による別確認。counting-feasible（k=16 n≤286・k=19 n≤492 等）は存在主張
  ではない。
- 11×11 空盤の勝敗に影響しない（放物線盤の計数下界）。
- k > 40 の budget-1 生存盤（k=56, 143, 1362, 2679, 7887）は
  **K2228（0150z・k=56）と K2230（0200z・k=143,1362,2679,7887）で全滅**。
  生存12盤は k=4（実在）のみ。

## 6. 今後

- ~~k=56 (n=13,887) への hybrid 適用~~ → **完了（K2228・0150z・2026-12-13）**:
  S候補 ±16（Σt²=1,247,311,816）で q=2 可行（c=[28,28]）・**q=3 でkill**
  （2実装交叉: joint-DP 出版JS + 枝刈りなし全数列挙1,653分布・第三者検証は
  未実施）。これにより k≤56 の境界盤は全滅し、先験的連鎖は n≥13,887 で
  s≥57 まで延伸。~~次の未処理 moment 生存盤は k=143 (n=238,666)~~ →
  **完了（K2230・0200z・2026-12-13）**: k=143・1362・2679・7887 も
  hybrid でkill（いずれも q=2・2実装交叉・K2228 の k=56 も第三系統確認）。
  生存12盤は k=4 のみ残り、4≤k≤10⁴ の境界盤は完全閉鎖・連鎖は
  s=13..10001 で無段差（K2230 §4）。
- 生存12盤の数論的特徴づけ（K2226 §6 と共通の次の一手）。
- K2200 §4 表への反映（k=8..40 行・次回統合時）。

## 7. 第三者検証（0250z長期レーン・XCHECK-0250Z OK）

キット `research/experiments/parabola-k2227-hybrid-thirdparty-xcheck-0250z-20261213/`。

- **X1**: 輸送ピン7/7 byte-exact。**X2**: 正確勘定補題を独立再導出（任意の
  割付けφの補集合 u_φ の和が全割付けで S·k(k−3)/2 に一致することから等式が従う
  ことを自力で再構成・第2モーメントの代数も出版式と一致）。
- **X3**: 第三系統実装（残差半分割のMITM辞書結合 + Newton恒等式
  6·tri = f³−3fg+2h をKronecker substitutionで計算・出版2実装と無共有）で
  kill 6盤を独立確認。全q掃引の計数が出版JSと全点一致（S≥0規約で20/20点・
  ±S計数一致で逆像全単射 c↦c[(q−r)%q] も確認）。(16,287) q=10 の唯一の
  可行分布 [2,1,1,2,2,2,2,2,1,1] が出版証人と完全一致。
- **X4**: 出版エンジン再実行が出版ログと byte-exact（7/7・Python検証器も）。
- **X5**: board(3) の飽和4点集合6件（0150zエラータを独立確認）が全 q=2..12 で
  整数レベル等式+可行分布所属 PASS。
- **X6**: k=5 n=7 完全列挙（safe 2244・飽和0）・budget-0/1 moment算術
  （生存6盤一致）・境界未満 residue kill 14件を自前のK2224不等式実装で再確認
  （(20,578,q9) を含む）・組み立て（k=5..40 の n_max(k)∈kill集合）と先験的
  連鎖表29列×k'≤s−1 の被覆を機械検証 ALL PASS。
- **X7**: k=41..300 の moment 走査で生存は k=56・k=143 のみ（K2226生存リスト
  と一致・k=232 はパリティkill）。
- **誤記修正**: §4注記「k = s−4」→「k = s−1」（表の値は全列正しい）。
  実在飽和4点集合「3件」の記述を0150zエラータ（6件）に合わせて修正。
- 11×11 空盤は UNKNOWN のまま（本項は放物線盤の計数下界）。

## 8. エラータ（0330z・2026-12-13）: modpigeon_b1.mjs momentCandidates の Number 精度

0330z 第三者確認（キット `parabola-b1cong-1e7-0330z-20261213` §5・
再現スクリプト `scripts/pin_errata_check.mjs`）で発見・実証:

- `momentCandidates` が `A = k²(k−3)²/4 − (k−2)` を Number 精度で計算
  する。**最初の破損は k=13,779**（A = 9,007,861,024,687,727 > 2⁵³−1）。
  [4,40000] で破損 A を持つ k は 25,570 個。
- **k=22576 で発火実証**: 出版関数は S 候補なし（偽の integrality
  kill）を返すが、真は S=±10694・
  Σt²=2,305,934,877,611,682,169,995,410,286 の生存盤
  （K2231 §2・§3 と一致。q=2 平衡分布1件生存 → q=3 kill）。
- **出版結果への影響はない**: 本項の出版 kill・検証はすべて k≤7887
  < 13,779。K2231 の処女地 pin 比較窓 k=10001..12000 も閾値未満。
  `b1moment.mjs`（K2226 スキャナ）も同構造だが出版範囲は k≤10⁴ で
  無影響。K2231 の `b1fast_scan` は BigInt ベースで無影響。
- **auto モードは k≥13,779 で無効**。手動モード（S/sumsq を外部から
  渡す）が必須。さらに Smax = ⌊6n/(k(k−3))⌋ の 6n も n > 約1.5·10¹⁵
  （k ≳ 24,000）で Number を溢れるため同様に手動指定が必要。
