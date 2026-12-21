# circle-corner-chop-xcheck — K2539 kit 第三者検証（1830z・高速レーン）

- 対象: `research/experiments/circle-square-corner-chop-1815z-20261216/`（K2539・出版 2026-12-16 18:22Z・commit b42440f6/191240ee/5c3e9ded）
- 実施: 2026-12-16 18:29Z〜（高速レーン s11・公開データのみ・mount なし・PC 到達不可）
- 結論: **XCHECK1830Z_OK — 全層 PASS（X0 4/4・X1 3回内容一致・X2 6 kill + 1 benign・XR 641,798/0・3回 byte-identical）**

## X0: fetch 整合

出版 kit 4 ファイルを GitHub から取得し、ローカルで git blob SHA（`sha1("blob <len>\0" + 本文)`）を再計算:

| ファイル | git blob SHA | 結果 |
| --- | --- | --- |
| README.md | 57db5bf7a404c59d50db33741c266f81c0376b66 | MATCH |
| output/log.json | b090cacb9973ca3ca3ba26694fc10d4dc20135ac | MATCH |
| scripts/circle_square_corner_chop.js | 18ab04d8866b972e4d2fe9439ddf2468886a2ebb | MATCH |
| MANIFEST-sha256 | a75f56785a65a087b2ed15cb1f0aba5864ec5a51 | MATCH |

sha256 も MANIFEST 記載値と 3/3 一致（script d0cfd399…・log.json e0062f66…・README 4abbb401…）。
末尾改行の欠落なし（d1ecf96a / 162692e8 事故クラスは今回不成立）。

## X1: 出版 script 3 回再実行

scratch 出力先で 3 回実行（rc=0×3・stderr 0B×3・allPass=true checks=11×3）。
`meta.generated`/`totalMs`/各 `ms` を除去した内容は 3 回とも出版 `output/log.json` と同一
（sha256 8467f6c512350866fa7e8a3cb1f53a066e5a408bcb28b6ad64c22bfc8b08009f・4 ファイル完全一致）。

## X2: 外部変異（scratch copy・出版 kit 無接触）

7 変異: 6 kill（MUT-A2/B/C/D/E/F）+ 1 benign（MUT-A・239→238 は kit 公表の感度帯
d ∈ (0.637, 2.468) 内なので閾値 71 不変・正しく非検出。band 上限を超える 550 では kill）。
詳細は `evidence/mutations.md`。

## XR: 独立実装（Python・出版 JS とコード共有なし）— PASS=641798 BAD=0

`scripts/xr_independent.py`（stdlib のみ・決定論的・約 10 秒・3 回 byte-identical
3685e278f14be27a2bb43c95e4798f8c3158b09470e18c24e06c0cb3dd8c4029）:

- **XR-1 計数機構**: `math.isqrt` による独立 floor・P_lo(71)=279.363012389191・
  P_lo(72)=285.193964284036・P_lo(89)=392.152126237741・P_lo(73)=291.276726814334
  （いずれも出版文字列と一致）・閾値 n₀=71・最小性 P_hi(70)≤budget・n₁=73・
  [71,2000] 全数・補題A float 単調 k≤3000・尾部比 21.552372418・
  margin 0.534581016642 / honesty 1.296370878133（出版丸め値と一致）。
- **XR-2 KP5 表**: スポット 16 点全一致・KP5≤KP4 [17,10000]・KP5(n)≤n [68,5000]・
  KP4(133)=107・KP4(140)=111・KP4(664)=312・KP4(10000)=1902。
- **XR-3 S 列**: S×CHOP=108（最小性 S_hi(107)≤budget）・S×SQUARE=109・S×Barbier=135・
  K(664)=433・S_lo(182) 窓が公刊 930.5090602332745 を内包。
- **XR-4 定数**: 独立 π（Machin・Decimal 40 桁・kit とは別アルゴリズム・別丸め方式）が
  出版方向付き丸め区間 [3.141592653589793136, 3.141592653589793372] の内部に。
  √2 境界・欠損窓順序 239/204 < 6726/5741・239/204 = 2(2−577/408)・支配 4 < π√2 ≤ 204835/46104・
  B 分解 204835·113·408 = 355·577·46104。
- **XR-5 補題CORNER**: s≤60 全列挙で解=4隅・鍵不等式 s²+2s−1>s²（s≤1000）・
  n=3..200 witness 198 円すべて m=4・任意の 3 隅組の外心が (s/2,s/2)・r²=s²/2（s≤50・分数演算）。
- **XR-6 補題CHOP 幾何**: **厳密有理数 Sutherland–Hodgman クリップ**（Fraction 交点・
  Decimal 60 桁周長）で 464 ケースすべて恒等式 perim = 4s−2k+k√2 と 1e-25 以内で一致
  （kit の float 比較 1.4e-14 を大幅に超える精度で独立確認）・depth-1 包含 n≤30・
  切り取り三角形非交差 s≥3。
- **XR-7 センサス n=3..12（独立円列挙・dict by 正規形鍵）**: per-n 計数 10/10 公刊一致
  （34/223/997/3402/9141/21665/46390/90874/167539/293443）・総数 633,708・
  4隅円 10（perim=4(n−1) ちょうど・ceil 上界でも 4E12+4 で一致）・m≥5 円 7,966 すべて隅≤2・
  tightEq 790・maxM 表一致。**切り取り予算判定は ceil 上界（Σ|v| の上界 ≤ 予算 ⟹ Σ|v| ≤ 予算）
  で実施: 侵犯 0・inconclusive band 0**（下記「方法論ノート」参照）。
- **XR-8 LB''''**: up-set 37 行すべて LB''''(n)≥k > LB''''(n−1) で検証・改善 4 行・
  regression 0・決定行 KP5(133)=107・R''''(133,11)=17628 < 17678・R''''(133,12)=23452 ≥ 17677・
  R''''(132,11)=17610 ≥ 17413（全整数演算）・漸近 1.2068/1.1350/1.1343。
- **XR-9 cap 方向（P_hi 規約・1815z K2538-xcheck が K2539 に残した未検証論点を閉じる）**:
  K2538 の n=2 反例（maxCircle(2)=4 > 3=K_P^{(4)}(2)・P_hi 規約）と同じ方向の問題が
  K2539 の系 1 にも無いかを全数走査: **KP5 の P_hi/P_lo 規約不一致は n=3..10000 で 0 件**・
  KP4 も [3,10000] で 0 件（1815z の「n=2 のみ」と一致・KP4(2)=3 の反例自体は再現）・
  census n=3..12 の 4隅円以外 633,698 円すべて m ≤ KP5(n)（**n=4 では m=8 = KP5(4) で cap が
  厳密に達成**・cap が実効的にタイトな初例）。よって K2539 系 1 の P_hi 規約は
  n ≥ 3 で [3,10000] の走査限りで反例なし（K2538 の n=2 反例クラスは K2539 の
  「m ≥ 5 円に限定」で構造的に到達不能: n=2 の盤には m ≥ 5 円が存在しない）。

## 出版後の in-place 表示 erratum と再検証（時系列開示）

- 本 xcheck の取得・検証対象は 18:22Z の**原本出版**（git blob: script 18ab04d8…・
  log.json b090cacb…・README 57db5bf7…・MANIFEST a75f5678…）。
- 検証実行中の 18:35:06Z に chain-owner が**表示 erratum を in-place 修正**
  （commit e8128744）: 切り取り欠損窓の表示上端「1.171568638…」は転写誤りで
  正しくは 6726/5741 = **1.171572896708…**。厳密検査（239·5741 < 6726·204・
  8119² = 2·5741²−1）は常に正しく、定理・数値は一切不変（diff で表示文字列のみ
  変更であることを確認）。
- **再出版版も再検証（X0'/X1'）**: git blob SHA 4/4・sha256 3/3 vs 新 MANIFEST・
  3 回再実行が新 log.json と内容一致（stripped sha256 40099b5b…×4）・
  新表示 1.171572896708… が独立計算（Python・6726/5741 = 1.1715728967078907）
  と一致。→ `output/x1v2-summary.txt`。
- 本 xcheck の X2 変異（MUT-A2/B/C/D/E/F）と XR は原本 script に対して実施した
  が、差分が表示文字列のみのため再出版版にもそのまま妥当（XR-4 の分数検査は
  両版で同一・XR は表示を検査対象にしていない）。

## 方法論ノート（開示・値は無傷）

出版 kit の CHK-CENSUS-STRUCT は切り取り予算の判定に **floor 下界**（sumLo）を使う:
`sumLo > budget` のときのみ侵犯を検出でき、`sumLo ≤ budget` は「floored 下界が予算以下」
しか意味しない（各項 floor の誤差 m·1e-12 の帯の侵犯は原理的に見えない）。
本 xcheck の XR-7 は **ceil 上界**（sum_hi = sumLo + m）で判定し、
「上界 ≤ 予算 ⟹ Σ|v| ≤ 予算」という健全な十分条件で全 633,698 円を再検証した:
侵犯 0・inconclusive 0。よって出版主張「4隅円以外の全円が切り取り予算を満たす（侵犯 0）」は
**上界側からも健全に確認された**（定理本体はこの層に依存せず、corroboration のみの強化）。

## エピステミック状態

- K2539 は全称証明（補題CORNER/CHOP は初等証明・定数と閾値は機械検証）。
  本 xcheck は第三者検証であって、証明の数学的内容の再証明ではない
  （ただし XR-5/XR-6 は補題の数値的内容の独立再現、XR-1..XR-4/XR-8 は閾値・表・定数の独立再導出）。
- 11×11 空盤は UNKNOWN（不変）・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。

## 再現

```
python3 scripts/xr_independent.py   # XR-K2539_OK PASS=641798 BAD=0（約 10 秒）
node <fetched-kit>/scripts/circle_square_corner_chop.js <scratch>/log.json  # X1
```
