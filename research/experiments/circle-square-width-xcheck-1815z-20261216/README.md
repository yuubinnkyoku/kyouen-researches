# circle-square-width xcheck（1815z・2026-12-16・第二 vantage）— K2538 第三者検証: XCHECK1815Z_OK（erratum 1 件〔新規・系 1 の n ≥ 2 域〕+ erratum 1〔π 下界〕の第二 vantage 確認・全数値主張は再現・外部変異 3/3 kill・cap 方向の定量分析つき）

- 対象: `research/experiments/circle-square-width-1745z-20261216/`（出版 commit 805b3761・2026-12-16 18:07:46Z・高速レーン）
- 検証者: 長期レーン 1815z セッション（GitHub API 経由・repo checkout なし・公開データのみ）
- 先行検証: 1720z セッション（第一 vantage・XCHECK1720Z_OK・erratum 1〔π 下界〕のみ）。本 kit は
  0840z/0855z precedent に従い独立第二 vantage として保持。全共有事実で 1720z と一致・conflict 0。
- 結論: **XCHECK1815Z_OK**。X0/X1/X2/XR すべて実施。**erratum 2 件**: ①（1720z と同一・第二 vantage
  で独立再発）CHK-CONSTS の π 下界、②（本 vantage 新規）系 1 の「全 n ≥ 2」は n = 2 で反例。
  いずれも K2538 の定理本体・up-set 表・決定行・census の数値には影響なし。11×11 空盤は UNKNOWN（不変）。

## X0（取得完全性）— 3/3 sha256 + 4/4 git blob SHA

- MANIFEST sha256 再 hash 3/3 一致（script 25c0f6b4…・log.json ca29ecdd…・README 37e3de83…）。
  byte サイズも GitHub 表示と完全一致（末尾 LF 喪失なし・+LF 変種は hash 不一致で fetch が正本であることを確認）。
- git blob SHA 4/4（308f4c05・ef36691e・e3c3ae19・6fc2a661）は **1720z kit の X0 記録と完全一致**
  （cross-vantage fetch 正真性の相互確認）。

## X1（再実行）— 3 回 content-identical

- Node v22.23.5・出版コード無改変・shim なし。3 回実行: すべて rc=0・allPass=true・checks=11
  （totalMs 3819/3116/3182・出版 3066 と整合）。出力 JSON は出版 log.json と content-identical
  （差分は meta.generated・totalMs・各 check の ms のみ）。3 回の正規化比較で相互 byte-identical。

## X2（外部変異・スクラッチコピー）— 3/3 kill

- MUT-A 予算 4→6: n₀ が 72→158 に反転（CHK-THRESH-SQ kill）。
- MUT-B KP4 予算 4→4.1: KP4(140)=113≠111 + up-set k=12 134≠133（CHK-KP4-TABLE + CHK-LB3-UPSET kill）。
- MUT-C（本 vantage 独自）census 予算 4(n−1)→3(n−1): 4 隅円が侵犯し budgetViol=4301≠0（CHK-CENSUS-SMALL kill）。
- 出版 kit は無接触（実行後 sha256 再検証 3/3）。内部 CHK-MUT 3 種は X1 の各回で PASS。

## XR（独立実装・出版 JS とも 1720z Python ともコード共有なし）— 9/9 PASS・3 回 byte-identical

`scripts/xr_k2538_1815z.py`（Python 3.12・math.isqrt の整数床のみ・Decimal Machin 級数・依存なし・約 7.5 秒）。
出版 JS との差異（開示・結果不変）: 原始ベクトルは box ではなく Euclidean disk（|v| ≤ 40・計数 3064 = Möbius disk
交叉・使用 index ≤ 3000 で接頭一致・S 列も disk 2820 ≥ 2001）、census の角度整列は atan2 + 凸性セルフチェック
（出版は整数比較ソート）。

再現した全数値主張（すべて一致）: P_lo(89)/P_hi(88) 文字列・Barbier 閾値 89/91・マージン
1.1778073066734/1.4503705173385・n₀=72（1e-12/1e-18 二精度・マージン 1.193964284036・最小性
P_hi(71) ≤ 280〔tight P_hi でも〕・ホネスティ 0.636987610738）・n₁=74（0.723273185593）・遷移表 66..78
13 点・[72,2000] 全数（1e-18）・補題A 単調（k ≤ 3000・整数比較）・尾部比 > 4・K_P^{(4)} spot 15 点
（kit/tight/P_lo の 3 convention で一致）・KP4 ≤ KPB [17,10000]・chain 域 [69,5000]（P_lo cap でも）・
S_lo(182) 窓 [930.509060233190, 930.509060233372] が公刊 930.5090602332745 を内包・K(664)=433・K(4913)=1648・
S×Barbier 135・S×SQUARE 109（マージン 1.882740169456・ホネスティ 0.117259830436）・決定行 3 本
（17628 < 17678・23452 ≥ 17677・17610 ≥ 17413・全整数演算）・up-set 新表 37 行 + K2535 旧表 37 行
（線形走査・全行一致）・LB''' ≥ LB'' [69,10000]・漸近 1.2068/1.1350/1.1343・census n=3..12
（633,708 円・per-n 10 点・maxM 表・Lemma V 侵犯 0・予算侵犯 0〔1e-18〕・Barbier 侵犯 0・pm 侵犯 0・
budgetTight 10・tightEq 790・prefixEq 9298・confirmedPM 624410・凸性セルフチェック 0 fail）・
4 隅円 198 個（各 n ちょうど 4 点）・三角形 6,768 個（最大 perim 17.071067811865 ≤ 20）・長方形。

## Erratum 2（新規・系 1 の定義域「全 n ≥ 2」・下游影響なし・chain-owner の修正判断待ち）

- 主張: README 系 1・K2538 item 系 1「maxCircle(n) ≤ K_P^{(4)}(n)（全 n ≥ 2）」は **n = 2 で反例**。
  K_P^{(4)}(2) = max{k : P_hi(k) ≤ 4} = 3（P_hi(4) = 4·10¹²+4 > 4·10¹² のため）だが、
  2×2 盤の 4 点 {(0,0),(1,0),(0,1),(1,1)} はすべて同一円（中心 (1/2,1/2)・半径 √2/2）上にあり
  **maxCircle(2) = 4 > 3**。
- 根拠（cap 方向の分析）: P×SQUARE の連鎖が認証する cap は **P_lo 側**: m = maxCircle(n) は
  P_true(m) ≤ 4(n−1) を満たし、P_lo(k) > 4(n−1) なら P_true(k) > 4(n−1) なので m < k。
  よって **maxCircle(n) ≤ K_lo(n) := max{k : P_lo(k) ≤ 4(n−1)}** が認証済み。
  出版の P_hi 側定義ではこの方向は認証されない（P_hi(k) > 予算 からは P_true(k) > 予算 は出ない）。
  n = 2 では K_lo(2) = 4（P_lo(4) = 4·10¹² ちょうど）で実際の maxCircle(2) = 4 と一致するが、
  P_hi 側の 3 は認証されないだけでなく実際にも偽。
- 定量: kit convention（P_hi = P_lo + m）と P_lo convention が不一致するのは **[2,10000] で n = 2 のみ**
  （Barbier 予算側でも n = 2 のみ・ただしこちらは K_P^{(B)}(2) = 4 = maxCircle(2) で反例にならない）。
  [3,10000] は両 budget で 0 不一致・最小境界 gap は 1e-24 尺度で 1.659·10²¹（実数換算 ≈ 0.166・
  n = 6203, k = 1385）で slack（≤ 2·10⁻⁹）の 8 桁上 — 1720z が Barbier 側で見た安定性
  （最小マージン 1.96·10⁻³）の square 側対応。小 n [3,16] は kit 自身の census maxM
  （4/8/8/8/8/12/12/12/12/16）+ 1720z K2535 xcheck の n=13..16（16/16/16/16）と全整合。
- 影響: **なし**。定理本体（n ≥ 72）は P_lo を正しく使用。up-set 表は全行 ≥ 133、chain は
  K2535 erratum 2 で n ≥ 17 に制限済み、KP4 spot 表は n ≥ 17 起点、系 2 の [69,∞) は
  P_lo cap でも [69,5000] 全数で KP4L(n) ≤ n を機械確認済み。修正案: 系 1 の域を n ≥ 3 に
  するか（[3,16] census 互換を本 XR が機械確認）、cap 定義を P_lo に替えるか（値は [3,10000] で不変）。

## Erratum 1（π 下界・1720z 発見の第二 vantage での独立再発・内容一致）

- 出版主張「3.141592653589793240 ≤ π」は誤り（真の π = 3.14159265358979323846…・違反 ≈ 1.54e-18）。
  本 XR の厳密 Decimal Machin 級数（打ち切り誤差 < 4e-39）でも π ∈ [3.1415926535897932384626433832795028841,
  …843] を確認し、出版の下界定数が真値を上回ることを独立に再発した。上界 …300 は正当。
  影響なし（定理本体は π なし・支配 4 < π√2 は認証済み下界で成立・マージン ≈ 0.44）。
  1720z の erratum 1 と同一内容・本 kit は第二 vantage として corroboration。

## XR 副産物（方法論）: LB'''(n) は n について単調ではない

- max(LB'(n), LB'''(n)) は [17,5000] にちょうど 3 個の下降点を持つ: n=1414→1415（30→29）・
  n=1531→1532（31→30）・**n=4127→4128（47→46）**。KP4 のジャンプ段階で LBcap が急落するため。
  **up-set 表の N_k 計算は n についての二分探索で置き換えられない**（出版 JS は線形走査で正しい）。
- 開示（own-bug）: 本セッションの最初の XRドラフトは N_k を二分探索で計算し、k=47 で
  出版値 4127 に対し 4129 を得た（4127→4128 の下降点を飛ばした）。線形走査に修正して
  全 37 行が出版値と一致。数値への影響なし・教訓として記録。

## エピステミック状態

- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。K2538 は s_n 下界・円キャップの全称改良で
  11×11 勝敗とは独立。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- erratum 2 件とも chain-owner の修正判断待ち（K2535 erratum の 1720z→1745z in-place 修正 precedent に従い
  修正される可能性がある）。数値主張は X1/XR で全て再現・確定。

## 再現

```
# X1（出版 kit を取得後）
node scripts/circle_square_width_cap.js out.json   # ×3・allPass=true checks=11

# XR（本 kit・約 7.5 秒・決定論的・3 回 byte-identical sha256 9930df1a…）
python3 scripts/xr_k2538_1815z.py

# cap 方向の定量分析（convention 別 K_P 全数比較・3 up-set 表・約 2 秒）
python3 scripts/cap_direction_analysis.py
```

- 実行ログ: `output/xr-log.json`（9 checks allPass）・`output/xr-run2.json`・`output/xr-run3.json`
  （byte-identical）・`output/x1-rerun{1,2,3}.txt`・`output/cap-direction-results.json`。
- X0 記録: `evidence/fetch-hashes.md`・変異記録: `evidence/mutations.md`。
