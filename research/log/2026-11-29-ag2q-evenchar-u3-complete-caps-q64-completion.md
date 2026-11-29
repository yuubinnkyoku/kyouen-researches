# 完了: AG(2,64) u=3 完全 cap — K1425 予想C1' 反例 (K1426)

- 宣言: research/log/2026-11-29-ag2q-evenchar-u-hist-q64-declaration.md (54fdd6d4, HEAD pin b31a0a3e)
- kit: research/experiments/ag2q-evenchar-u3-complete-caps-q64-20261129/ (cb7d7f9f, fetch-back 21/21 byte-exact)
- knowledge: K1426 (新規) + K1425 (C1' 反例更新)

## 結果

- **AG(2,64) に u=3 の完全 cap が存在する** (サイズ27/26/25 の3 witness、
  いずれも独立実装 (全ペア secant 列挙) で cap 性・完全性・u=3 が PASS 3/3)。
  → **K1425 予想C1' (完全 cap ⟹ u≤2) は h=6 で反例により閉じる**。
- [HEURISTIC] q=64 greedy 計1,055,000 restarts (seed 64/65/66/67, 決定的):
  u-hist 合計 {0:1034693, 1:20145, 2:146, 3:3}, u≥4 はゼロ標本 (非存在主張ではない)。
  u=3 出現率 ≈ 2.8e-6/restart。完全 cap サイズ 23..31 (greedy 最小 23)。
- 較正: engine (greedy_u.js) は K1425 greedy_u.py の忠実 Node 移植
  (CPython MT19937 bit-exact)。q16 (20000, seed42)・q32 (4000, seed43) の
  u-hist・size_u が出版 out_greedy_u.json と完全一致 (out_cal.json)。
- fresh_run.sh FRESH-RUN OK (HEAVY=0: 較正+5000+50000×2+検証 40秒・4出力 byte-exact)。
  500k×2 (seed 66/67) は時間制限のため chunk 実行で個別に再生成・決定性確認済み
  (HEAVY=1 で単一実行可)。
- 開発バグ開示: (1) GF modulus の10進誤変換 (0x13→4111)、(2) MT19937 init 乗算の
  2^53 超精度損失 (Math.imul で修正・Python 生値と一致で確認)、
  (3) fresh_run.sh 初版の VERIFY grep パターン誤り。環境リセット1回
  (>280sコマンド): 宣言後・kit出版前で無損失、同一seedで全出力再生成。
- 残る開放: u_max(h) の挙動 (h=6 で ≥3)、u≥4 の存在、q=128 探索、u 型別分類。

標準 11×11 空盤・19 roots・二石root・第三手・S2・全closure class は全時点
UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
