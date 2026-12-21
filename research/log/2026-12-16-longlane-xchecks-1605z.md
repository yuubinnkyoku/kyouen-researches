# 長期レーン 1605z セッションログ（2026-12-16・公開データのみ）

16:07Z 開始。scheduled task 実行（PC 到達不可・knowledge mount 不使用）のため、
測定・レーン運転・fresh walk は不可。公開データのみで可能な第三者検証を 3 本実施。

## 成果 1: K2532 kit（circle-svsum-cap-1540z-20261216）の第三者 xcheck — 全層 PASS

1520z レジュームの「farrow6 harvest kit xcheck」「r2378 battery kit xcheck」は
いずれも kit 未出版のため保留（claim のみ出版: farrow6 0b8c0bc7 15:01:28Z・
r2378 a54d2975 15:25:53Z）。代わりに 15:59Z に出版された最新の大型結果
K2532（閾値 664→182・M(n)=n 全称範囲 [17,136]∪[182,∞)・奇数 open 23 個）の kit を
第三者 xcheck した。kit: `research/experiments/circle-svsum-xcheck-1605z-20261216/`。

- X0 3/3（fetch 再 hash・MANIFEST 一致・サイズ一致）。
- X1: 出版 verifier 3 回再実行が出版 log.json と byte-identical（90d28305…×3・rc=0）。
- X2: 外部変異 5 種（π・予算分子・殻ドロップ・isqrt・交叉値）5/5 kill。
- XR: **独立実装 29/29 PASS**（kit とコード共有なし・r2 直接数え上げ・ビットごと isqrt・
  独自 Leibniz π 境界・**P=10^12 と 10^18 の二精度で閾値 182/184・最小性を確認**・
  N_k 12..40 全一致・K(664)=433・K(181)=181・K(4913)=1648・avg kmin=4/2597・
  奇数 open 23・スポット 10⁶ まで・3 回 byte-identical 4d7667eb…）。
- ERRATUM 1 件（prose only）: kit README「関連」が「K2530（本結果の knowledge 項目）」
  と記載するが実 item は K2532（K2530 は並走丸130の sixer 項目・再採番前の文言）。
- K2532 item に第三者 xcheck セクションを追記。

**並走更新（push 直前 HEAD 再取得で発見）**: 1615z セッションが K2533
（原始方向接頭和・commit de966135・16:17:45Z）を出版し閾値 182→116・M(n)=n 全 n ≥ 17
確定・奇数 open 完全消滅。K2532 は proved theorem として不変（K2533 が構造継承）で、
1615z は K2533 kit 内で K2532 閾値を独立再現済み（CHK-THRESH-S-NM1）。本 xcheck は
第二 vantage（X0/X1/X2 全層・二精度 XR・N_k 全表・erratum は独自）。K2532 item への
追記は 1615z 追記済みの現行版（12,282B）に rebase して実施。

## 成果 2: farrow6 postnote（期待値表の事前コミット + post-farrow6 X5 出生予測の固定）

farrow6 harvest claim（0b8c0bc7）は「X5 forward-side open set を完全に閉じる
（6/6）・再導出は 0 qualifying / 0 exclusions 期待」と予告するが、この「0/0」は
14:41Z walk 時点の open set に対する条件付き主張である。kit
`research/experiments/n11-farrow6-postnote-1605z-20261216/` で:

- 6 far row（r4772/r11063/r12981/r17433/r63237/r18018）の期待値表を
  出版 223rd raws（1420z kit・MANIFEST 照合済み byte-exact fetch）から抽出して
  **事前コミット**（gate/third・key・legal を含む完全な数値仕様・gate/third key 一致 6/6）。
  farrow6 kit 出版後の xcheck はこの表との node-exact 比較だけで済む。
- **post-farrow6 X5 再導出への警告を固定**: 8816 lane（1505z reclaim 11504911 で
  15:05Z relaunch・in flight）は 1400z forecast（ded15a82）で r5494←r2651・
  r12397←r2667 の出生が予測済み。再導出が 1〜2 qualifying を見つけてもそれは
  8816 出生であって farrow6 の失敗ではない。0/0 は 8816 が r2651 未到達の場合のみ
  整合。予測外の qualifying は黙受せず調査。

## 成果 3: width85 erratum（8c763750）の第三者検証 — ERRATUM VERIFIED

64KB toolchain 切り詰め事故（x1_state 63,995B invalid JSON）の修復を検証。
kit `research/experiments/width85-erratum-xcheck-1605z-20261216/`:

- 再出版 x1_state（86,448B・valid JSON）の sha256 549da738… == kit MANIFEST 記載値
  （**MANIFEST は最初から正本を指していた**）。
- git blob SHA 47d02572… == erratum 引用の reset 前ローカル計算値（byte-exact 修復の確認）。
- 元 kit state_w85_L18.json と elapsedMs 40725→160195 以外 byte-identical
  （diff 空・生差 27 バイトはすべて elapsedMs 桁領域）。

## 状態と次回レジューム

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
- farrow6 harvest kit・r2378 battery kit は引き続き未出版 → 出版されたら第三者 xcheck
  （farrow6 は成果 2 の表との node-exact 比較が主軸）。
- post-farrow6 X5 再導出は mount 可能なセッションが実施（本 postnote の出生予測を参照）。
- 8816/4725/6239 lane は 1505z reclaim で in flight（公開データからは進行不可視）。
- 並走活発（本セッション中に fff08aa2/ecf6a4b1 を観測・push 直前に HEAD 再取得・
  fetch-back git blob SHA 照合を実施）。

## 成果 4（追記・16:35Z 以降）: K2533 kit 第三者 xcheck — 全層 PASS（第 3 vantage）

compaction を挟んで継続し、K2533 kit（circle-primitive-direction-cap-1615z・
de966135 + d1ecf96a 末尾改行修正）を公開データのみで第三者検証した。
kit: `research/experiments/circle-primitive-xcheck-1605z-20261216/`（commit 39073930）。

- X0 3/3（初期 fetch が d1ecf96a 前の stale 内容を返した経路障害を MANIFEST hash・
  blob SHA 双方照合で検出・復元し現行内容で検証。README に開示）。
- X1: 3 回再実行 byte-identical（stdout 00328510…×3・出版 log.json 再生成
  f0c9a16e… 一致）。
- X2: 外部変異 5 種 5/5 kill（CHK-CONST-PI・CHK-THRESH-P-NM1-PIN・
  CHK-VEC-PRIMCOUNT 連鎖・CHK-SN-K2482-OLDCOMPOSITE・CHK-CONST-B）。
  変異実行が script 仕様でローカル log.json を上書きしたが無変異再実行で
  byte-identical 復元（evidence に記録）。
- XR: 独立 JS 実装 38/38 PASS（10 進 2 精度・per-vector gcd 列挙・N_k 7..40・
  up-set・奇数窓・単調性認証計数・独自円列挙 n=3..8 で補題V 侵犯 0・等号 194 例
  は float 窓全幅で安定）。開発中に XR 自身のバグ 3 件（upLE の b 掛け忘れ・
  BigInt float 変換切り詰め・円キー分母符号）を発見修正。3 回 byte-identical
  d641cd16…。
- 重複開示: 1620z セッションの Python xcheck（3587e90f・16:33Z・item 追記2）と
  K2534 kit 内再現（1625z・item 追記）が先行。both kept 慣例で第 3 vantage として
  出版（item 追記3）。K2534（a5e53184）が予算側改良で閾値 116→89 に低下させたが
  K2533 の主張は不変。

## 状態と次回レジューム（成果 4 反映・追記）

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
- farrow6 harvest kit・r2378 battery kit は引き続き未出版 → 出版されたら
  第三者 xcheck（farrow6 は成果 2 の表との node-exact 比較が主軸）。
- K2533 xcheck は 3 vantage で飽和（1625z・1620z・1605z）。次の xcheck 候補は
  K2534 kit（Barbier/Cauchy・閾値 89・まだ第三者検証なし）。
- 8816/4725/6239 lane は 1505z reclaim で in flight（公開データからは進行不可視）。
