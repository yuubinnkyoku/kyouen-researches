# circle-svsum-xcheck-1605z-20261216 — K2532 キットの第三者 xcheck

対象: `research/experiments/circle-svsum-cap-1540z-20261216`（K2532・短ベクトル和による
Jarník 円上界の改良・閾値 664→182・M(n)=n 全称範囲 [17,136]∪[182,∞)・奇数 open [137,181] 23 個）。
長期レーン 1605z セッション（2026-12-16）による第三者検証。**公開データのみ**（mount 不使用・
scheduled task で PC 到達不可）。fetch 時点の main HEAD = 9b00ed3b（15:59:01Z）。

## 結果: XCHECK1605Z_OK PASS=11 BAD=0（driver 出力は output/xcheck-summary.txt）+ XR 29/29

### X0: fetch integrity / MANIFEST 再hash — 3/3 PASS

出版 3 ファイル（README.md・output/log.json・scripts/circle_svsum_cap.js）を GitHub から fetch し
sha256 再計算 → MANIFEST-sha256 と全件一致（e2836ed1… / 90d28305… / 0de730dc…）。
バイト数も GitHub 報告値と一致（7,675 / 4,240 / 24,223）。64KB 超ファイルなし・切り詰めなし。

### X1: 出版 verifier 3 回再実行 — 出版 log.json と byte-identical

`node scripts/circle_svsum_cap.js` を 3 回実行（rc=0×3）。各出力が出版 output/log.json と
`cmp` で byte-identical（sha256 90d28305… × 3 回 + 出版版）。checkCount=2301・allPass=true。
依存なし・決定論的・各回約 3 秒（node v22.23.5）。

### X2: 外部変異 5 種 — 5/5 kill（output/mutation-results.txt に正確な失敗チェック名）

| 変異 | 内容 | kill 地点 |
|---|---|---|
| MUT-A | π 定数 355/113 → 354/113 | CHK-PI |
| MUT-B | 予算分子 +10000（→ 6268951/1221756） | CHK-CONST-budget |
| MUT-C | 殻 s=25 を列挙からのみ除去 | CHK-SVEC-total (2808 != 2820) |
| MUT-D | isqrt を +1n オフセット | CHK-SELF-1 |
| MUT-E | 交叉主張 N_13 期待値 218 → 217 | CHK-SN-cross-13 |

開示: MUT-E の失敗メッセージのテンプレート文字列は元の "218" を表示のまま含む（比較は改変後の
217 に対して実施され kill された）。変異はすべて scratch copy で実行・出版 kit は無接触。

### XR: 独立実装による主張の再導出 — 29/29 PASS・3 回 byte-identical

`scripts/xr_independent.js` は本 xcheck のために新規に書いた実装で、出版 script とコードを共有
しない（殻の r2 直接数え上げ・ビットごとの isqrt・独自 Leibniz 境界 arctan（項数 K=60/30 vs
kit の 40/20）・有理数加算も別実装）。確認事項:

- 殻 299・総ベクトル 2820（独立 r2 数え上げ + 全数え上げ二重ループの一致）
- b = 122901/23956 既約（gcd=1）・2·355·577·153/(113·408·265) と等値・K2529 BUD
  （62679510/12217560）と等値・√2<577/408・√3>265/153（二乗比較）・π<355/113（独立実装）
- **閾値を二精度で確認**: P=10^12 と P=10^18 の両方で n₀=182・n₁=184・[182,2000] 全数
  break なし・最小性 S_hi(181) < b·180・尾部 S_lo(2000) > b·2000（有理境界の丸めが
  閾値判定に影響しないことの独立確認）
- N_k（k=12..40）全 29 値が出版表と一致（N_12=182・N_17=558・N_40=9137 など）・
  LB'(664)=17・LB'(4913)=32・up-set 穴 0
- K(664)=433・K(181)=181・K(4913)=1648（独立二分探索）・既知 maxCircle 値（n=3..12・26..33）
  で下から突き破らない
- 補題A 数値補強 kmin=4・certified=2597（出版値と一致）
- 奇数 open [137,181] 23 個・スポット n=2001..10⁶ すべて成立（独自動的殻列挙）

3 回実行 byte-identical（sha256 4d7667eb…）。実行: `node scripts/xr_independent.js`。

## ERRATUM（第三者記録・prose のみ・データ無影響）

対象 kit の README.md「関連」末尾は **「K2530（本結果の knowledge 項目）」** と記載するが、
本結果の knowledge 項目は **K2532**（research/knowledge/items/K2532-circle-shortest-vector-sum.md・
同一 commit 9b00ed3b で push 済み）。K2530 は並走「丸130」レーンの sixer 算術欠損則の項目
（commit b6ae8eeb）。README の参照は 1540z セッション開示の再採番（K2530/K2531 取得済み →
K2532）より前の文言。kit 本体の修正は出版者判断（本 xcheck は無接触）。

## エピステミック状態

- K2532 は全称証明（構造補題は初等証明・定数と閾値は BigInt 有理数機械検証）。本 xcheck は
  閾値・表値・定数の第二 vantage を確立したもので、主張の内容を変更しない。
- **並走更新の開示（push 直前の HEAD 再取得で発見）**: 1615z セッションが K2533
  （原始方向接頭和・commit de966135・16:17:45Z）を出版し、閾値を 182 → 116 に改善した
  （M(n)=n は全 n ≥ 17 で確定・奇数 open [137,181] 完全消滅）。これにより本 xcheck の
  対象である K2532 の閾値 182 は最新ではなくなったが、K2532 は proved theorem として
  そのまま成立し（K2533 は K2532 の構造を継承）、1615z セッション自身も K2533 kit 内で
  K2532 の閾値値を独立再現している（CHK-THRESH-S-NM1）。本 xcheck はそれとは独立の
  第二 vantage（X0/X1/X2 の全層と二精度 XR・N_k 全表・K(n) 表・erratum は本 xcheck が独自）。
- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）・mount 不使用。

## ファイル

- `scripts/xcheck_circle_svsum_1605z.sh` — X0/X1/X2 driver（XCHECK1605Z_OK PASS=11 BAD=0）
- `scripts/xr_independent.js` — 独立実装（29 チェック）
- `output/xcheck-summary.txt` — driver 実行記録
- `output/xcheck-run{1,2,3}.txt` — 出版 verifier 再実行出力（出版 log.json と byte-identical）
- `output/xr-run{1,2,3}.json` — XR 出力（3 回 byte-identical）
- `output/mutation-results.txt` — 変異 5 種の正確な kill 地点
- `evidence/fetch-record.json` — fetch・hash・結果の全体記録
