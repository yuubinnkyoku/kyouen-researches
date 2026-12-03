---
id: K1435
title: "AG(2,8) t=7..10 中間層ゼロ: 全 cap はただ一つの hyperoval に包含 + u(S)=|H∩ℓ∞| 構造相関 + cap サイズ別全数ヒストグラム [EXHAUSTIVE q=8]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[EXHAUSTIVE q=8 + 計数証明] AG(2,8) のサイズ t∈{7,8,9,10} の cap はすべてただ一つの hyperoval のアフィン部分に含まれる (中間層 = hyperoval 非包含 cap は t≥7 で存在しない)。全数 1,666,560 / 584,640 / 125,440 / 12,544 = 20,160·C(8,t)+12,544·C(10,t) (K1434 出版 hyperoval class 計数からの一意二項予測と厳密一致。包含一意性は |H₁∩H₂|≤6<7 (Bézout))。K1429 の t=6 分解 (中間層ゼロ) の t=7..10 拡張。"
- "[EXHAUSTIVE q=8] hyperoval アフィン部分の t-subset S (6≤t≤10) の未決定方向数は u(S)=|H∩ℓ∞|∈{0,2}: u=2 ⟺ アフィン8点 hyperoval (20,160 個)、u=0 ⟺ アフィン10点 (12,544 個)。全セルが二項恒等式で機械検証 (u2=C(8,t)×20,160・u0=C(10,t)×12,544 (+t=6 完全 6-arc 959,616))。t≥6 で u=1・u≥3 は全数ゼロ、サイズ 7 の完全 cap は存在しない、t=8 で完全⟺u=2 (K1421 系E の全数再確認)。"
- "[EXHAUSTIVE q=8] cap サイズ別全数 1..10 = 64 / 2,016 / 37,632 / 404,544 / 2,145,024 / 4,158,336 / 1,666,560 / 584,640 / 125,440 / 12,544 (総 9,136,800 = K1423 出版値)。サイズ 3..7 の階とサイズ 5 の u-hist {0:338,688, 1:677,376, 2:1,128,960} (u=1 初出現階) は本項目が新規。"
relations:
- type: generalizes
  target: K1429
  note: K1429 の q=8 t=6 分解 (conic+hyperoval+完全6-arc・中間層ゼロ) を t=7..10 に拡張し「不完全 cap は全て hyperoval 包含」を q=8 全サイズで確定。
- type: depends_on
  target: K1434
  note: hyperoval class 計数 (アフィン8点 20,160・アフィン10点 12,544・nucleus 型一意性) を T1 の二項予測に使用。出版 census は sha256 pin fetch。
- type: uses
  target: K1423
  note: q=8 総 cap 数 9,136,800・完全分布 {6,8,10}・size8/9 u-hist を較正 pin として使用し全部一致。
- type: supports
  target: K1421
  note: 系E (サイズ q cap 完全⟺u=2⟺hyperoval secant-section) の q=8 全数再確認。
artifacts:
- path: research/experiments/ag2q-evenchar-q8-middle-layer-zero-t7-t10-20261129/PROOF.md
  role: proof
  note: T1 計数証明・T2 全セル表・census ヒストグラム・開示 2 件
- path: research/experiments/ag2q-evenchar-q8-middle-layer-zero-t7-t10-20261129/out/verify.json
  role: data
  note: 65 checks ALL=PASS
scope: q=8 の全数事実 + 計数による帰結証明に限定。一般偶数 q への拡張 (中間層ゼロ・u=|H∩ℓ∞| の一般証明) は未解決のまま (q≥16 は不正則 hyperoval 既知で本枠組みは適用外)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
evidence: '宣言 031bf0d5 (HEAD pin 1792f057・事前登録表つき) → kit 3b55367e (fetch-back 12/12 byte-exact) → 完了log。impl A (Node 2×32bit 増分 DFS) と impl C (Python 完全独立: 共線判定による線構築・単一 int mask・葉で u/完全性を非増分再計算) が全数一致。宣言偏差ゼロ。開発バグ 2 件 (到達性枝刈り・`0xffffffff` 恒偽比較) は宣言で事前開示・宣言前に修正。fresh_run.sh ~25s で全出力 byte 再現。'
---

# K1435: AG(2,8) 中間層ゼロ (t=7..10) と cap 全数ヒストグラム

## 主張

1. AG(2,8) のサイズ 7..10 の cap はすべてただ一つの hyperoval のアフィン部分に含まれる
   (中間層ゼロ)。計数証明: census 全数 = K1434 出版 class からの二項予測
   20,160·C(8,t)+12,544·C(10,t) と一致、包含一意性は |H₁∩H₂|≤6<7。
2. hyperoval 包含 t-set の u は全数で |H∩ℓ∞|∈{0,2} と一致 (t=6..10 の全セルで
   二項恒等式どおり)。t≥6 に u=1 は存在しない。完全 cap はサイズ 6 (u0)・8 (u2)・10 (u0) のみ。
3. cap サイズ別全数ヒストグラム (上 aliases)。総 9,136,800 は K1423 出版値と一致。

## 証明概要

T1: hyperoval-contained ⊆ caps かつ個数一致 (census vs K1434 class×二項・包含一意) ⟹ 族一致。
t=6 では完全 PG 6-arc (hyperoval 非包含) 959,616 が残る (K1429 分解と同一)。
T2 は census の (u,完全) joint 全セルが class 別二項式と一致することの機械確認。

## 限界

- 一般偶数 q への拡張は未解決 (q=8 全数は強い支持)。q≥16 は不正則 hyperoval があり適用外。
- サイズ 5 以下では u=1 が現れ (5-cap で 677,376 個)、hyperoval class 構造とは直交。
- K1434 限界欄の「AG(2,8) の全 t-cap 総数 (t≥7) は未列挙」は本項目で閉鎖。
