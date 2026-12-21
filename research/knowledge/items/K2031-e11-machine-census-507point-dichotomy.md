---
id: K2031
title: e11 機械検証: Δ3=13,190・e10 センサス完全再現・507 点レベルの実現/hardFpp 完全分離
kind: computation
status: computed
topics: [geometry, verification]
aliases: [e11-census]
relations:
  - {type: supports, target: K2030, note: Δ3 列挙・積構造 60/60・507 点でロック違反 0・DEAD2 補題違反 0}
  - {type: verifies, target: K2029, note: e10 S8 6 列 (bound/DEAD/MIXED/hardF/hardFprime/hardFpp) 95/95・S14 44 分岐・realizedHardFpp 95/95 を独立再実装で再現}
  - {type: verifies, target: K2028, note: 命題C の S_p 閉形式を全 95 分岐で再検証、DEAD2 (j2=t) を実現点側 503 点で 0 違反}
  - {type: related, target: K2012, note: window 実現点の hardFpp 回避は 2 単位 soft-forcing (実現点は j2=t-1 ちょうど) と整合}
artifacts:
  - {path: research/experiments/e11-corelock-realization-20261210/scripts/e11_corelock.js, role: verifier, note: 独立再実装 (S0-S6)。2 実行 byte-identical, E11_TOTAL_BAD=0}
  - {path: research/experiments/e11-corelock-realization-20261210/output/run1/e11.log, role: data, note: 完全ログ}
  - {path: research/experiments/e11-corelock-realization-20261210/output/run2/e11.log, role: data, note: 再実行 (byte-identical)}
  - {path: research/experiments/e11-corelock-realization-20261210/MANIFEST-sha256.txt, role: manifest, note: 成果物・入力の sha256}
date: 2026-12-10
---

# e11 機械検証 (2026-12-10)

K2030 のコアロック補題を pinned 95 分岐 universe で機械適用し、
e10 (K2029) のセンサスを独立再実装で完全再現した有限計算。
入力 8 ファイルは sha256 ピン照合 (S0)。決定論的・2 実行 byte-identical。

## 再現結果 (e10 との一致)

- S8 6 列 (bound/DEAD/MIXED/hardF/hardFprime/hardFpp): **95/95 分岐全一致**。
  総クラス 117,170 / hardFpp 39,390 / DEAD2 (j₂=t 全 type) 6,054
  (hardFpp 内 1,458) / S14 の 44 分岐 Δ・bound も全一致。
- realizedHardFpp 列: **95/95 一意再現**。意味が確定した: この列は
  **hardFpp クラスのうち window neither 点で到達が確認されたもの**
  (pos(89,17) の 2 クラス)。pos(89,17) の 4 census 点 (cls=both) は
  hardFpp ではなく、4 neither 点 (±55,±219) がちょうど 2 個の
  hardFpp クラスに落ちる。
- 命題C の S_p 閉形式 (2単位 4t+1, 奇単位 2k+1, 3単位 6k+4, コア Σℓ^i):
  全 95 分岐で閉形式=列挙一致。

## DEAD3 (K2030) の機械適用

- heavy コア 20 分岐、Δ₃ 総計 **13,190** (hardFpp のうち ロック違反)。
  積構造 Δ₃=hardFpp×(1−∏s_p/S_p) は type 別 60/60 セルで一致。
- neither-orbit 上界 (per-branch 正確和): **25,052** (37,932 から)。
  live クラス 45,692 (73,142 から)。

## 507 点レベル検証 (412 e3 window 点 + 95 census 代表点)

各点で (g,z) を再構成し類モデルの成分に照合:

- z²≡Δ′ (mod M): 412/412。成分 (j_p, z_p) は全点で列挙解に一致。
- **コアロック違反 0/507** (heavy 分岐の実現点はすべて j=0 ∧ z≡0 (mod p^vAL))。
- **DEAD2 補題違反 0/503** (実現点側; j₂=t の点は存在しない)。
- **neither ⟹ MIXED ∧ hardFpp: 4/4** (e10 上界の前提の点検証)。
- **実現点 (main/flip/both/census) の hardF/hardFprime/hardFpp: 0/503**。
  内訳: main PURE=132 MIXED=48, flip PURE=132 MIXED=48, both PURE=48,
  census 代表 PURE=71 MIXED=24。MIXED 実現点は 2 単位 soft 成分を持ち
  cap-hard 両側にはならない (K2012/K2022 の soft-forcing と整合)。
  both ⟹ PURE は 48/48。
- window 内で実現 ↔ hardFpp は**完全分離** (確証 realized hardFpp 類 0)。
  ただしこれは window 507 点の観察であり、hardFpp⟹neither の全称主張では
  ない (実現判定の完全決定は LMM/PQa による次段階)。

## 限界

- pinned 95 分岐 universe 上の有限計算。実現 main/flip/both/neither の
  判定は e3 の window データの再利用であり、全クラスへの拡張ではない。
- check.py/build.py 未実行 (repo checkout なし環境、慣例開示)。
