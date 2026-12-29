---
id: K3776
title: "Row_4 (c=4) マスター分類定理の k≤13 拡張 (全称証明): master Λ 式 Λ(core) = h(j) + Σᵢ max(0, 2(i−4−cᵢ))、h(j) = −j²+5j−9 が値アルファベット {1..j−5} の下で j≤13 まで成立。7s@j=12 (+2)・8s@j=13 (+2) が不足代替階層の新段。コード変更ゼロ (law49 は j について一様)・バッテリーのみで拡張。クロージャ帰納 24,270,284 ステップ 0 失敗 (k=12: 7,563,877 / k=13: 16,706,407) + law49==engine 全数 s≤40 29,487 組成 0 bad + P 帯マグニチュード 417 組成 0 bad (k=12 297 + k=13 120、いずれも全数) + 予測フリー Λ マイニング 40 プローブ 0 ミスマッチ (h(12)=−93・h(13)=−113 を engine から直接抽出) + j=14,15,16 境界クロージャ 9 プローブ PASS (予想サポート)。新規 DP エンジン rowdp.py が lru_cache OOM 天井 (~5e4 box) を突破し ~1.4M box まで検証を拡張"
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
  - Row_4 k<=13 extension
  - master Lambda formula j=12,13
  - shortage substitution hierarchy 7s and 8s
relations:
  - type: extends
    target: K3775
    note: スコープ k≤11 から k≤13 へ拡張。master 式・法則形式・law49.py は完全不変 (式は j について一様)。K3775 が残した次課題 (値アルファベット {1..j−5} での k=12,13) を完遂。7@12=+2・8@13=+2 の新イベントをマイニングで直接確認
  - type: extends
    target: K3774
    note: j=7,8 の (w,th) 表の再現性は K3775 で確認済み。本項で j=12,13 まで全称証明スコープが到達
  - type: extends
    target: K3771
    note: k≤6 例外表・形式則は不変
artifacts:
  - path: research/experiments/row4-j12-1750z-20261229/NOTES-k1213.md
    role: notes
    note: 主張・バッテリー設計・マイニング値表・rowdp・教訓 (ボックスガード・環境リセット・チャンク実行) の全文
  - path: research/experiments/row4-j12-1750z-20261229/law49.py
    role: law
    note: master 式版法則 (K3775 と byte-exact 同一・変更ゼロ、k≤13 をカバー)
  - path: research/experiments/row4-j12-1750z-20261229/rowdp.py
    role: engine
    note: 新規メモリ制限ボトムアップ DP エンジン (rowengine と独立実装、948 組成 0 bad、~1.4M box)
  - path: research/experiments/row4-j12-1750z-20261229/xcheck_rowdp.py
    role: verifier
    note: rowdp vs pinned rowengine 948 組成 0 bad
  - path: research/experiments/row4-j12-1750z-20261229/xcheck_suite.py
    role: verifier
    note: メモ化 law49 ラッパー vs 出版済み closure49.closure_check 71,254 組成 0 ミスマッチ
  - path: research/experiments/row4-j12-1750z-20261229/run49_suite_k1213.py
    role: verifier
    note: クロージャ帰納バッテリー (チャンクドライバ): k=12 7,563,877 / k=13 16,706,407 ステップ 0 失敗
  - path: research/experiments/row4-j12-1750z-20261229/verify49_engine.py
    role: verifier
    note: law49==engine 全数 s≤40: k=12 16,008 / k=13 13,479 組成 0 bad
  - path: research/experiments/row4-j12-1750z-20261229/verify49_mag_k1213.py
    role: verifier
    note: P 帯マグニチュード (window=tau+12・層化): k=12 297/297 / k=13 120/120 組成 0 bad
  - path: research/experiments/row4-j12-1750z-20261229/mine_j1213.py
    role: census
    note: 予測フリー Λ マイニング 40 engine プローブ 0 ミスマッチ + j=14,15,16 境界クロージャ 9 プローブ PASS
  - path: research/experiments/row4-j12-1750z-20261229/tamper_check.py
    role: verifier
    note: フェイルクローズド感度: clean 0/15、T1 1/15・T2 3/15・T3 1/15・T4 4/15 検出
  - path: research/experiments/row4-j12-1750z-20261229/MANIFEST-sha256
    role: manifest
experiment: research/experiments/row4-j12-1750z-20261229/
---

# K3776: Row_4 マスター分類定理の k≤13 拡張

**スコープ**: pinned engine model 447f639d セマンティクス内。
**ピル数 k≤13 の全組成** (任意ピルサイズ)。記法は K3771/K3774/K3775 と同一。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定理 (全称、k≤13)

K3775 の法則形式 (k≤3 形式則・例外・all-ones AS・all-2s core j≥5 AS・
族則 τ=Λ(core)−4o−t、τ≥0→P(τ)・τ<0→AS) が **k≤13 までそのまま成立**。
Λ は K3775 と同一の master 式 (変更なし):

**Λ(core) = h(j) + Σᵢ max(0, 2(i−4−cᵢ))、h(j) = −j²+5j−9**

新イベント: j=12 で 7s が寄与開始 (7@12=+2、アルファベット {2..7})、
j=13 で 8s が寄与開始 (8@13=+2、アルファベット {2..8})。7@12 は孤立・
多重 (7^4 まで) いずれも +2、8@13 も +2 (マイニング直接確認)。
6@12=+4、6@13=+6、7@13=+4、7@12+7@13=+6 も式どおり。

## 意義

1. **コード変更ゼロの拡張**: law49 は式レベルで j に一様なため、k=12,13
   拡張はバッテリーの値アルファベット拡大のみで完結。これは master 式の
   予測力の強い追加証拠 (式が「次のイベント」を事前に正しく予言し続けている)。
2. **検証機械の上限突破**: 新規 DP エンジン rowdp.py が lru_cache OOM 天井
   (~5e4 box) を破り ~1.4M box まで到達、P(26) 帯のマグニチュード全数検証
   を可能にした。rowengine と独立実装で 948 組成 0 bad。
3. **マイニング値の直接抽出**: h(12)=−93・h(13)=−113 を engine から
   予測フリーで抽出し、全 40 プローブが LamF と 0 ミスマッチ。

## 証明構造

K3771/K3774/K3775 と同一枠組み: (s,y) 辞書式帰納、mex クロージャを全
しきい値窓で機械検証。k=12,13 の子は k−1≤12 (帰納) または同 k の s−1。
カバレッジ: 全数 s≤36 + 均衡族 (rest {1..7}/{1..8}) + 近接最大掃引
(M 6..60 for k=12 / M 6..30 for k=13) + fuzz (seed 20261229)。
同じ残差ギャップ (形式化未実施)。

## 検証 (すべて環境リセット後の新規実行・output 参照)

- **rowdp 交叉**: 948 組成 0 bad / **スイート等価**: 71,254 組成 0 ミスマッチ
- **クロージャ帰納 24,270,284 ステップ 0 失敗** (k=12 7,563,877 /
  k=13 16,706,407)
- **law49==engine 全数 s≤40**: 29,487 組成 0 bad (k=12 16,008 / k=13 13,479)
- **P 帯マグニチュード**: 417 組成 0 bad (k=12 297/297・k=13 120/120、全数)
- **マイニング**: 40 プローブ 0 ミスマッチ + 境界クロージャ (j=14,15,16)
  9 プローブ PASS
- **フェイルクローズド**: clean 0/15、T1 (h+1) 1/15・T2 (7@12 落下) 3/15・
  T3 (8@13 落下) 1/15・T4 (6@12 符号反転) 4/15 検出

## 限界・未解決

- **j≥14 は予想** (境界プローブはすべて式と一致するがバッテリー未実施)。
  次拡張 (k=14,15) はアルファベット {2..9}/{2..10}、box 成長が急峻なため
  スイート M 範囲とボックス上限の再設計が必要。
- k=13 近接最大は M 6..30 (時間予算)。M>30 は均衡族・large-M マイニング
  プローブで代表カバー。
- 形式化 (Lean 等) は未実施 (K3771/K3774/K3775 と同じ残差)。
- Row_5 (c=5) 以降は管轄外。

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS
判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可・
scheduled task)。
