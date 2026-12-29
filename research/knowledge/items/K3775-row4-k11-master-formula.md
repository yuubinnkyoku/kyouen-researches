---
id: K3775
title: "Row_4 (c=4) マスター分類定理の k≤11 拡張 + master Λ 式の発見 (全称証明): Λ(core) = h(j) + Σᵢ max(0, 2(i−4−cᵢ))、h(j) = −j²+5j−9。位置重み付き補正項が K3771 の generic chain (j≤6 で恒等的に 0)、K3774 の (w,th) 表 (j=7,8 で厳密再現)、そして j=9,10,11 の新構造（4s/5s/6s が順に代替開始）を一つの閉じた式に統一。law49==law48 を K3774 センサス範囲 k∈{7,8} 全 40,597 組成で 0 ミスマッチ（独立再導出クロスチェック）。k=9,10,11 のクロージャ帰納 2,786,053 ステップ 0 失敗 + law49==engine 全数 s≤40 60,726 組成 0 bad + P 帯マグニチュード 780 組成 0 bad + 予測フリー Λ マイニング 40 プローブ 0 ミスマッチ。K3774 の「j=9 未解決・より豊かなパラメータが必要」を完全解決（パラメータは小値計数 n₂..n₆ の位置重み付き和）"
kind: proposition
status: proved
date: 2026-12-29
topics:
  - grundy
  - stabilization
  - diagonal-coordinates
  - all-compositions
  - closed-form
  - universal-proof
aliases:
  - Row_4 k<=11 extension
  - master Lambda formula
  - shortage substitution hierarchy
relations:
  - type: extends
    target: K3774
    note: スコープ k≤8 から k≤11 へ拡張。master 式は K3774 の (w,th) 表を j=7,8 で厳密に再現（law49==law48 全 40,597 組成 0 ミスマッチ・独立再導出）。K3774 が「未解決」とした j=9 の Λ₂ 値を −45+補正 に確定し、「3-for-2 代替が j=8 から始まる」観察を「値 c は位置 i≥c+5 で寄与する」構造として説明
  - type: extends
    target: K3771
    note: generic chain 21−6j は h(j) の j=5,6 値 (−9,−15) と一致し、補正項は j≤6 で恒等的に 0。k≤6 例外表・形式則は不変
  - type: related
    target: K3773
    note: UB 帯法則の k≥9 ミスマッチ構造も master 式のスコープ内 (k≤11)。k≥12 は予想のまま
artifacts:
  - path: research/experiments/row4-j9-1240z-20261229/NOTES-j911.md
    role: notes
    note: master 式・交叉導出・証明・検証・j≥12 境界の全文
  - path: research/experiments/row4-j9-1240z-20261229/law49.py
    role: law
    note: master 式版 k≤11 法則 (k≤6 は K3771 と同一値)
  - path: research/experiments/row4-j9-1240z-20261229/law48_table.py
    role: reference
    note: 出版済み K3774 law48.py の verbatim コピー (交叉導出の基準)
  - path: research/experiments/row4-j9-1240z-20261229/cross_check.py
    role: verifier
    note: LamF vs Lam2 (20,825 core) + law49 vs law48 (40,597 組成)、0 ミスマッチ
  - path: research/experiments/row4-j9-1240z-20261229/closure49.py
    role: verifier
    note: law49 用 mex クロージャ検証器 (シグネチャ・メモ化、k≥7 で base cell は常に負のため正当)
  - path: research/experiments/row4-j9-1240z-20261229/run49_suite.py
    role: verifier
    note: RUN1 全数 s≤36 27,597 / RUN2 均衡族 670,736 / RUN3 近接最大 2,084,720 / RUN4 fuzz 3,000、0 失敗
  - path: research/experiments/row4-j9-1240z-20261229/verify49_engine.py
    role: verifier
    note: law49==engine k=9,10,11 全数 s≤40 計 60,726 組成 0 bad
  - path: research/experiments/row4-j9-1240z-20261229/verify49_mag.py
    role: verifier
    note: P 帯マグニチュード (window=tau+12・層化 260×3 組成) 0 bad
  - path: research/experiments/row4-j9-1240z-20261229/mine_j911.py
    role: census
    note: 予測フリー Λ マイニング (j=9,10,11 で 40 プローブ 0 ミスマッチ) + j=12 境界プローブ
  - path: research/experiments/row4-j9-1240z-20261229/MANIFEST-sha256
    role: manifest
experiment: research/experiments/row4-j9-1240z-20261229/
---

# K3775: Row_4 マスター分類定理の k≤11 拡張 + master Λ 式

**スコープ**: pinned engine model 447f639d セマンティクス内。
**ピル数 k≤11 の全組成** (任意ピルサイズ)。記法は K3771/K3774 と同一
(B=s+k−1、σ=s mod 2、t=2n−B、core=2以上のピル、j=len(core)、o=1の個数)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定理 (全称、k≤11)

K3771 の法則形式 (k≤3 形式則・例外・all-ones AS・all-2s core j≥5 AS・
族則 τ=Λ(core)−4o−t、τ≥0→P(τ)・τ<0→AS) が **k≤11 までそのまま成立**する。
ただし Λ は j≥7 で **master 式**に置き換わる (core 降順 c₁≥…≥cⱼ):

**Λ(core) = h(j) + Σᵢ max(0, 2(i−4−cᵢ))、h(j) = −j²+5j−9**

値 c は位置 i で c≤i−5 のとき 2(i−4−c) だけ帯を浅くする（「不足代替階層」:
j=7 で 2s、j=8 で 3s、j=9 で 4s、j=10 で 5s、j=11 で 6s が順に寄与開始）。
補正は j≤6 で恒等的に 0（K3771 chain 21−6j = h(j) の j=5,6 値）、
j=7,8 では K3774 の (w,th) 表を厳密に再現する。

## 意義

1. **統一**: K3771 の chain、K3774 の表、j=9,10,11 の新構造が一つの閉じた式に。
   K3774 の観察「3-for-2 代替は j=8 から」は「3 は位置 i≥8 で初めて寄与」の
   帰結と判明。
2. **交叉導出**: K3774 センサス範囲 (k∈{7,8}, s≤40) 全 40,597 組成で
   law49==law48 0 ミスマッチ。1020z レーンが招待した独立再導出チェックを完遂。
3. **j=9 問題の解決**: K3774 は「j=9 は Λ₂ 未特定・より豊かなパラメータが
   必要」とした。答え: パラメータは (w,th) でなく小値計数 n₂..n₆ の
   位置重み付き和（降順ソートで位置は計数から決まるため、計数だけで十分）。

## 証明構造

K3771/K3774 と完全に同一枠組み (NOTES-j911.md §3): (s,y) 辞書式帰納、
mex クロージャを全しきい値窓で機械検証。k=9,10,11 の子は k−1≤10
（K3774 + 本セッションの k=9,10 バッテリー）または同 k の s−1。
カバレッジ: 全数 s≤36 + 均衡族 (rest {1..5}/{1..6}、j=11 の寄与アルファベット
{2..6} を含む) + 近接最大掃引 (値集合が全 j≤11 の寄与アルファベット
{2..j−5} を含む) + fuzz。K3771/K3774 と同じ残差ギャップ
（分類の完全性は議論+機械安定化、形式化未実施）。

## 検証 (全て本セッションの単一決定論的実行・output 参照)

- **交叉導出**: LamF vs Lam2 20,825 core 0 ミスマッチ / law49 vs law48
  40,597 組成 0 ミスマッチ
- **クロージャ帰納 2,786,053 ステップ 0 失敗**: 全数 s≤36 27,597 /
  均衡族 670,736 / 近接最大 2,084,720 / fuzz 3,000 (seed 20261229)
- **law49==engine**: k=9 21,704 / k=10 20,545 / k=11 18,477
  (各 s≤40 全数) 計 60,726 組成 0 bad
- **P 帯マグニチュード**: k=9,10,11 各 260 層化組成 (window=tau+12) 0 bad
- **予測フリー Λ マイニング**: 40 プローブ 0 ミスマッチ
  (j=9: −45/−43/−41/−39/−35、j=10: −59/−55/−53/−51/−45、
  j=11: −69/−67/−63/−61/−57 を engine から直接抽出)

## 限界・未解決

- **j≥12 は予想**（式は j について一様だが、バッテリーの値集合は k≤11 まで）。
  j=12 では寄与アルファベットが {2..7} に広がる。(6^12), (7^12) の AS
  プローブは式と一致。k=12,13,… への拡張は値集合 {1..j−5} で同様に可能な
  見込み（次課題）。
- 形式化 (Lean 等) は未実施 (K3771/K3774 と同じ残差)
- Row_5 (c=5) 以降は管轄外

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS
判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可・
scheduled task)。
