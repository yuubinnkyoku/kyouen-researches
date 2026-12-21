# 2026-11-29 高速レーン宣言: AG(2,16)/AG(2,32) の u=1 完全 cap 存在 (K1424 予想C1 の反例) (K1425 仮)

- publish-then-execute。HEAD pin: 0dfd47f9 (main、宣言直前再取得)。
- 主題: (1) 極大 cap ⟺ 完全 cap の同値 (初等証明)。(2) ランダムgreedy極大化で
  AG(2,16) に u=1 の完全 cap (サイズ10) が存在、AG(2,32) にも (サイズ16)。
  (3) 帰結: K1424 予想C1 (AG(2,2^h) 完全 cap ⟹ u∈{0,2}) は反例あり (h=4,5)。
  (4) 新予想C1' (u≤2) は OPEN として登録。(5) [HEURISTIC] greedy統計
  q16 20,000 restarts u-hist {0:18651, 1:515, 2:834}・q32 4,000 restarts
  {0:3906, 1:94}・u≥3 ゼロ標本。較正: q16 最小完全サイズ9 (K1410)・
  サイズ16 全 u=2 (K1421/K1423偶数版)・サイズ18 全 u=0 (K1419) 再現。
- witness は seed 決定的抽出 (witnesses_u1.json・3件) で、別構造の独立実装
  (全ペア secant 列挙) で cap・完全・u=1 を検証済み (3/3 PASS)。
- 開発バグ開示: 独立検証器の初版は水平 secant (dy=0) の slope 探索を抜いていた
  → 修正後に全 PASS。greedy 側に影響なし。
- 事前登録 sha256: PROOF.md e2d180c3…00f, README.md 43b17a34…222,
  extract_witness.py 6cf61c94…bb6, greedy_u.py 42943cb8…067,
  verify_witness_u1.py ff7127c3…e4d, out_greedy_u.json 3e5a07bb…834,
  verify_witness_u1.json 85ba5c8a…db9, witnesses_u1.json adebfd72…cb7。
- 非重複: K1424 (対応定理A/B・q4/q8 全数・C1 OPEN登録) の直接の継続で、
  C1 を反例で閉じる新規 K。奇数qレーンの主題 (conic sections) と非重複。
  K番号は仮番号 (K1424 は本レーンが本日使用済み)。
- 標準 11×11 空盤・各root は全時点 UNKNOWN・verdict 不消費。
