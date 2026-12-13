---
id: K2235
title: "b1 モーメント掃引の BigInt 独立実装による 10⁸ までの延伸: 較正窓 (4,10⁷] は出版18生存盤と完全一致・新窓 (94,906,268,10⁸] は 3,820,300 kill（KMAX 再kill含む）・生存 0 で b1 境界盤は 4≤k≤10⁸ で k=4（実在）を除き完全閉鎖。連鎖は s=13..100,000,001 まで無段差で最終アンカー n≥83,333,330,833,333,399,999,999 ⟹ s≥100,000,001（組み立て機械検証 fails=0・sub-boundary アンカー60行中57行 NEW・3行 CONFIRM）。(10⁸,10⁹] 窓の掃引中に19番目の新 survivor k=115,965,452 を発見（D=2²×11×7001×43,656,053,933 で奇素因数3個・18盤の「≤2個」パターンを破る・Theorem C は PASS・S候補 ±10,614,118・hybrid kill は open）"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-b1-bigint-1e8-0410z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- BigInt b1 sweep extended from 94,906,268 (JS Number limit) to 10^8: 3,820,300 new-window kills, 0 survivors
- budget-1 boundary boards closed for all 4 <= k <= 10^8 except k=4 (real)
- a priori chain gapless for every s = 13..100,000,001; final anchor n >= 83,333,330,833,333,399,999,999 => s >= 100,000,001
- new 19th moment-survivor k=115,965,452 in the in-progress (10^8,10^9] window (D has 3 odd prime factors, breaking the <=2 pattern; Theorem C PASS; hybrid kill open)
relations:
- type: extends
  target: K2231
  note: "K2231 §6 の次回課題「BigInt-D 版への延伸」を実行。独立 Python 実装（K2231 キットとコード無共有・K2226 補題文のみから再実装・ネイティブ多倍長）で (4,10⁷] の生存18盤を完全再現（較正）し (94,906,268,10⁸] を新規に閉鎖。連鎖アンカーを n_b(94,906,268)=71,236,640,181,327,615,922,291 から n_b(10⁸)=83,333,330,833,333,399,999,999 に更新"
- type: extends
  target: K2234
  note: "K2234 の b2 60 kill（57 NEW+3 CONFIRM）を sub-boundary 台帳に統合し、τ(k)=n_b(k)−[b2killed] の単調性ごと連鎖 s=13..100,000,001 を機械検証"
- type: related
  target: K2233
  note: "新 survivor 115,965,452 は Theorem C の QR 必要条件を3素因数すべて PASS（必要条件と整合・生存盤のQR検証の初の大規模実例）。survivor_115965452.py は S 候補探索を合同式直接求解で実装"
- type: related
  target: K2230
  note: "survivor 115,965,452 の hybrid kill（q=2/q=3 exact・D~1.3×10¹⁶ で BigInt 必要）は open。18盤と同じ hybrid レパートリーの適用が次回候補"
artifacts:
- path: research/experiments/parabola-b1-bigint-1e8-0410z-20261213/README.md
  role: proof
  note: "§1 主結果（較正・新窓・連鎖 10⁸・アンカー表）・§2 survivor 115,965,452 の構造・§3 アルゴリズム・§4 エピステミクス"
- path: research/experiments/parabola-b1-bigint-1e8-0410z-20261213/scripts/b1sweep.py
  role: verifier
  note: "BigInt 主スキャナ（K2231 と同じ合同式直接求解をネイティブ多倍長で独立実装・state file で resume 可）"
- path: research/experiments/parabola-b1-bigint-1e8-0410z-20261213/scripts/chain_assembly_1e8.py
  role: verifier
  note: "連鎖組み立て機械検証: ledger 完全性・n_b 単調性・τ(k) 単調性（k=5..1000）・s=13..100,000,001 無段差・fails=0 ALL PASS"
- path: research/experiments/parabola-b1-bigint-1e8-0410z-20261213/scripts/survivor_115965452.py
  role: verifier
  note: "新 survivor の構造解析（D 因数分解・Theorem C QR 検証・S 候補を合同式直接求解で列挙）"
- path: research/experiments/parabola-b1-bigint-1e8-0410z-20261213/output/
  role: data
  note: "cal.log（較正窓・生存18盤一致）・new.log（新窓・3,820,300 kill・生存0）・chain_assembly_1e8.log（fails=0・アンカー表60行）・survivor_115965452.log・w1e9_progress_snapshot.log（(10⁸,10⁹] の in-progress スナップショット）・MANIFEST-sha256"
- path: research/experiments/parabola-b1-bigint-d-structure-thirdparty-xcheck-0434z-20261213/
  role: verifier
  note: "0434z 第三者検証キット（出版キットコード不使用・45 check PASS・両窓の独立全再現・survivor 115,965,452 の2系統再現・pin-rule parity 機械確認）"
scope: "放物線零和盤 board(n)=[−n,n] の budget-1 境界盤（k≢1 mod 4・n_b(k)=(C(k,3)+k−2)/2）における飽和 k 点集合の不可能性（K2226/K2227 紙証明補題 + 合同式求解・有限完全列挙・無条件）+ 4≤k≤10⁸ の境界盤閉鎖と先験的連鎖 s=13..100,000,001 の組み立て + (10⁸,10⁹] 窓の途中観測（survivor 発見・in-progress）"
evidence: "掃引: b1sweep.py（独立 Python・ネイティブ多倍長・K2231 の JS 実装とコード無共有）で較正窓 (4,10⁷] の 7,499,980 盤を走査し kill 7,499,980・生存は出版の18盤（k=4,8,11,12,16,19,28,56,143,1362,2679,7887,22576,25723,25884,34095,2837612,4616155）と S 候補・Σt² 全桁で完全一致。新窓 (94,906,268,10⁸] の 3,820,300 盤（KMAX 再kill 1 含む）をすべて kill・生存 0。よって b1 境界盤は 4≤k≤10⁸ で k=4（実在6件の正の対照）を除き完全閉鎖（3系統: 出版 JS・0330z 一般根-篩い・本 BigInt Python）。連鎖: chain_assembly_1e8.py が kill 台帳（K2223 紙証明/K2226/K2230/K2231 hybrid/K2234 b2 60 kill/本掃引）から ledger 完全性・n_b 単調性・τ(k)=n_b(k)−[b2killed] の k=5..1000 単調性・s=13..100,000,001 無段差を機械検証（fails=0 ALL PASS）。最終アンカー n≥83,333,330,833,333,399,999,999 ⟹ s≥100,000,001（n_b(10⁸)=83,333,330,833,333,399,999,999・旧アンカー n_b(94,906,268)=71,236,640,181,327,615,922,291 から更新）。sub-boundary アンカー60行のうち57行 NEW・3行 CONFIRM（(9,45)(13,148)(29,1840) は residue 系統の既知killで K2234 が独立確認・k=237 の行抜けは修正済み）。(10⁸,10⁹] 窓: 掃引実行中（in-progress・w1e9_progress_snapshot.log は k=4.1×10⁸ 時点のスナップショット）に k=115,965,452・n_b=129,958,478,442,598,773,954,675 で19番目の moment-survivor を発見。D=13,447,985,477,737,052=2²×11×7001×43,656,053,933 は奇素因数3個で18生存盤の「≤2分裂素数」パターンを破る最初の生存盤。Theorem C（K2233）の QR 条件は3素因数すべて PASS・S 候補は ±10,614,118 の2本（Smax=57,982,726）・Q=2.18×10⁵³。hybrid kill は open（D~1.3×10¹⁶ で BigInt 必要・中間 survivor は最終アンカーに影響しない）"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: computed
  classification: [counting-bounds, maximal-safe]
  coverage: "4≤k≤10⁸ の budget-1 境界盤（k=4 を除く全 k）+ k≡1 mod 4 側は K2223 で全範囲 + b2 sub-boundary k≤1000 は K2234。(10⁸,10⁹] は in-progress（survivor 115,965,452 のみ本項の観測として記録）"
  conditions: 標準の飽和・安全定義（K2200 と同一）・budget-1（外点数 = C(k,3)−1）
  verification: [paper-proof, machine-check, independent-implementation]
  certificate: K2226/K2227 の紙証明補題 + 独立 BigInt 実装（出版 JS・0330z 系統と合わせ3系統）+ 連鎖組み立て機械検証（fails=0）
  independent_check: "較正窓 (4,10⁷] で出版18生存盤と S 候補・Σt² 全桁一致（K2231 の JS 実装・0330z 一般根-篩い実装に続き3系統目の一致）。連鎖は chain_assembly_1e8.py が独立に機械検証（K2231 の chain_assembly_large・0330z の chain_assembly_1e7 の後継・k≤10⁷ 部分は先行2系統と一致する台帳から出発）。survivor 115,965,452 の S 候補は全走査（1.16×10⁸）でなく合同式直接求解で導出した点は理論的に同値（D/4 > Smax で根類は区間内に高々少数）。0434z 第三者検証（research/experiments/parabola-b1-bigint-d-structure-thirdparty-xcheck-0434z-20261213/・出版キットコード不使用の独立 j-scan 実装）: 較正窓 (4,10⁷] 全走査で18 SURVIVE 行（S 候補・Σt² 全桁）・100 progress 行・FINAL（kill 7,499,980・生存18）完全一致・新窓 [94906268,10⁸] 全走査で51 progress 行・FINAL（kill 3,820,300・生存0）完全一致（第4系統）・survivor 115,965,452 の S=±10,614,118・Q 全桁は CRT 根列挙と j-scan の2系統で一致・出版 cands 全てが pin-rule parity Q≡S (mod 2) を満たすことを機械確認（k=232 は parity で正しく kill される実例）"
  note: "(10⁸,10⁹] 窓は in-progress（完了主張しない・survivor リストは暫定）。survivor 115,965,452 は moment 必要条件の生存で存在主張ではなく未kill（hybrid open）。b2 (1001,10⁴] 拡張も実行中・未完。11×11 空盤の勝敗には影響しない（放物線盤の計数下界）。K番号は仮番号"
---

# K2235: b1 BigInt 掃引の 10⁸ 延伸・連鎖 10⁸・新 survivor

## 1. 掃引（較正 + 新窓）

- **較正窓 (4, 10⁷]**: 7,499,980 kill・生存は出版18盤と完全一致
  （S 候補・Σt² 全桁一致・3系統目の独立実装）。
- **新窓 (94,906,268, 10⁸]**: 3,820,300 kill（KMAX 再kill 1 含む）・
  **生存 0**。**b1 境界盤は 4 ≤ k ≤ 10⁸ で k=4（実在）を除き完全閉鎖**。

## 2. 連鎖 10⁸（fails=0 ALL PASS）

kill台帳（K2223 紙証明 / K2226 / K2230 / K2231 hybrid /
K2234 b2 60 kill / 本掃引）から ledger 完全性・n_b 単調性・
τ(k) = n_b(k)−[b2killed] の単調性（k=5..1000）・
**s = 13..100,000,001 無段差**を機械検証。

**最終アンカー: n ≥ 83,333,330,833,333,399,999,999 ⟹ s(n) ≥ 100,000,001**
（n_b(10⁸)・旧アンカー n_b(94,906,268) = 71,236,640,181,327,615,922,291）。

sub-boundary アンカー60行: **57 NEW + 3 CONFIRM**
（(9,45)(13,148)(29,1840) は residue 既知killの K2234 による独立確認。
k=237 の行抜けは修正済み）。例: s ≥ 46 at n ≥ 7,116・
s ≥ 990 at n ≥ 80,369,600。

## 3. 新 survivor k=115,965,452（19番目・(10⁸,10⁹] 窓・in-progress）

- n_b = 129,958,478,442,598,773,954,675。
- **D = 2² × 11 × 7001 × 43,656,053,933**: 奇素因数3個で
  18生存盤の「≤2分裂素数」パターンを破る最初の生存盤。
- Theorem C（K2233）QR 条件: 3素因数すべて PASS（必要条件と整合）。
- S 候補 ±10,614,118（Smax = 57,982,726）・Q = 2.18×10⁵³。
- **hybrid kill は open**（D ~ 1.3×10¹⁶ で BigInt 必要）。
  中間 survivor は最終アンカー（10⁸ 版）に影響しない。

## 4. エピステミクス

- kill は紙証明補題+有限完全列挙の無条件結果（3実装系統交叉）。
- (10⁸,10⁹] 窓は in-progress・survivor リストは暫定。
  115,965,452 は必要条件の生存で存在主張ではない・未kill。
- 11×11 空盤は UNKNOWN のまま。K番号は仮番号。

## 5. 第三者検証（0434z・2026-12-13）

0434z 長期レーンが独立 j-scan 実装（出版キットコード不使用）で両窓を
全走査し完全再現（`research/experiments/parabola-b1-bigint-d-structure-thirdparty-xcheck-0434z-20261213/`）:
較正窓は18 SURVIVE 行（S 候補・Σt² 全桁）・100 progress 行・FINAL、
新窓は51 progress 行・FINAL（kill 3,820,300・生存0）。
survivor 115,965,452 は CRT 根列挙と j-scan の2系統で S=±10,614,118・
Q 全53桁一致。pin-rule parity（Q≡S mod 2）の機械確認も含む
（k=232 の合同式解 S=40 は parity 不成立で正しく kill）。
