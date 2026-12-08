# 2026-12-08 dimcirc worklist round17: b=5 列 m=14..19 スイープ・K_circ(2,5,m)=30 (m≥19) の tail 決定 (K1845)・m=14..18 下界更新

高速レーン (round16 compaction 継続セッション・06:20-07:0xZ)。

## 主成果

1. **K_circ(2,5,m) = 30 (全ての m ≥ 19) の決定 (K1845・proved)**:
   B(2,5,19) で greedy (greedy_2bm_T2.js・seed 173205・warm: m=18 の
   29点 witness) が **30点 witness** に到達 (wall 156,351ms・reached_target)。
   witness_check.py (catalog-free Fraction) で C(30,4)=27,405 組 0 違反。
   上界は行対和予算定理 [K1755] の cap min(m+13, 30)=30 (m≥17) と一致し
   **K_circ(2,5,19)=30**。点 id = x+2(y+5z) は m 非依存のため witness は
   全 B(2,5,m) (m≥19) に id 保存で埋め込み可能 → **全 m≥19 で K=30**。
   b=5 列の tail が完全確定。scan_addable で B(2,5,19)・B(2,5,20) の
   両方で極大 (cap と整合の sanity check)。
2. **m=14..18 の下界更新 (すべて catalog-free 検証済み witness)**:
   - K_circ(2,5,14) ≥ 26 (チェーン・25点プール 37件中 2件が拡張可能・
     addable 136=(0,3,13) のみ) → {26,27}
   - K_circ(2,5,15) ≥ 27 (greedy・restart 29032) → {27,28}
   - K_circ(2,5,16) ≥ 28 (greedy・reset 中断時 flush best) → {28,29}
   - K_circ(2,5,17) ≥ 29 (greedy・28 at restart 1074・29 at 45684) → {29,30}
   - K_circ(2,5,18) ≥ 29 (greedy・restart 5780・m=17 とは別集合) → {29,30}
   単調性より K_circ(2,5,m) ≥ 29 が全 m≥17 で成立。
3. **(2,5,14) T=27 プール相対完全陰性**: 23点プール (2,158件) k=4
   拡張 711 基底 0 witness・24点プール (301件) k=3 拡張 102 基底
   0 witness・25点プール (37件) チェーン最大 26・greedy T=27
   (180k restarts・warm 26) best=26。**K_circ(2,5,14) ∈ {26,27}**。
   greedy 証拠は 26 側 (予算 27 は非 tight の可能性)。
4. **チェーン構造観察**: super-box チェーンの addable 点は常に最新 z 層
   のみ (m=14: 136=(0,3,13)・m=15: 146=(0,3,14)・m=16: 158=(0,4,15)・
   m=17: 156+167・m=18: 171+178)。成長は +1点/1-2層で、m+13 予算には
   チェーンでは届かない (等号列は m=12 まで)。greedy が m=15..17 で
   下界を予算−1 まで回復し m=19 で cap 到達。更新予想:
   K_circ(2,5,m)=m+12 (m=13..17)・=30 (m≥18) は現行証拠と整合
   (m=18 の 30 は未発見・{29,30})。並走セッションの事前登録予測
   K_circ(2,5,13)=26 (55d23c3d) は m=13 decide で判定。

## 経過

- 06:22Z: T28_279 driver 稼働確認 (26/47)。fetch-back 4190f07c 残り
  13 ファイル照合完了 → **21/21 MATCH**。
- 06:23-06:26Z: 25点プール (32+5件) の B(2,5,14..18) チェーン走査。
  m=14: 2/37 拡張可能 (addable 136) → 26点×2 (ともに極大)。
  m=15/16: 26点で飽和。m=17: 27点 (156+167)。m=18: 27点 (171+178)。
  各 witness witness_check.py で検証済み。
- 06:26Z: cat_2_5_18.json 生成 (n=180・quads 112,029・41s)。
- 06:27Z: 24点プール 301件の B(2,5,14) addable 走査 (102/301・1..4点)。
  k=3 batch_extend: 0 witness (1.7s)。
- 06:28Z: 23点プール 2,158件の B(2,5,14) addable 走査 (2,028/2,158・
  1..9点)。k=4 batch_extend (711 基底): 0 witness (10.5s)。
- 06:31-06:37Z: greedy m=14 T=27 (180k restarts) best=26。
- 06:35-06:40Z: greedy m=17 T=30 (warm 27): 28 at restart 1074・
  29 at restart 45684 → 120k restarts で 29 止まり。
- 06:41Z: 29点 witness の witness_check.py 検証 (23,751 組 0 違反)。
  B(2,5,18) でも極大。
- 06:45-06:53Z: greedy m=15 T=28: 27 at restart 29032 (80k で 27 止まり)。
  greedy m=18 T=30 (fresh・warm file 欠落のため): 29 at restart 5780。
- ~06:54Z: **sandbox reset (Koyeb failure)**: T28_279 driver が 30/47
  (state saved_at 06:46:59) で死亡・driver279-r16.log 消失 (state は
  原子書き込みで残存)。m=16 greedy も中断 (flush best 28 は残存・検証済み)。
- 06:56Z: 並走セッション (07:00Z 開始) の活動を検知: T26_278 再開
  (yielded=151)・cat_check_2_5_13 実行 (catcheck13.sh)。当セッションは
  T28_279 を再開 (06:58:46Z・driver279-r17.log・remote state yielded=30
  から resume)。
- 06:59-07:01Z: greedy m=19 T=30 (warm: m=18 の 29点): **reached_target**
  (wall 156s) → 30点 witness → K1845 出版。
- cat_2_5_19.json (n=190・quads 132,273)・cat_2_5_20.json 生成。
  29点×2 の B(2,5,19) addable 走査: 両方極大。30点 witness の
  B(2,5,19)/B(2,5,20) addable 走査: 極大。

## エピステミック状態

- K_circ(2,5,m)=30 (m≥19) は witness + 出版済み予算定理の厳密主張。
- 下界更新はすべて witness (完全4組検査) による。
- (2,5,14) の陰性はプール相対 (全称ではない)。greedy 陰性は非証明。
- m=13 T=26 decide は並走セッションのレーン (事前登録 55d23c3d)。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行 (repo checkout なし・慣例開示)・
  パソコン到達不可 (scheduled task 実行)。
