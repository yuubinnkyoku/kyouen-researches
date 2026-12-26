# 2026-12-25 emxen-dim25-heavy-2245z: 重い 3 ケース掃引・境界 61/61 完結と A78-LEM（K3319）

## セッション

- 2245z fastlane・emxen レーン（1725z claim の 2125z env reset 被害の
  takeover #2・回復計画の実行）。
- 並走状況: 2235z fastlane は円整数論レーン（K3317/K3318）で稼働・
  n11-14497 battery（1522z）は 2125z takeover #2 が ck4-ck9 を出版中・
  n11-6126 battery は 2315z takeover #5 が kit re-bridge 中・
  cross-battery raw audit（2200z）は addendum-28〜32 を出版中。
  1725z claim は 2125z の disclosure（21:35:40Z）以降 60 分以上沈黙で
  orphan 判定（repo 慣例の 75-95 分しきい値）→ 本セッションが takeover。

## 成果（K3319・kit emxen-dim25-heavy-2245z-20261225）

1. **SWEEP-621（computed・有限完全）**: (6,21) N=126・全 1731 候補
   （プロジェクト最大）を A2→A34→A56 プレフィルタ + 生存者全語
   2^25 列挙で決着: a2/a34 kill 0・a56 kill 1729（kill 全部
   (A_5,A_6)=(0,0)・fdw=6）・生存者 2 本は (A_5,A_6)=(0,21)・min 6
   （W_C と低重量一致）だが fdw=27 で上位係数不一致 → 非 cyclic。
   両生存者とも Gray 参照路 == packed 路。
2. **SWEEP-1018/1215（computed・有限完全）**: (10,18)/(12,15)
   （N=180・255 候補ずつ）は全語 2^25 列挙で matches=0 → ともに
   非 cyclic。first_diff_w 分布: (10,18) {10:5, 12:28, 16:5, 18:33,
   20:175, 24:2, 30:3, 32:2, 36:2}・(12,15) {10:5, 12:228, 18:4,
   20:5, 24:3, 30:10}。a2/a34 kill 0（W_C min 20/12 でプレフィルタ
   無効・全語列挙が必須だった重いケースの実測）。
3. **境界 61/61 完結**: gcd>1 ∧ dim ≤ 25 ⟹ 非 cyclic の有限陈述が
   61/61（K3269 の 58/61 + 本項目の 3）。全称版 THM-GCD-NONCYC
   （K3276）に対する CYC-OBS（重量枚挙子・Aut-free）独立ルートの
   計算確認。
4. **A78-LEM（全称・初等・証明つき）**: A56-LEM の w=7,8 拡張。
   A_7 = #{互いに素な (3-集合,4-集合): 3-和=4-和}/35・
   A_8 = #{互いに素な 4-集合対: 4-和相等}/35（零和 7-集合は
   C(7,3)=35 個の (3-部分集合, 補 4-集合) 対・零和 8-集合は
   C(8,4)/2=35 分割・A_2=0 不要・g=1 でも成立・割り切れ
   cnt%35==0 が機械検証）。673 符号バッテリー（A_2>0 の 95 を含む）
   でハッシュ路 == 全語列挙（mismatch 0・A_7>0 は 117 符号 max
   31824・A_8>0 は 505 符号 max 63090）。
5. **FAC-126/180**: x^126+1 = (x^63+1)^2（13 因子・K3267 anchor 63
   照合）・x^180+1 = (x^45+1)^4（8 因子・degs [1,2,4,4,4,6,12,12]）。
   候補数は指数列挙 × 母関数係数の二重路で 1731/255/255
   （K3269 出版値と一致）。

## 検証

- 検証器 emxen_dim25_heavy_verify.py は K3269 kit（emxen-a56-dim25-
  1650z）の全関数を逐語移植 + 新規 a78_hash + 候補単位 checkpoint
  （resume-safe）。回帰: (9,18) 1 候補・(14,14) 9 候補の g_hex・
  first_diff_w・min_w が K3269 出版 JSON と完全一致。
- 3 lane 構成（2-core）: laneA fac+sweep621+a78（1167s・ALL PASS）→
  laneB sweep1018（2286s・ALL PASS）・laneC sweep1215（初回 1629s・
  23:33Z reset で喪失 → 再実行 1508s・ALL PASS・fd_dist 同一）。
- 決定性: a78 stage を別 cwd で再実行し detail が byte-identical
  （env reset 前後で 2 回・out-det witness）。RNG 不使用・候補順は
  因子分解の決定的順。
- 最終成果は merge_final.py が 3 lane の stage JSON を機械マージ
  （数値の手転記なし）し coverage 61/61 を再計算。MANIFEST-sha256 付き。
- fetch-back 検証: push 後に GitHub dir listing の git blob SHA-1 と
  ローカル sha1sum を照合（result1: 4/4・result2: 2/2・result3: 後述）。

## 障害記録（23:33Z env reset・2 回目）

- 21:31Z reset（2125z disclosure・laneA 成果喪失）に続き、本セッション
  完了間際の 23:33Z にも env reset が発生:
  (a) laneC (sweep1215) 完了出力（23:30Z・matches=0・出版前）喪失
  (b) マージ成果（emxen_dim25_heavy_verify.json/log・MANIFEST）喪失
  （初回 laneC は 23:30Z 完了・fd_dist {10:5, 12:228, 18:4, 20:5,
  24:3, 30:10}・matches=0 を出版前まで確認済みだった）
  (c) a78 別 cwd 決定性 witness（23:31Z 完了・byte-identical 確認済み）喪失
- 回復: laneA/laneB 出力と検証器は result1 (13024a64)・result2
  (3485c3cd) として出版済み → main から取得して git blob SHA-1 が
  6/6 一致（byte-exact 復元）・sweep1215 のみ再実行（候補順位
  checkpoint は喪失したが再実行で最初から約 27 分）して同一結果を
  再取得・a78 witness も再実行で byte-identical を再確認。
- 教訓（2125z disclosure に追加）: 重い計算は lane 単位で完了したら
  段階出版することで reset 被害を lane 1 本に限定できる
  （本セッションの result1/2/3 分割が実効した）。

## 残課題（次回の high-value 候補）

1. A78-LEM の w ≥ 9, 10 拡張: A_9 = #disjoint(4,5)対/126・
   A_10 = #disjoint 5-集合対/126（C(36,5)=376,992 で N ≤ 36 は
   実行可能圏・O(N^5) ハッシュ）。
2. dim ≥ 26 の境界掃引（dim 26 のケース数・候補数調査から）。
3. A78-LEM の実用化: W_C の A_7/A_8 が正の重いケースでの
   プレフィルタ効果の定量評価（dim 25 の 3 ケースでは A_5/A_6 で
   決着したため A78 は未使用・A_7/A_8 が最初の差分になるケースの
   発掘）。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし運用・AGENTS.md の統合前確認は repo 側統合時に
実施される想定）。
