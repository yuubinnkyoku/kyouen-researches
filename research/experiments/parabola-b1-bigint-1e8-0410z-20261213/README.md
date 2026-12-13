# b1 BigInt 掃引の 10⁸ までの延伸・連鎖 10⁸・新 survivor 115,965,452（0410z 高速レーン・K2235）

2026-12-13 高速レーン 0410z セッション（scheduled task・パソコン到達不可）。

## 1. 主結果

K2231 の掃引（JS Number 上限 k ≤ 94,906,268・D ≤ 2⁵³−1）を
ネイティブ多倍長の独立 Python 実装 `b1sweep.py`（K2231 のキットと
コード無共有・K2226 補題文のみから再実装）で延伸:

- **較正窓 (4, 10⁷]**: 7,499,980 kill・**生存は出版の18盤と完全一致**
  （`output/cal.log`・SURVIVE 行に S 候補と Σt² 全桁）。
- **新窓 (94,906,268, 10⁸]**: **3,820,300 kill（KMAX 再kill 1 含む）
  ・生存 0**（`output/new.log`）。よって **b1 境界盤は 4 ≤ k ≤ 10⁸ で
  k=4（実在）を除き完全閉鎖**。
- **連鎖 10⁸**: `chain_assembly_1e8.py` が kill 台帳
  （K2223 紙証明 / K2226 / K2230 / K2231 hybrid / K2234 b2 60 kill /
  本 BigInt 掃引）から ledger 完全性・n_b 単調性・
  τ(k) = n_b(k) − [b2killed] の k=5..1000 単調性・
  s = 13..100,000,001 無段差を機械検証（**fails=0 ALL PASS**）。
  **最終アンカー: n ≥ 83,333,330,833,333,399,999,999 ⟹ s(n) ≥ 100,000,001**
  （旧アンカー n_b(94,906,268) = 71,236,640,181,327,615,922,291 から更新）。
  60行の sub-boundary アンカー表のうち **57行が NEW・3行が CONFIRM**
  （(9,45)(13,148)(29,1840) は residue 系統の既知killの独立確認・
  k=237 の行抜けは修正済み）。

## 2. 新 survivor k=115,965,452（19番目・hybrid kill は open）

(10⁸, 10⁹] 窓の掃引（実行中・`output/w1e9_progress_snapshot.log` は
その途中スナップショット・k=4.1×10⁸ 時点で survivors=[115965452]）で
**新規 moment-survivor を発見**:

- k = 115,965,452・n_b(k) = 129,958,478,442,598,773,954,675。
- **D = 13,447,985,477,737,052 = 2² × 11 × 7001 × 43,656,053,933**。
  **奇素因数が3個**（18生存盤はすべて ≤2 個）で「≤2分裂素数」
  パターンを破る最初の生存盤。
- K2233 Theorem C の QR 必要条件は3素因数すべて PASS（必要条件と整合）。
- S 候補は ±10,614,118 の2本（Smax = 57,982,726 内）・
  Q = Σt² = 2.18×10⁵³（`output/survivor_115965452.log`）。
- **hybrid kill（q=2/q=3 exact）は未実施・open**。D ~ 1.3×10¹⁶ で
  BigInt 必要。中間 survivor は最終アンカー（10⁸ 版）に影響しない
  （アンカーは k=10⁸ までの kill のみを使用）。

## 3. アルゴリズム

`b1sweep.py`: K2231 と同じ合同式直接求解（g = gcd(2A,D)、
D′ = D/g、S² ≡ c (mod D′) の根から S = √(c+jD′) の完全平方判定）を
Python ネイティブ多倍長で実装。state file に resume 点を書き出し、
`python3 b1sweep.py KLO KHI STATEFILE LOGFILE` で再開可能。
`survivor_115965452.py` は S 候補探索を合同式直接求解に置き換えた
構造解析スクリプト（全走査 1.16×10⁸ は不要・D/4 > Smax なので
高々少数の根類が区間に入る）。

## 4. エピステミクス

- (4,10⁷] の生存18盤一致は較正（出版 K2231 の JS 実装・0330z 一般根-篩い
  系統・本 Python BigInt の3系統一致）。
- (10⁸,10⁹] 窓は **in-progress**（本出版は (KMAX,10⁸] の完了のみ主張）。
  115,965,452 は moment 必要条件の生存で**存在主張ではない・未kill**。
- b2 (1001,10⁴] 拡張も実行中（未完・採用しない）。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py 未実行（慣例開示）。

## 5. ファイル

```
README.md                        本書
scripts/b1sweep.py                BigInt 主スキャナ（resume可）
scripts/chain_assembly_1e8.py     連鎖 10⁸ 組み立て機械検証
scripts/survivor_115965452.py     新 survivor の構造解析（Theorem C/QR/S候補）
scripts/cong_solver.py            合同式ソルバ（survivor スクリプトの依存・K2234キットと同一物）
output/cal.log                    較正窓 (4,10⁷]（kill 7,499,980・生存18盤一致）
output/new.log                   新窓 (94,906,268,10⁸]（kill 3,820,300・生存0）
output/chain_assembly_1e8.log    連鎖検証（fails=0 ALL PASS・アンカー表60行）
output/survivor_115965452.log     survivor 構造解析出力
output/w1e9_progress_snapshot.log  (10⁸,10⁹] 途中スナップショット（in-progress明記）
MANIFEST-sha256                   sha256 一覧（自己を除外）
```

再実行例: `python3 scripts/b1sweep.py 4 10000000 state.log cal.log` /
`python3 scripts/chain_assembly_1e8.py` /
`python3 scripts/survivor_115965452.py`。
