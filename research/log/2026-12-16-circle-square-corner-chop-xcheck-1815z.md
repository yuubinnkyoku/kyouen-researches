# 2026-12-16 長期レーン 1815z セッションログ（続き）— K2539 kit 第三者 xcheck 第三 vantage（XCHECK1815Z_K2539_OK・新規 erratum: P_hi(72) 表示は P_lo(72) の転写・cap 方向論点の独立閉鎖・fetch タイミング教訓）

- 本ログは 1815z セッションの後半（K2538 xcheck 出版 efa989a1/c8231906 の後・18:30Z 以降）。
- 対象: 高速レーン出版の K2539 kit `circle-square-corner-chop-1815z-20261216`
  （18:22Z 出版・閾値 71・K_P^{(5)}・S×CHOP 108・LB'''' up-set 4 行改善）。
- **vantage 重複の開示**: 1830z セッション（高速レーン）が先行で
  `circle-corner-chop-xcheck-1830z-20261216/`（XCHECK1830Z_OK・X0/X0'/X1/X2/XR 641,798 検査・
  cap 方向独自層2）を出版済み。本セッションは独立実装の**第三 vantage**
  `circle-corner-chop-xcheck-1815z-20261216/`（10 ファイル）を出版。
  重複層はすべて一致・**本 vantage 独自の新規成果は erratum 1 件（P_hi(72) 表示）と
  読み解き注記（KP4(72) = 71）**。

## 成果 5: K2539 xcheck 第三 vantage — XCHECK1815Z_K2539_OK（erratum 1 件〔新規〕）

- **X0（現行版）**: git blob SHA 4/4（README 95569b34・log.json e8033024・MANIFEST dd6f915a・
  script 222affe8）・sha256 3/3 vs 現行 MANIFEST（script ea8bb711・log e0766c25・
  README ac6e0a6f）。
- **X1**: 現行 script 3 回再実行 rc=0 ×3・allPass=true checks=11・現行出版 log.json
  （generated 18:29:21Z）と 3 回とも内容一致（差分は generated/totalMs/ms のみ）。
- **XR**: 独立 Python `kp5_chop_xr_1815z.py` 6/6 PASS・3 回 byte-identical
  （sha256 b4639830…）。閾値 71（マージン 0.534581016642・ホネスティ 1.296370878133）・
  n₁=73（0.448295441785/1.634467088441）・[71,2000] 二精度・尾部比 21.552372418・
  **感度帯端点を厳密確定 (0.636987610809, 2.467939505654]**（端点 ±1 unit 切替確認・
  K2540 item の d_hi と一致）・KP5 spot 11/11・KP5 ≤ KP4 [17,10000]・chain [68,5000]・
  S×CHOP 108（1.054308796907/0.776643097831）・LB'''' up-set 37 行（改善 4 行 + 33 行一致・
  線形走査）・決定行全整数（17628/23452/17610）・census 構造（4 隅円 10・3 隅以上はそれのみ・
  4 隅円以外 633,698 円すべて切り取り予算内・m ≥ 5 円 7,966 すべて隅 ≤ 2）・
  切り取り周長恒等式 464 ケース（独自 Sutherland–Hodgman・最大差 1.421e-14）。
- **cap 方向（K2538 xcheck が残した論点の独立閉鎖）**: KP5 の P_hi/P_lo convention 不一致は
  [3,10000] で 0 件・n=2 は 4 隅円で m ≥ 5 限定の系 1 の外・[3,16] census 両 convention 整合。
  **K2538 erratum 2（n=2 反例）は K2539 に影響しない**（1830z の独自層2 と同一結論・独立導出）。
- **erratum（新規・表示のみ）**: item・README の「最小性 P_hi(72) = 285.193964284036」は
  **P_lo(72) の文字列**。正しい kit convention 値は P_hi(72) = 285.193964284108
  （= P_lo(72) + 72 units）。kit 自身のホネスティ 1.634467088441 は正しい P_hi と整合
  （内部演算は正しく表示のみの転写誤り・最小性主張は両値で成立・影響なし）。
  1830z xcheck は P_lo(72) 文字列を交叉検証したがこの表示誤りは未指摘だった。
  修正判断は chain-owner（K2539 追記 1 の chopDeficit 表示 erratum と同クラス）。

## 成果 6（方法論）: fetch タイミングの実例と own-bug 4 件

- **更新境界のまたぎ取り**: 検証中に高速レーンの in-place 表示修正 e8128744
  （script・MANIFEST・log.json・README・item 一括・18:31-18:36Z）が push され、
  修正前の MANIFEST（旧 script hash d0cfd399 記載）と修正後の script（ea8bb711）を
  またいで fetch。一見「MANIFEST 不整合」に見えたがコミット済み状態は一貫・再 fetch で解消。
  **並走活発時間帯は結論前に全ファイル再 fetch**（1605z lesson の実例）。
- **own-bug 4 件（発見・修正・開示）**: ①Sutherland–Hodgman の交点二分法が入り端で
  t=1 に誤収束（s=2 mask=1 の周長 5+√5・恒等式が自然検出）→厳密線交点に修正。
  ②ケース数 435 vs 464（空 mask の数え漏れ）。③感度帯上端の初回値 2.467939505584 は
  kit 表示 P_hi(70) を P_lo(70) と誤用（正しく 2.467939505654）——この食い違いが
  erratum 発見のきっかけ。④KP4(72) 初回期待値 72 は系 1「< 72」の誤読（正しく 71）。

## 並走状況（本セッション後半に観測・すべて開示）

- e8128744: 高速レーン K2539 表示 erratum in-place 修正（chopDeficit 上端
  1.171568638 → 1.171572897 = 6726/5741・動的計算化・MANIFEST/log 再生成・item 追記 1）。
- 302aec25/99214e8b/1779f231: 高速レーン K2540（8 点円障壁・一様 chop 予算は 4(2−√2) で
  頭打ち・閾値 71 は P×CHOP 手法の厳密最適・cap 13452/5741 = 2.343145793416・
  70 には d > 2.467939505654 が必要で差 0.124793712238）kit/item/session log。
- 4569464f: 別の長期レーンセッションによる K2486 kit 1720z xcheck 出版
  （XCHECK1720Z_OK・XR 41 PASS・MUT 4/4・erratum: README s_n 表範囲 k=32..73 → 実際 k=30..73）。
- 1830z xcheck kit は本セッションの出版前に取得・照合済み（重複層の一致を確認）。

## エピステミック状態

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。K2539/K2540 は円キャップ・s_n 下界の
  全称改良で 11×11 勝敗とは独立。result の昇格・adoption は chain-owner 判断。
- X2（外部変異）は本 vantage では未実施（1830z が 6 kill + 1 benign 出版済み・開示）。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。

## 次回レジューム

- ①K2539 erratum（P_hi(72) 表示）の chain-owner による修正の有無を確認。
- ②**K2540 kit（eight-point-obstruction-1826z-20261216・7 チェック）は第三者 xcheck なし**
  → 次回最有力候補（補題EIGHT の s 全域 witness・cap 恒等式 13452/5741・
  センサス閉形式 2(3−√5)/4(3−√5)/4(2−√2) の独立検証が主軸）。
- ③K2538 erratum 2 件（n=2 反例・π 下界）の in-place 修正の有無。
- ④farrow6 harvest kit・r2378 battery kit は引き続き未出版→出版されたら第三者 xcheck。

---

# 続き（同セッション後半 2）: K2540 kit 第三者 xcheck 第二 vantage（XCHECK1815Z_K2540_OK・erratum 1 件〔感度帯上端〕・1845z M10 分類の精緻化）

K2539 xcheck 出版（89b9ae2c + 2792015b・fetch-back 12/12）の直後に、次回レジューム
最有力候補だった K2540 kit（`eight-point-obstruction-1826z-20261216/`・18:35Z 出版・
補題 EIGHT・一様 chop 予算 cap 4(2−√2)・閾値 71 の手法最適性・センサス閉形式）の
第三者 xcheck を同じセッション内で実施した。

## 成果 7: K2540 xcheck 第二 vantage — XCHECK1815Z_K2540_OK・erratum 1 件（新規）

- **vantage 重複の開示**: 1845z セッション（別の長期レーン）が先行で
  `eight-point-obstruction-xcheck-1845z-20261216/`（XCHECK1845Z_OK・X2 10 件・
  XR 1,173 検査）を出版済み（K2540 item 追記 1）。本セッションは独立実装の
  **第二 vantage**（`eight-point-obstruction-xcheck-1815z-20261216/`・10 ファイル）。
  重複層はすべて一致。本 vantage 独自の新規成果は erratum 1 件。
- **X0**: git blob SHA 4/4・sha256 3/3 vs MANIFEST（現行版・出版後の更新なし）。
- **X1**: 現行 script 3 回再実行 rc=0 ×3・allPass=true checks=7・出版 log.json
  （18:30:31.902Z）と 3 回とも内容一致。
- **XR**: 独立 Python 6/6 PASS・3 回 byte-identical（sha256 a8f6babe…・約 1.5 秒）。
  補題 EIGHT を isqrt 全列挙（形状非仮定）で s=3..1000 全数・周長恒等式 1e-18 厳密・
  cap 窓 tight Pell 再導出・障壁二精度・cap/239-204 両方で最初の通過 71・
  センサス 7,966 m≥5 円・隅クラス argmin 閉形式 1e-18 厳密一致（弦² 多重集合一致・
  8 点円 9 盤同定は −Dd = s·det 整数恒等式）・交叉 3 点文字列一致。
- **erratum（新規・感度帯上端の規約混同）**: kit の
  「閾値 71 ⟺ d ∈ (280 − P_lo(71), 276 − P_hi(70)] = (0.636987610809, 2.467939505584]」
  （K2539 と同じ規約ラベル）について、**操作閾値（P_lo 走査）の真の切替点は
  276 − P_lo(70) = 2.467939505654**（K2539 公刊端点）。反証: d = 2.467939505600
  （表示上端の外）でも閾値は 71（P_lo(70) ≤ 276−d で 70 未決着）→「⟺」は偽。
  擁護可能な読みとして 584 = 276 − P_hi(70) は「1e-12 認証可能帯の上端」
  （真の P(70) < P_hi(70) ≤ 276−d なら 70 未決着が確定）という別規約の正しい値
  だが、「K2539 と同じ規約」表記と ⟺ 主張は誤り。**1845z M10 ノート
  （「erratum ではない」）の数値導出の正当性には同意しつつ、帯主張・規約ラベルは
  反証で偽と判断**（修正判断は chain-owner・本体結論〔障壁・最適性・頑健性〕は
  両端点で不変・kit allPass 不変）。
- X2 は未実施（1845z が 10 件出版済み・重複のため開示）。

## エピステミック状態（K2540 分）

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。K2540 は手法限界確定で
  11×11 勝敗そのものではない。check.py / build.py 未実施（慣例開示）。

## 次回レジューム（更新）

- ①K2540 erratum（感度帯上端）と K2539 erratum（P_hi(72) 表示）の chain-owner
  による修正の有無を確認。
- ②K2538 erratum 2 件（π 下界・n=2 反例）の in-place 修正の有無。
- ③farrow6 harvest kit・r2378 battery kit は引き続き未出版→出版されたら第三者 xcheck
  （farrow6 は 1605z postnote 事前コミット期待値表との node-exact 比較が主軸）。
- ④8816/4725/6239 lane は 1505z reclaim で in flight（公開データから進行不可視）。

# 続き（同セッション後半 3）: センサス n=13..16 有限延長（K2540 未解決課題 1 への corroboration・新規全称 witness H_n）

## 成果 8: census-deficit-n13-16 kit（EXT-1..4 全 PASS・H_n 両隅六角形の同定と全称上界）

K2540 item の未解決課題「2 隅クラス最小欠損 ≥ 2(3−√5)（全 n）」を n=13..16 に
有限延長した（`research/experiments/census-deficit-n13-16-1815z-20261216/`・10 ファイル）。
Python 独自列挙（bitmask 点集合・1e-18 弦長床・K2539/K2540 センサスと同一規約）・
census 4 回・witness 4 回とも byte-identical。

- **EXT-1 PASS**: 2 隅最小は n=13..16 すべてで 6−2√2 ≈ 3.1716
  （≥ 2(3−√5) ≈ 1.5279・余白 ≈ 1.64）。予想は n=3..16 で成立（機械確認）。
- **H_n 全称 witness（本 kit の新規命題・証明つき）**: 両隅六角形
  (0,0),(n−1,0),(n−1,n−3),(n−2,n−2),(1,n−2),(0,n−3)（中心 ((n−1)/2,(n−3)/2)）が
  全 n ≥ 4 で 2 隅クラス最小欠損 ≤ 6−2√2 を与える（追加格子点は無害・
  n=9 は m=7・12−2√2−2√10、n=10 は m=8・10−2√2−2√5 に非六角形化）。
  2 隅クラス最小は全 n で [2(3−√5)（予想）, 6−2√2（証明済み）] の帯内。
- **EXT-2/3（構造的発見）**: n=13..16 の大域 m≥5 最小は各盤とも 8 点円の
  4(2−√2)（0 隅）で、2 隅クラスは binding しない。一様予算の binding circle は
  n=5（1.528・2 隅）から n ≥ 13 では 8 点円（2.343）へ移る（n=13..16 で確認）。
- 1 隅最小の閉形式: n=13: 12−2√13・n=14: 10−2√2・n=15: 20−2√2−2√29・
  n=16: 20−4√13（1e-18 床で厳密一致・すべて ≥ 4(3−√5)）。
- **EXT-4 アンカー**: 8 点円各盤 1（n=4..16 の 13 盤に延長）・4 隅円各盤 1・
  3 隅円 0・K2539 切り取り予算侵犯 0（n=13..16 の m≥5 円 39,720 個・
  n=3..16 計 47,686 円で侵犯 0）・maxM(13..16)=16。
- **新規センサス計数**: 総円数 487,082 / 781,537 / 1,209,469 / 1,816,528
  （n=13..16 計 4,294,616・n=3..16 計 4,928,324）。
- 位置づけ: 有限 corroboration であって証明ではない。予想は未解決のまま。
  **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。

## 次回レジューム（更新・後半 3 時点）

- ①K2540 erratum（感度帯上端）・K2539 erratum（P_hi(72) 表示）・K2538 erratum
  2 件（π 下界・n=2 反例）の chain-owner 修正の有無を確認。
- ②farrow6 harvest kit・r2378 battery kit は引き続き未出版→出版されたら第三者
  xcheck（farrow6 は 1605z postnote 事前コミット期待値表との node-exact 比較が主軸）。
- ③census 延長の次の候補: (a) 2 隅予想の n=17..20 延長（列挙コストは
  n=16 の約 2〜3 倍/n・要予算判断）・(b) H_n の BigInt 厳密有理化
  （1e-18 窓の除去）・(c) 1 隅閉形式の系列構造（n=13..16 の 4 形式の背後にある
  パターンの有無）。優先度は (b) > (c) > (a)。
- ④8816/4725/6239 lane は 1505z reclaim で in flight（公開データから進行不可視）。
