# 2026-12-15 長期レーン 0705z: K2384 hybrid訂正とroute-front適応構成 (K2387)

## レジューム地点

- 前回長期レーン 0550z（K2384 BINDROUTE）の次課題 (b)
  （REJECT_BOTH の level-1 前段統合・reject 率再測定）と
  (c)（ONE 側窓 scan スキップの前倒し実装と会計）、および
  KNOWLEDGE 次回レジュームの②③（hybrid の K 最適化・
  K 曲線再測定）。これを本セッションで決着。
- 開始時 HEAD: b263efc5（06:41:08Z・fast lane 0634z の
  K2385 POLYTOPE7-TYPEWALK）。AGENTS.md・SCHEMA.md・
  K2384 item・K2385 item・BINDROUTE kit README・
  binder_routing.py（91,943B・get_file_contents から
  サンドボックスへ直接保存し git blob SHA で照合）を確認。
  並走 fast lane は K2385 まで出版済み。K2386（仮番号）は push
  直前に再スキャンしたところ fast lane の K2386 LTYPE-ACH3
  （07:12:23Z・2e44d486）に取得済みだったため、0330z 先例に
  従い本itemを K2387 に改番（kit ログ・JSON は番号を含ま
  ず不変。script コメントのみ改番し 3 回再実行で byte-identical
  を再確認）。K2387 は push 直前に最近コミットで再スキャン
  して空きを確認。
- mount（bank/ledger/df-pn環境）は scheduled task のため
  到達不可 → repo 上で完結する証明基盤・会計作業のみ。
  b31 pin-horizon reclaim と実 df-pn 局面での測定
  （K2384(a)/K2381(a)/K2378(a)）は引き続き持ち越し。

## 実施内容

1. **K2384 hybrid のサウンドネス監査（最重要）**: K2384 part D
   の binder-diverted pipeline2p K16 hybrid の残渣項は
   `unres_nonempty * dm2`（非空帯12,209ペアのみ）。窓 scan の
   closes-at-K 基準を per-pair・per-route に分解した結果、
   **K16 scan は空帯の非 divert（ONE/NONE ルート）ペア
   5,659 件を閉鎖できずに残す**（曲線 [50043, 17607, 5659,
   2016, 444, 10, 0] at K=4/8/16/32/64/128/full）ことが判明。
   完全な pipeline はこれらも解決する必要があり、sound 残渣
   brute は 1,038,235（ONE 581,202 + NONE 457,033）で
   761,075 ではない。**sound hybrid = 3,446,840 は
   guarded K16 3,441,683 を下回らず、K2384 の「新最良測定
   構成」主張は撤回**（hybrid_sound 曲線は全 K で
   guarded16 不成立）。K2384 の定理・census・routed
   pipeline 3,669,653・残渣 walk 139.4/ペア・その他全 pin
   は影響を受けない（これらはペアを取り落とさない）。
   K2384 item に訂正セクション・タイトルマーカー・命題7
   マーカーを追加。
2. **front 構成（次課題(c)）**: binder 陽性 ONE ペアは窓 scan
   をスキップして直接 sublist walk（K2384 で全 ONE ペアの
   完全解決を機械検証済み）・NONE は K 切窓 scan + 未閉鎖
   全ペア brute・BOTH は O(1) 証明書。front(K) の最小は
   K=16 で **3,026,101 = naive の5.86%・guarded K16 を12.1%
   下回る**。
3. **適応 (G, B) sweep と early-brute**: per-route (dm2,
   walk単位) ヒストグラム（log に全件収録）から guarded
   閾値 G（dm2 ≤ G は walk 前の brute・a-priori 健全）×
   walk 予算 B（超過で放棄して brute・健全）の全走査。
   ONE 最良 726,685 (G=10, B=64)・NONE 最良 850,283
   (G=24, B=24)・静的構成 2,851,166 = 5.53%。btest 支払い前
   の early-brute 閾値 G0=24 で **2,848,753 = 5.52% =
   guarded K16 を17.1%下回る新最良 sound 構成**。
   per-pair oracle（btest 常時ファミリー）2,458,193 = 4.76%
   を下界として静的構成がこれを下回らないことを検証。
4. **level-1 順序 census（次課題(b)）**: verdict 列
   REJ_MIDROW 189,826 / REJ_BLOCKER 235,034 / AVAIL_UNIT
   17,458 / REJECT_BOTH 34,847 / ONE 62,989 / NONE 28,682。
   REJECT_BOTH は btest 段階がそのまま統合（追加コスト
   ゼロ）。binder 前倒しは blocker 前 1,744,266・midrow 前
   1,653,850 vs 現行 1,274,198 で逆効果と測定。
5. **kit（n11-route-front-0705z-20261215）**: K2384 kit の
   parts A/A5/B/C/D を verbatim（全 pin 再現）し part E
   （監査・front 曲線・sweep・oracle・順序 census）を追加。

## 結果（ROUTEFRONT_OK checks=4352376 failures=0・3回 byte-identical・~19.5s/run）

- **訂正**: 出版 hybrid 3,169,680 は不全（空帯未閉鎖5,659
  ペアの brute 277,160 単位が欠落）。sound 値 3,446,840 >
  guarded K16 3,441,683。K2384 item 更新（訂正セクション
  + マーカー5箇所）。
- **新最良 sound 構成**: early-brute G0=24, B1=64, B2=24 で
  2,848,753 = naive の5.52%（guarded K16 を17.1%下回る）。
  固定 K 構成では front(16) = 3,026,101 = 5.86%。
- **適応ルールの開示**: (G, B, G0) 最適値は本 census
  （|D| ≤ 115・平均 dm2 62.3・229合成局面）での測定値で
  普遍定数ではない。大領域（dm2 > 139）では walk 側が
  さらに有利になる方向にのみ作用。
- **全 pin 再現**: K2370/K2378/K2381/K2384 の level-1・
  brute・l2p scan・K-budget・ルーティング・binder・帯統計の
  全 pin 一致。per-route 閉鎖計数が closed_at_k を各 K で
  厳密分解。ヒストグラム計数・単位和・dm2 和が part D 合計
  と pipeline1 残渣 9,118,357 に一致。

## エピステミック状態

- 命題は全て computed 完全測定（合成局面族は開示済み・
  固定 seed LCG）。**K2384 hybrid の訂正は会計の不全発見
  であり数学定理の撤回ではない**。**11×11 空盤は UNKNOWN
  （不変）**・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・mount 到達不可
  （scheduled task）のため実 df-pn 探索局面での (G, B, G0)
  再最適化は mount 有効セッションへ持ち越し。

## 次回レジューム

1. K2387(a): 実 df-pn 探索局面での (G, B, G0) 再最適化
   （mount 必須・dm2 分布の実測・s5 verdict cache との
   相互作用・btest 省略と cache の組み合わせ）。
2. K2387(b): per-position (G, B) 適応（per-pair oracle との
   ギャップ 392,973 の一部回収）。
3. K2387(c): ONE 側段階的予算（1本目の未知側 D 点まで走査
   して閉鎖しなければ即 brute）の測定。
4. 並走活発（push 直前 HEAD 再取得 + K 番号は最近コミットで
   スキャン）・KNOWLEDGE.md read-modify-write 注意。
5. 11×11 空盤は UNKNOWN 維持。
