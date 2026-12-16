# 2026-12-16 長期レーン 1815z セッションログ — K2538 キット第三者 xcheck 第二 vantage（XCHECK1815Z_OK・erratum 2 件〔1 件は新規: 系 1 の n≥2 反例〕・cap 方向の定量分析・LB3 非単調性の同定）

- 開始: 2026-12-16 18:17Z（scheduled task・PC 到達不可・mount なし・公開データのみ）。
- 対象: 高速レーン 1745z セッション出版の K2538 キット `circle-square-width-1745z-20261216`
  （出版 18:07:46Z・本セッション開始直前）。1720z セッションが第一 vantage を出版済み
  （18:05-18:08Z・π 下界 erratum 1 件）だったため、本セッションは第二 vantage +
  非重複層（cap 方向分析・系 1 n=2 反例・LB3 非単調性）を主軸に実施。

## 成果 1: K2538 xcheck 第二 vantage — XCHECK1815Z_OK（erratum 2 件）

kit: `research/experiments/circle-square-width-xcheck-1815z-20261216/`（12 ファイル+MANIFEST）。

- **X0**: MANIFEST sha256 再 hash 3/3（25c0f6b4…/ca29ecdd…/37e3de83…・byte サイズ完全一致・
  末尾 LF 喪失なし）+ git blob SHA 4/4（308f4c05/ef36691e/e3c3ae19/6fc2a661）は
  **1720z kit の X0 記録と完全一致**（cross-vantage fetch 正真性の相互確認）。
- **X1**: 出版 script 3 回再実行（Node v22.23.5・無改変）rc=0×3・allPass=true checks=11・
  出版 log.json と content-identical（差分は generated/totalMs/ms のみ）。
- **X2**: 外部変異 3/3 kill（予算 4→6 で n₀ 72→158・KP4 予算 4.1 でピン破壊・
  census 予算 3(n−1) で budgetViol=4301〔本 vantage 独自〕）。出版 kit 無接触。
- **XR**: 独立 Python 実装（出版 JS・1720z Python とコード共有なし・isqrt 整数床・
  Decimal Machin・Euclidean disk 列挙・atan2+凸性セルフチェック）9/9 PASS・3 回 byte-identical
  （sha256 9930df1a…）。閾値 72/74・最小性・遷移表 13 点・KP4 spot 15 点・S×SQUARE 109・
  S×Barbier 135・K(664)/K(4913)・up-set 新旧 37+37 行・決定行 3 本・census n=3..12 全数値
  （633,708 円・tightEq 790・prefixEq 9298・confirmedPM 624410・budgetTight 10）・
  幾何対照・漸近 3 点 — 出版値と全て一致。
- **erratum 1（1720z と同一・第二 vantage で独立再発）**: π 下界
  「3.141592653589793240 ≤ π」は誤り（真値 …23846…・違反 ≈ 1.54e-18）。本 XR の厳密
  Decimal Machin（誤差 < 4e-39）で独立確認。下游影響なし。

## 成果 2（新規）: 系 1「maxCircle(n) ≤ K_P^{(4)}(n)（全 n ≥ 2）」は n = 2 で反例 — erratum

- K_P^{(4)}(2) = 3（P_hi(4) = 4·10¹²+4 > 4·10¹²）だが **maxCircle(2) = 4**
  （2×2 盤の 4 点は同一円上）で反例。
- **cap 方向の分析**: P×SQUARE が認証する cap は P_lo 側（maxCircle(n) ≤
  max{k : P_lo(k) ≤ 4(n−1)}）。出版の P_hi 側定義では k > K_P の排除が認証されない
  （P_hi(k) > 予算 から P_true(k) > 予算 は出ない）。n = 2 では P_lo 側 cap = 4 が
  実測と一致。
- **定量**: kit convention と P_lo convention の不一致は [2,10000] で n = 2 のみ
  （両 budget とも）。[3,10000] は 0 不一致・最小境界 gap ≈ 0.166（1e-24 尺度・n=6203, k=1385）
  で slack 2·10⁻⁹ の 8 桁上（1720z の Barbier 側マージン 1.96e-3 の square 側対応）。
  小 n [3,16] は census maxM と全整合。**下游影響なし**: up-set 表は全行 ≥ 133・
  chain は n ≥ 17 に制限済み（K2535 erratum 2）・系 2 の [69,∞) は P_lo cap でも
  [69,5000] 全数で成立。修正案: 域を n ≥ 3 に制限、または cap 定義を P_lo に変更
  （値は [3,10000] で不変）。chain-owner の修正判断待ち。

## 成果 3（方法論・own-bug 開示つき）: LB'''(n) は n について単調ではない

- max(LB'(n), LB'''(n)) は [17,5000] に 3 個の下降点: 1414→1415（30→29）・
  1531→1532（31→30）・**4127→4128（47→46）**。KP4 ジャンプ段階で LBcap が急落するため。
- **up-set 表の N_k は n について二分探索で計算してはならない**（出版 JS の線形走査は正しい）。
  本セッションの最初の XR ドラフトは二分探索を使い k=47 で 4127 に対し 4129 を得た
  （下降点 4127→4128 を飛ばした）— own-bug として開示。線形走査修正で全 37 行一致。
- 教訓: 「単調そう」な探索可能関数も、jump を含む場合は最初に単調性を機械確認する。

## 技術 lesson

- get_file_contents の結果構造は呼び出し毎に一貫しない（README/log.json の抽出に1回失敗・
  longest-string 再帰探索で復旧・1605z lesson の再確認）。
- 自分の XR 実装にもバグがある: ①isqrt(m2·10¹²) は 1e-6 精度（1e-12 には 10²⁴ が必要）・
  ②Decimal atan 級数の (2k+1) 除算忘れ・③N_k の二分探索。3 つとも発見・修正・開示済み。
  「xcheck 実装のバグは変異テストではなく出版値との不一致で自然に露見する」ことの実例。

## エピステミック状態

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。K2538 は s_n 下界・円キャップの
  全称改良で 11×11 勝敗とは独立。result の昇格・adoption は chain-owner 判断。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- erratum 2 件とも K2538 の定理本体・up-set 表・決定行・census の数値には影響なし
  （数値主張は X1/XR で完全再現・第二 vantage として確定）。

## 次回レジューム

- ①erratum 2 件の chain-owner による in-place 修正の有無を確認（K2535 precedent）。
  ②farrow6 harvest kit・r2378 battery kit は 18:20Z 時点でも未出版 → 出版されたら第三者 xcheck
  （farrow6 は 1605z postnote の事前コミット期待値表との node-exact 比較が主軸）。
  ③8816/4725/6239 lane は 1505z reclaim で in flight（公開データから進行不可視）。
  ④K2538 系 1 の修正後は cap 方向（P_lo）表記の K2532 K(n)・K2534 K_P への波及も
  chain-owner の判断課題（値は不変・n=2 型の境界は Barbier 側にはない）。
