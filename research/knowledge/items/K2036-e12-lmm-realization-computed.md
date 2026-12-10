---
id: K2036
title: "e12 機械検証: 57 分岐 36,920 クラスの実現完全判定 — neither 上界 25,052→20,432、6 目標 exact census (0/4/0/0/0/4)、実現 1,060 類"
kind: computation
status: computed
topics: [geometry, verification]
aliases: [e12-lmm-realization]
relations:
  - {type: supports, target: K2035, note: Theorem B の較正 (S7a 両方向 6,480 ペア) と全分岐適用 (36,920 クラス・live gap 違反 0・j2t-principal 0)}
  - {type: verifies, target: K2031, note: e11 の boundD3/D2/live 列挙を 57 判定分岐で完全再現 (boundD3 照合・D2 照合全一致)}
  - {type: supports, target: K2030, note: neither-orbit 上界 (類レベル) を 25,052 から 20,432 に精密化}
  - {type: related, target: K2029, note: e10 realizedHardFpp 列 (pos(89,17) の 2 類) が neither 実現類と完全一致することを確認}
artifacts:
  - {path: research/experiments/e12-lmm-realization-20261210/scripts/e12_lmm_realization.js, role: verifier, note: 2 実行 byte-identical, E11_TOTAL_BAD=0, E12_TOTAL_BAD=0}
  - {path: research/experiments/e12-lmm-realization-20261210/output/run1/e12.log, role: data, note: 完全ログ}
  - {path: research/experiments/e12-lmm-realization-20261210/output/run2/e12.log, role: data, note: 再実行 (byte-identical)}
  - {path: research/experiments/e12-lmm-realization-20261210/MANIFEST-sha256.txt, role: manifest, note: 成果物・入力の sha256}
date: 2026-12-10
---

# e12 機械検証 (2026-12-10)

K2035 (Theorem B) の機械を pinned 95 分岐 universe に適用した有限計算。
入力 8 ファイルは sha256 ピン照合 (S0、e11 と同一)。決定論的・2 実行 byte-identical。

## 適用範囲

- 判定 57/95 分岐 (4Δ′<2^53 の全候補、目標 6 分岐を含む)、
  out-of-scope (4Δ′≥2^53) 38 分岐は従来 boundD3 のまま、cycle-cap 失敗 0。
- クラス 36,920 全件の principal 判定が完了 (簡約 cap 到達 0、
  最大 principal cycle 1,273,422 = pos(12385,109) まで歩行)。

## 較正 (S7a)

- 合成 81 非平方 Δ′∈[2,90] × N=±1..±40: 6,480 ペア、5,372 z-class、
  principal 判定 1,901。
- brute 実現 (|γ|≤6,000) 1,889 z は**全て principal 判定** (偽陰性 0)。
- principal 判定 1,901 は**全て構成検証 PASS** (方程式・gcd・合同・aL|gα)
  (偽陽性 0)。M=1 (負 Pell) 162 ペア (N=−1 は 81 中 19 件可解) も同格。

## exact census (57 分岐)

- live 12,972 / **principal-live (実現) 1,060** / unrealized-live 11,912。
- 実現の内訳: **main=301, flip=301, both=46, neither=412** (和 1,060)。
- 6 目標分岐の exact neither census:
  **neg(949,493)=0, neg(377,197)=4, neg(3809,3137)=0, pos(89,17)=4,
  neg(5317,2965)=0, neg(1097,593)=0**。
  4 分岐は neither クラス自体が存在せず、**大域 neither 自由が確定**
  (window 外も含め当該分岐に neither 軌道は存在し得ない)。
- pos(89,17) の 4 neither 類のうち 2 類 (z=10225605, z=17405115) は e3 window
  点 (±55,±219) の到達類 = e10 realizedHardFpp 列と完全一致。
  neg(377,197) の 4 類は新規の neither 実現類。

## 上界の精密化

- neither-orbit 上界 (類レベル): **25,052 → 20,432**
  (57 判定分岐の exact 412 + 38 out-of-scope 分岐の boundD3 20,020)。
- 軌道レベルへの読み替えは K1975 系T5 (軌道↔類対応) による。

## 死亡補題の form レンズでの再検証

- **live ⟹ gap 合格: 違反 0/12,972** (K2035 (⟸) の閉じ)。
- j₂=t ⟹ ¬principal: **違反 0** (D₂ mod-4 定理、K2028 と整合)。
- DEAD-principal 580 類・nolock-principal 89 類 (Pell 可解だがゲーム障害)、
  ¬lockOK ∧ gapOK は 63 類 (pos(554,109)) で gap は死亡証明書でないことを確認。
- 構成的検証 (W=V_j·X から (α,γ) を構成): 536 件、57 分岐全てで
  方程式・gcd・合同・aL|gα 全 PASS。

## 点検証 (実データ)

- window 260 点 (57 分岐上の e3 412 点のうち) + census 代表 57 点:
  **全て principal、census 類型完全一致**
  (trichotomy K2012 系I / K2022 系L/M/N の実データ検証)。
  例: pos(89,17) rep 点 (225492,−897804) は cat=both (予想通り)、
  neither 点 (±55,±219) は cat=neither ∧ principal。

## 実装ノート (方法論的発見)

ρ 単独の不定形式簡約は ac>0 (b²>4ac) 領域で停滞する (|a|,|c| が不動、
b が 1 ステップ ~s/2 ずつ crawl、|a|~10¹¹ で 30 万ステップ超)。
修正: ac>0 で T_k (k=round(−b/(2a))) → S を施すと |c′|≤max(|a|/4, D/(4|a|))
で幾何縮小し |a|≤s で ac<0 に反転、以後 ρ は reduced cycle に到達。
全 36,920 クラスが簡約完了。旧実装の crawl で未判定だった 165 クラス・
10 window 点が全て解決し、うち 11 クラスが live-principal (main)、
2 クラスが DEAD-principal と確定した。

## 限界

- 38 out-of-scope 分岐は boundD3 のまま (BigInt 簡約への拡張は今後課題)。
- exact census は類レベルの厳密値。check.py/build.py 未実行
  (repo checkout なし環境、慣例開示)。
- 11×11 空盤は UNKNOWN・verdicts 不消費。
