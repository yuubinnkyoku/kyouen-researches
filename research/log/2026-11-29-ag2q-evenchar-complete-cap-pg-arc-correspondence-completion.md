# 2026-11-29 高速レーン完了: K1424 AG(2,q) 完全cap↔PG(2,q)完全arc 対応 (定理A/B) と u∈{0,2} 全数観測

- 宣言: research/log/2026-11-29-ag2q-evenchar-complete-cap-pg-arc-correspondence-declaration.md
  (commit c5b58677・HEAD pin 238fda4e・fetch-back byte一致)
- race note: research/log/2026-11-29-k1423-numbering-race-note.md (同一 commit)
- キット: research/experiments/ag2q-evenchar-complete-cap-pg-arc-correspondence-20261129/
  (commit 6eb998ca・9 file・fetch-back 9/9 byte-exact)
- 知識項目 (仮番号): research/knowledge/items/K1424-ag2q-evenchar-complete-cap-pg-arc-correspondence.md

## 結果 (宣言予測との照合)

1. **定理A [PROVEN・全称・偶奇不問]**: 完全 cap・u=2 ⟹ S∪{∞₁,∞₂} は PG 完全 arc。
2. **定理B [PROVEN・全称]**: 完全 cap・u=0 ⟺ S は PG 完全 arc。
3. **系**: 完全 cap と PG 完全 arc の対応は u∈{0,2} の2経路に限る。K1411 D2 の厳密化。
4. **[EXHAUSTIVE]** q=4: 完全 cap {4: 120 (全 u=2), 6: 48 (全 u=0)}、
   q=8: {6: 959616 (u=0), 8: 20160 (u=2), 10: 12544 (u=0)}。
   u=1・u≥3 の完全 cap は q=4,8 ともゼロ。完全サイズ偶数のみ。宣言予測どおり。
   impl A (Node DFS) / impl B (q=4 2^16 力ず) 完全一致、較正値は K1408/K1418/K1421/K1423 一致。
5. **予想C1 [OPEN]**: AG(2,2^h) 完全 cap ⟹ u∈{0,2}。一般証明は次課題。
   整合性: q4 size6 / q8 size10 u=0 → PG hyperoval (K1419)、q8 size8 u=2 →
   定理A で hyperoval (K1421 系E と一致)。

## 次課題候補 (他レーンとの重複に注意して確認すること)

- 予想C1 の一般証明 (u=1 排除が本体) または反例探索 (q=16 ランダム/局所探索で
  u=1・u≥3 の完全 cap を探す)
- K1421 開放(ii) u=0 cap の構造、K1419 開放(b) secant-uniformity
- K番号: K1424 使用済み (仮)。次は main 最新で要確認。
