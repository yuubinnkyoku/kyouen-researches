# K1434 完了: NC_t^hyp 一般t閉形式 + q=8 t=6..9 全数検証 (2026-11-29)

- 宣言 `39bbd379` (HEAD pin `b9e1543e`) → kit commit `0a85ddd3` (8 file, research/experiments/ag2q-nc-t-general-t-census-20261129/)。宣言からの偏差は下記開示のみ。
- **[CONDITIONAL 一般偶数q・6≤t≤q+1]** NC_t^hyp(q) = q³(q−1)²/2·C(q+1,t−1) + q³(q²−1)/2·C(q−1,t−1)。
  導出は K1433 §3 の Bézout 議論の逐語的拡張 (t−1≥5)。条件 (正則性・conic一意・包含一意) は K1433 §7 と同一で q≥16 には主張しない。
- **[EXHAUSTIVE q=8・t=6,7,8,9]** 出版census 32,704 hyperoval から nucleus を独立再特定 (5点conic適合・候補ちょうど1 = K1433 正則性の独立再検証):
  NC_t^hyp(8) = **1,919,232 / 1,166,592 / 467,712 / 112,896** (閉形式と厳密一致)。
  全tで nucleus型 t-set の global 多重度 = 1・conic型との共通部分 = 空・conic型対照 1,279,488 / 499,968 / 116,928 / 12,544。
  t=6 の 1,919,232 は K1433/K1421/K1429 出版値との較正 (零逸脱)。
- **[EXHAUSTIVE q=4 対照]** t=6: counted 288 = 6×48・unique 48 = #AG6(4) (表現多重度6・包含一意性の崩壊を再確認)。
  t=4,5: nucleus型はすべて conic に含まれる (unique = conic型 = 840/288)。既知 NC_t=0 (t≤5) の q=4 での現れ。
- **開示 (宣言からの偏差)**: (1) 宣言の conic型 t=8 対照予測 483,840 は算術誤り (C(9,8)=9 を C(9,7)=36 と取り違え)。正値 116,928。スクリプトの期待値は正しい式で機械結果と一致。主張 (NC_t 側) の予測は全て正確。(2) q=4 t=4,5 の PASS 基準を「counted % 6 == 0」に修正 (t-set の数え上げ多重度は 4/5 で6以外、t=6 主張には無影響)。(3) devバグ: lines_of の (0,1,0) id を n²+n−1 と誤実装 → class 計数 fail-close 検出 → 修正。
- 検証: pure Python 単一実装だが GF(8)/GF(4) 構築・直線・conic・nucleus 特定は K1433 C++ と完全独立。入力は出版census byteのみ (sha 5079a533… pin・raw CDN から fresh_run.sh が取得)。2連続実行 byte-identical・fresh_run 再実行 (CDN再取得込み) で全 sha OK。
- 主張しないこと: AG(2,8) の全 t-cap 総数 (t≥7) は未列�oundation (hyperoval包含集合のみ計数)。中間層ゼロの一般化・q≥16 適用は主張しない。
- 標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費。
