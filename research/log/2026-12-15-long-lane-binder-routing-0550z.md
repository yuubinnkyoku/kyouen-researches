# 2026-12-15 長期レーン 0550z: O(1) binder routing BINDROUTE (K2384)

## レジューム地点

- 前回長期レーン 0445z（K2381 BANDWALK）の次課題 (b)
  （coordinator 候補選別への帯構造統計組込み・53.4% の
  O(1) 端点の優先ルート化）と (c)（bcheck 削減・両 binder
  テストによる早期確定の前倒し）。これを本セッションで決着。
- 開始時 HEAD: 3b326f4b（05:13:09Z・fast lane 0455z の
  K2383 改名クリーンアップ）。AGENTS.md・K2381 item・
  K2383/K2382 item・BANDWALK kit・bandwalk-log.json を確認。
  並走 fast lane は K2383 まで出版済み。放物線レーンは
  04:20Z 以降沈静。
- mount（bank/ledger/df-pn環境）は scheduled task のため到達不可
  → repo 上で完結する証明基盤作業のみ。b31 pin-horizon kit の
  reclaim は引き続き mount 必須のため持ち越し。

## 実施内容

1. **理論の補完（手証明）**: K2381 は「両 binder ∈ D ⟹ 空」を
   34,847/34,847 の経験として残していた。今回その前提を
   LEMMA LAT-NONPOS（d² ≥ 2 ⟹ T_hi^lat ≤ 0）として証明し
   （g ≥ 2 は K2373 BAND-EMPTY-G2・g=1 は d'²=2 の σ₁ 奇数
   ⟹ δ₁=0 ⟹ T=0 と d'²≥3 の 1/d'²+δ₁² ≤ 7/12 < d'²/4）、
   THEOREM BOTH-BINDER-EMPTY（equity law と合わせて
   非空 ⟺ T_hi^lat > 0 が矛盾）で O(1) 空証明書に格上げ。
   副産物として COR-LAM0-NOBINDER（binder ∈ D の非空帯に
   λ=0 は入らない）を獲得。
2. **ルーティング実装**: 未解決ペアを btest 2単位で
   BOTH / ONE / NONE に振り分け。ONE は既知側 O(1) 端点 +
   未知側のみの符号分割 sublist walk（per-side BAND-FINAL・
   known 値との交叉閉鎖検出・既知側符号 probe 全スキップ）。
   K2381 の band_walk・probe list・GEN-THIGH・level-1・brute
   は verbatim 再利用。
3. **kit 実装（n11-binder-routing-0550z-20261215）**: part A
   （K2381 verbatim）+ part A5（LAT-NONPOS census 436クラス・
   反射恒等式・sublist 整合性・per-side final 直接 brute
   324,924ケース・閉鎖 cross-mult 法則）+ part B/C（229局面・
   全出版 pin + K2381 pin 再現）+ part D（pipeline 会計）。

## 結果（BINDROUTE_OK checks=4352311 failures=0・3回 byte-identical・~19s/run）

- **ルート census**: BOTH 34,847（全空・走査ゼロ）/ ONE
  62,989 / NONE 28,682。K2381 binder 統計からの導出値と
  完全一致。全34,847 BOTH ペアで O(1) 証明書チェーン検証。
- **ONE 側閉鎖はほぼ無料**: 56,463 閉鎖の 93.6% がシェル 0
  （最初の未知側 D 点が既知側 T_hi^lat ≤ 0 を交差）・平均
  5.08 単位（同ペアの K16 scan は 11.01 単位）。routed 閉鎖
  probes ≤ 複製 walk R を全例機械検証。
- **残渣 walk 23% 削減**: routed band 86.9/ペア（6,526・
  full walk 181.2 の48%）+ NONE 側 199.8/ペア（5,683）=
  139.4/ペア（1,702,382）。**crossover dm2 ≈ 181 → 139**。
- **新最良測定構成**: binder-diverted pipeline2p K16 hybrid
  3,169,680 = naive の6.15%・出版最良 guarded K16
  3,441,683（6.67%）を7.9%下回る。pure routed pipeline
  （brute 撤去）は 3,669,653（7.11%）で guarded16 を僅かに
  下回る。本 census では残渣 brute が依然安いという正直な
  定量結果は K2381 と同様に開示。
- **COR-LAM0-NOBINDER**: λ=0 帯内（Thales witness）3,144
  ペアは全て NONE ルート（hi-only/lo-only は 0/6,526 全例）。
  coordinator の Thales 候補選別は binder 陰性ペアに絞れる。
- **全 pin 再現**: K2370/K2378 level-1・brute・l2p scan・
  K-budget・K2381 binder/帯統計の全 pin 一致。全ルートの
  端点・閉鎖・witness λ* を独立 brute と全ペア照合。

## 開発中のバグ（開示・出版前修正・誤PASSなし）

①part D 初版の残渣会計が閉鎖ペア込みの和を使っていた
（band ペア専用 sum を分離して修正）②part A5 初版の
per-side final 直接 brute が全盤面クラスで O(m³) になり
高速化不可（d² ≤ 8 クラスに限定し候補は sublist 項目全件
のまま 324,924 ケースで十分性検証・代数側は全クラスで
disk 恒等式+順序検査）③disk_mono カウンタ未増加（check は
動いていたが報告カウンタのみ修正）。いずれも kit 自身の
検証・pin が即検出。

## エピステミック状態

**標準11×11空盤は UNKNOWN（不変）**。verdicts 不消費・
check.py/build.py 未実行（repo checkout なし・慣例開示）・
パソコン到達不可（scheduled task）のため実 df-pn 探索局面
での測定（K2381(a)/K2378(a)/K2384(a)）は mount 有効
セッションへ持ち越し。hi_in_disk/lo_in_disk は brute 達成点
基準（K2381 は walk 達成点基準・tie で差が出得るため
pin なしと開示）。

## 次回レジューム

1. K2384(a)/K2381(a)/K2378(a): 実 df-pn 探索局面での測定
   （mount 必須）: dm2 > 139 交叉点の実効検証・ルーティング
   と s5 verdict cache の相互作用。
2. K2384(b): BOTH-BINDER-EMPTY の prune1 前段統合
   （REJECT_BOTH interface・reject 率再測定）。
3. K2384(c): binder 陽性ペアの窓 scan スキップ構成の会計。
4. K2384(d): COR-LAM0-NOBINDER を使った Thales 候補選別の
   coordinator 組込み。
5. b31 pin-horizon kit orphan-reclaim は mount 有効セッション
   まで持ち越し。
6. 並走活発（fast lane・放物線レーン・push 直前 HEAD 再取得・
   K番号は最近コミットのファイル一覧で確認）。
7. 11×11 空盤は UNKNOWN 維持。
