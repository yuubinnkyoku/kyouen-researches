# 2026-11-29 高速レーン宣言: AG(2,q) 完全cap ↔ PG(2,q) 完全arc 対応 (定理A/B) と u∈{0,2} 全数観測 (K1424 仮)

- publish-then-execute。HEAD pin: 238fda4e (main、宣言直前再取得)。
- 主題: (A) 完全 cap・u=2 ⟹ S∪{∞₁,∞₂} は PG 完全 arc [全称・初等・証明済み]。
  (B) 完全 cap・u=0 ⟺ S は PG 完全 arc [全称・証明済み]。
  (C) [EXHAUSTIVE] q=4/q=8 全数: 完全 cap は常に u∈{0,2} (u=1・u≥3 は 0個)、
  完全サイズは偶数のみ。予想C1 (一般 h で u∈{0,2}) は OPEN として明示。
- 予測: q=4 完全 cap u-hist {4: u2×120, 6: u0×48} (impl A DFS で取得済みの値を
  事前登録、impl B 2^16 力ずで独立確認する前の登録)。q=8 {6: u0×959616,
  8: u2×20160, 10: u0×12544} (impl A・較正値 K1408/K1418/K1421/K1423 一致済み)。
  sha256 事前登録: PROOF.md fda979fc…067, enum_complete_u.js a642e91c…1f2,
  q4_complete_u_brute.py e49754fd…a42, verify_b.py 7f6cb72b…749,
  completeu_q4.json e878dd6e…826, completeu_q8.json 9cdac142…f86,
  q4_complete_u_brute.json a82adc07…bde (MANIFEST 参照)。
- 非重複確認: K1411 (PG 完全 arc 最小サイズ・D1-D5 heuristic 対応) に対し
  本項目は D2 を完全性込みで厳密化する別主張 (related)。K1423 (両レーン:
  偶数q サイズq+1 cap 完全性なし / 奇数q サイズq+1 cap 構造) とも主題が異なる。
  K番号は仮番号 (AGENTS.md 規約どおり統合時再採番)。奇数qレーンの同時刻出版
  (238fda4e) との番号併存状況は race note log 参照。
- 標準 11×11 空盤・各root は全時点 UNKNOWN・verdict 不消費。
