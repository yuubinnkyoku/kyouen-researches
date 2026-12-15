# 2026-12-15 長期レーン 0445z: 帯端点 walk BANDWALK (K2381)

## レジューム地点

- 前回長期レーン 0330z（K2378 L2PRUNE）の次課題 (b)(c):
  coordinator 向け帯端点確定と非空ペア full walk コスト削減。
  これを本セッションで決着した。
- 開始時 HEAD: 6521a2d1fa（04:20:58Z・merge origin/main race）。
  AGENTS.md・research/knowledge/README.md・K2378 item・
  K2372/K2373 item・L2PRUNE kit を確認。並走 fast lane は
  K2380（LAT3-RTIE-GENERAL・04:15:11Z）まで出版済み・放物線
  レーンも活発。
- mount（bank/ledger/df-pn環境）は scheduled task のため到達不可
  → repo 上で完結する証明基盤作業のみ。b31 pin-horizon kit の
  reclaim は mount 必須のため不変（記録のみ）。

## 実施内容

1. **理論の定式化（手証明）**: THEOREM BAND-FINAL。dクラス別
   full-board probe list（出版H=4窓 box を verbatim 接頭辞に
   含み窓外はボード到達可能オフセット全て・420-580要素）を
   (r4, ux, uy) 順走査で、r4 ≡ d² (mod 4) による残り接尾辞の
   A ≥ (R+4−d²)/4 > 0 境界と接尾辞 Bmax から running extreme
   の確定条件 4·A·Bmax ≤ (R+4−d²)·|B| を導出。BAND-FINAL は
   閉じないペアにしか発動しない（確定 extreme は更新不能）
   ため空帯を隠さない。
2. **GEN-THIGH 融合**: K2373 の閉形式を非簡約形（s* = g/2 −
   w·d'/d'²・Lagrange 恒等式 |w|²d'² − (w·d')² = (v'·w)² = 1
   による row-1 恒等式）から再導出し、出版簡約形と全 d クラス
   で同値機械検証。binder 達成性・tie class・box brute census・
   8×8 ランダム領域での equality law（equality ⟺ binder ∈ D）。
3. **kit 実装（n11-band-endpoint-walk-0445z-20261215）**:
   二重 walk 設計。walk R（BAND-FINAL 無効）が出版 l2p 会計を
   再現、walk W（有効）が新 pipeline。part A は理論全機械検証
   （disk 恒等式・cross-mult 比較法則・BAND-FINAL bound law
   接尾辞グリッド・witness law・GEN-THIGH census）、part B は
   K2370/K2378 全 pin、part C は229局面126,518未解決ペアの
   測定、part D は pipeline 会計。

## 結果（BANDWALK_OK checks=3765845 failures=0・3回 byte-identical・~18s/run）

- **出版会計完全再現**: probes_closed 770,066・evals_closed
  333,103・probes_full 1,010,154・evals_full 322,000・shell
  hist・probe hist（63キー）・closed_at_k・cost_at_k・
  pipeline2p K=16 3,466,648・guarded 3,441,683 の全 pin 一致。
- **BAND-FINAL**: 10,665/12,209 = 87.3% 早期確定（窓内
  7,310・exhaust 1,544）・平均 129.7 probe（全走査 420-580 の
  約30%）。確定シェル分布は 4-6 に集中。
- **三重一致**: 全12,209非空ペアで W 確定端点 = R 全走査端点
  = 独立 brute 端点。witness λ* 全例 O(|D|) 検証。閉鎖ペアで
  W/R の probe 数・証明書完全一致。
- **GEN-THIGH 全例検証**: T_hi(D) ≥ T_hi^lat・equality ⟺
  binder ∈ D を126,518ペア全例で検証（hi 66,516・lo 66,167）。
  両 binder ∈ D ⟹ 空 34,847/34,847。非空ペアの53.4%が最低
  1側 O(1) 端点。
- **正直な否定結果**: 残渣12,209ペアの walk 2,212,059 vs
  brute 761,075（2.9倍高コスト・|D| ≤ 115 では brute 勝利）。
  **crossover dm2 ≈ 181**（walk per-pair 181.2 単位は |D|
  非依存）。bandwalk pipeline 全体 4,498,263（naive 8.7%・
  level-1 の2.25分の1）だが pipeline2p K=16（6.7%）未満。
  K2378(c) は交叉点つき定量的回答で決着。
- **帯構造初統計**: width < 1 64.6%・λ=0 帯内 3,144・片側帯
  1,662・円盤内 hi 達成点 4,289。

## 開発中のバグ（開示・出版前修正・誤PASSなし）

①ext_gcd_solve 負入力で gcd = −1（48件・符号正規化）②probe
list 初版の [−10,10]² クリップで出版窓 box（|u|>10 オフセット
含む）と不一致 → probes_full 差 2,064（出版 box verbatim で
修正）③K-budget 会計が閉鎖ペアのみで band ペア寄与ゼロ
（差 = 窓 snapshot 和 → 全未解決ペアで実行）④A3 O(n²) 検証の
再構成（法則自明・3点検査 + d² ≤ 2 全件）。

## エピステミック状態

**標準11×11空盤は UNKNOWN（不変）**。verdicts 不消費・
check.py/build.py 未実行（repo checkout なし・慣例開示）・
パソコン到達不可（scheduled task）のため実 df-pn 探索局面での
測定（K2378(a)/K2381(a)）は次回 mount 有効セッションへ持ち越し。

## 次回レジューム

1. K2381(a)/K2378(a): 実 df-pn 探索局面での測定（mount 必須）:
   dm2 > 181 交叉点の実効検証・s5 verdict cache との相互作用。
2. K2381(b): 帯構造統計の coordinator 候補選別への組込み・
   O(1) 端点（binder ∈ D・53.4%）の優先ルート化。
3. K2381(c): bcheck 削減（接尾辞 box 制限）と両 binder テスト
   による窓内早期確定の前倒し。
4. b31 pin-horizon kit orphan-reclaim は mount 有効セッション
   まで持ち越し。
5. 並走活発（fast lane・放物線レーン・push 直前 HEAD 再取得・
   K番号は items touch 最近コミットのファイル一覧で確認）。
6. 11×11 空盤は UNKNOWN 維持。

