# ag2q-evenchar-u3-complete-caps-q64-20261129

AG(2,64) に u=3 の完全 cap が存在する (witness 3件・独立検証 PASS)。
K1425 予想C1' (完全 cap ⟹ u≤2) を h=6 で反例により閉じる。

- 宣言: research/log/2026-11-29-ag2q-evenchar-u-hist-q64-declaration.md (commit 54fdd6d4)
- 主張・根拠: PROOF.md
- 生成器: scripts/greedy_u.js (K1425 greedy_u.py の忠実 Node 移植・CPython MT19937 bit-exact)
- 独立検証器: scripts/verify_u3.py (全ペア secant 列挙・生成器とコード共有なし)
- 出力: out/ (較正 out_cal.json, 本番 out_q64*.json, witness witness_u3.json,
  検証 verify_u3_out.json)
- 再実行: `bash fresh_run.sh` (高速モード約40秒: 較正+5000+50000×2+検証)。
  `HEAVY=1 bash fresh_run.sh` は500k×2 run も再生成する (約9分・
  1コマンドの時間制限を超える場合は chunk 実行すること)。
  実行は kit ルート直下から (spec の out path は kit ルート基準)。

標準 11×11 空盤・19 central-reply roots・二石root・第三手・S2・全closure class は
全時点 UNKNOWN・verdict 不消費。
