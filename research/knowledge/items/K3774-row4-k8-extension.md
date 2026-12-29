---
id: K3774
title: "Row_4 (c=4) マスター分類定理の k≤8 拡張 (全称証明): K3771 の族法則は第二階層 Λ 表の追加だけで k=7,8 までそのまま成立する。j=7 core は Λ₂=−23 (2なし) / −21 (2あり・3は無関係)、j=8 core は Λ₂=−33 (w=0,th=0) / −31 (w=0,th≥1・3が2の代替を開始) / −29 (w=1) / −27 (w≥2) (w=#2s, th=#3s)。k=7,8 センサス s≤40 (40,597 組成) で OTHER 形式ゼロ・P 帯 Λ は (k,j,o,w,th) グループ毎に単一値。K3771 の 3 つの k=7 BAD 組成が Λ₂=−23 で全て解消し、0910z ストレス範囲 s∈[31,36] (K3773 の k≥8 ミスマッチ境界を含む) で law==engine 0 bad。クロージャ帰納 310,596 ステップ 0 失敗 + law==engine s≤36 全数 20,800 組成 0 bad"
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
  - Row_4 k<=8 extension
  - second-order Lambda table
  - 2-poverty band law
relations:
  - type: extends
    target: K3771
    note: スコープ k≤6 から k≤8 へ拡張。法則形式・証明枠組み (closure 辞書式帰納) は完全不変で、追加は j=7,8 の Λ₂ 表のみ。K3771 の「j≥7 次課題」を k≤8 分だけ解決
  - type: extends
    target: K3773
    note: UB 帯法則の k≥7 ミスマッチ構造 (1s/2s 不足境界 43 件) のうち k=7,8 分が Λ₂ 表 (3-substitution を含む) で完全記述される。k≥9 は予想のまま
  - type: related
    target: K3772
    note: センサス・ベースの観察「k≥4 に SPEC なし」が k=7,8 でも s≤40 で維持 (OTHER 形式 0)
artifacts:
  - path: research/experiments/row4-master-1020z-20261229/NOTES-k78.md
    role: notes
    note: 拡張の全文 (Λ₂ 表・マイニング手法・証明・j=9 境界)
  - path: research/experiments/row4-master-1020z-20261229/law48.py
    role: law
    note: k≤8 法則 (k≤6 は law4 に委譲・同一値)
  - path: research/experiments/row4-master-1020z-20261229/closure48.py
    role: verifier
    note: law48 用 mex クロージャ検証器
  - path: research/experiments/row4-master-1020z-20261229/mine_k78.py
    role: census
    note: k=7,8 センサス s≤40・グループ表生成・OTHER 検出
  - path: research/experiments/row4-master-1020z-20261229/verify48_engine.py
    role: verifier
    note: law48==engine 全数 s∈[7,36] (ストレス範囲含む)、0 bad
  - path: research/experiments/row4-master-1020z-20261229/run48_suite.py
    role: verifier
    note: RUN1 s≤36 全数 20,800 / RUN2 均衡ファミリー 74,526 / RUN3 fuzz 3,000、0 fail
  - path: research/experiments/row4-master-1020z-20261229/run48_nearmax.py
    role: verifier
    note: 近接最大掃引 {M−1,M}∪{1..5}: k=7 75,516 / k=8 136,554、0 fail
  - path: research/experiments/row4-master-1020z-20261229/output/verify_k78.txt
    role: output
  - path: research/experiments/row4-master-1020z-20261229/MANIFEST-sha256
    role: manifest
experiment: research/experiments/row4-master-1020z-20261229/
---

# K3774: Row_4 マスター分類定理の k≤8 拡張 (全称証明)

**スコープ**: pinned engine model 447f639d セマンティクス内。
**ピル数 k≤8 の全組成** (任意ピルサイズ)。記法は K3771 と同一
(B=s+k−1、σ=s mod 2、t=2n−B、core=2以上のピル、j=len(core)、o=1の個数)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定理 (全称、k≤8)

K3771 の法則 (k≤3 形式則・例外・all-ones AS・all-2s core j≥5 AS・
族則 τ=Λ(core)−4o−t、τ≥0→P(τ)・τ<0→AS) が **k≤8 までそのまま成立**する。
ただし Λ は j≥7 で第二階層表に置き換わる (w=#2s、th=#3s、core 内):

- j≤6: K3771 の generic/例外表のまま
- **j=7**: Λ₂ = −23 (w=0) / −21 (w≥1)。**th は無関係**
- **j=8**: Λ₂ = −33 (w=0,th=0) / −31 (w=0,th≥1) / −29 (w=1) / −27 (w≥2)

読み方: generic chain 21−6j (j=7: −21、j=8: −27) から、core の
「2 貧困」1 単位につき帯が 2 だけ深部へ下がる。**3 による 2 代替は
j=8 から発生する** (w=0,th≥1 は w=0,th=0 より 2 だけ浅い) が、j=7 では
th=1..4 すべて −23 で代替しない。この構造が K3773 のストレス
ミスマッチ (43 件、すべて k≥8 の 1s/2s 不足境界) の正体であり、
Λ₂ 表はその k=7,8 分を完全に被覆する (law==engine で 0 bad)。

## 証明構造

K3771 と完全に同一枠組み (NOTES-k78.md §2):

1. (s,y) 辞書式強帰納。子の形式は law48 (k≤8) から取り、mex クロージャ
   を全しきい値窓で機械検証。k≤6 子は K3771 で証明済みの law4 と同一値。
2. base cell (z=0) は定義値、tail lemma 不変 (全形式が σ-tail)。
3. カバレッジ: s≤36 全数 (全例外・境界クラス) + 均衡ファミリー
   (M 1..60、τ≤334、例: (M^8) は τ=6M−26) + 近接最大掃引
   ({M−1,M}∪{1..5}、M 6..60・generic core は j と (2,3) 計数のみで
   closure が決まるので近接最大 1 値で全存在パターンを実現) + fuzz。
   K3771 と同じ残差ギャップ (分類の完全性は議論+機械安定化、形式化未実施)。

## 検証 (環境リセット後の再実行で全数値がプリセット値と同一・output 参照)

- **センサス**: k∈{7,8} s≤40 全 40,597 組成、**OTHER 形式 0**
  (AS と P(τ) のみ)、P 帯 Λ は全 (k,j,o,w,th) グループで単一値
- **law48==engine**: k∈{7,8} s∈[7,36] 全数 20,800 組成 0 bad
  (0910z ストレス範囲 s∈[31,36] の 14,121 組成を含む)
- **クロージャ (帰納ステップ) 310,596 組成 0 失敗**:
  s≤36 全数 20,800 / 均衡ファミリー 74,526 / 近接最大 75,516+136,554 /
  fuzz 3,000 (seed 20261229)
- K3771 の BAD 3 組成の解消: (3^7)→AS (τ=−2)、(4,4,3^5)→AS (τ=−2)、
  (4^4,3^3)→P(0) (engine と一致・旧 chain 予測 P(2) が誤りだった)

## 限界・未解決

- **j=9 (k≥9) は未解決**: no-2s プローブ ((5^9),(4^9),(3^9),(6,5^9),
  (5,3^9)) は全て AS で、Λ₂ の j=9 値は未特定 (代替階層が 2 と 3 の
  両方で飽和するさらに豊かなパラメータが必要か・K3773 の不足階層構造
  との統合が次課題)
- 形式化 (Lean 等) は未実施 (K3771 と同じ残差)
- Row_5 (c=5) 以降は管轄外

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS
判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可・
scheduled task)。
