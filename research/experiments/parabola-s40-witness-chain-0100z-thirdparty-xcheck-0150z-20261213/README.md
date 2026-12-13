# parabola-s40-witness-chain-0100z thirdparty xcheck 0150z

2026-12-13 0150z 長期レーンセッションによる 0100z 高速レーンキット
`parabola-s40-witness-chain-0100z-20261213/`（W40/W41/W42・s(40)..s(42) ≤ 10・
43 の Hamming≤4 不在・K2220 単調性精密化）の第三者検証。

検証者: 0150z 長期レーン（0100z レーン・出版キットとコード共有なし）。
**XCHECK-0150Z OK**（全軸 PASS・下記参照）。

## 検証軸と結果

### X1 輸送 pin（44/44 byte-exact）

出版キット全 44 ファイル（README・scripts 19・output 24）を GitHub から
取得し sha256 を出版 MANIFEST-sha256 と照合: **44/44 byte-exact・0 不一致**。

### G 幾何 grounding（独立・新規軸）

0100z キットの述語は零和（t1+t2+t3+t4=0）で禁止クアッドを定義する。
本検証はその幾何的正当性を放物線 (t, t²) 上で直接機械検証した
（整数 Bareiss 4×4 行列式・行スケール [x²+y², x, y, 1]・出版コードと無共有）:

- G1: [-45,45] で 3 点共線の放物線点組は存在しない（直線は放物線と
  高々 2 交点・全ペア走査で確認）。
- G2: 3 点を通る円と放物線の第 4 交点は t4 = −(t1+t2+t3)。[-45,45] の
  全 3 点組について t4 が盤内かつ相異なるとき 4 点が実際に共円
  （det=0）であることを全走査: **79,680 quadruples・det 不一致 0**。
- G3: 小盤 [-20,20] では 4 点部分集合の全走査で det=0 ⟺ sum=0 が
  完全成立（sum0&det0=1714・sum0&!det0=0・!sum0&det0=0）。
- G1+G2 により全範囲で「共円 ⟺ 零和」が閉じる（det=0 の 4 点組は
  円か直線上にあり、直線は G1 で排除、円は G2 で零和完成点のみと交わる）。

### W 証人独立検証（独立 Python 実装 `scripts/indep_xcheck_0150z.py`）

- W40 = {−24,−15,−12,−4,−1,0,1,6,32,34}: 10点相異・安全（零和 4 部分集合
  なし・**かつ** C(10,4)=210 全クアッドの行列式 ≠ 0）・maxSat 再導出 = 40
  （一致）・盤 40 で飽和（各外点のブロック三つ組が実円 det=0 で確認）・
  盤 34..40 全被覆。
- W41 = {−24,−12,−11,−6,−3,−1,0,1,32,40}: 同様に安全・maxSat=41（一致）・
  幾何飽和・34..41 全被覆。maxAbs=40 で盤 40 にも飽和（C4・フィッティング
  補題の実例）。
- W42 = {−27,−20,−12,−6,−3,−1,0,1,37,41}: 安全・maxSat=42（一致）・幾何
  飽和・34..42 全被覆。maxAbs=41 で盤 41 にも飽和（C5）。
- コントロール: t39 は安全・盤 39 飽和・**盤 40 非飽和**（C1）・unsafe 集合
  拒否（C2）。
- 鳩の巣算術の独立再導出: k=8 は n≥32 で m−8 = 2n−7 > 56 = C(8,3) で
  先験的不可能・k=9 は n≤46 でのみ計数可能・n≥47 で s(n) ≥ 10。
- **帰結の独立再確認: s(34)..s(42) ≤ 10**（各 n を被覆する検証済み証人の
  存在を独立計算で確認）・s(40..42) ∈ {9,10}（9 点不在は主張しない）。

### M K2220 機械検証の独立再現（20 既知証人）

- (a) フィッティング下方飽和: **63/63 事例・0 違反**（出版カウントと一致）。
- (b) 盤端制限 T ∩ board(maxAbs−1) の飽和破壊: **20/20**・各証人の
  未被覆点数が出版 monotonic_check.txt と**全件一致**
  （4,6,7,20,3,3,10,5,7,4,22,8,6,5,6,6,21,6,10,9）。
- (c) はみ出し証人 maxAbs=maxSat: **4/20 = s1d, s1j, greedy32_17f0,
  greedy32_alias**（出版と一致）。
- maxSat 再導出: 出版 15 証人は pub 値と全件一致・貪欲 2 件は 32。

### E 出版エンジン再実行（輸送 pin 済み swapfast.mjs・別コンテナ）

- E1: calibrate.mjs 再実行が出版 calibration.txt と内容 byte-identical
  （15/15 OK・貪欲 2 INFO・s3_39 構造統計まで完全一致）。
- E2: エンドツーエンド較正（target 39・k=3・seed s2c37）再実行:
  **出版 maxSat=39 証人を再発見・scanned=7,156,680（node-exact）・
  found=1・ckpt 3 フィールドが出版 ckpt と byte-identical**。
- E3: **43 不在主張 k=3 フェーズ全行再現**: 出版 20 行（19 t 集合・
  pool:n40k3:s1b 行は s1b と t 同一）を全走査し **全行 found=0・
  scanned=9,859,080/行**（= 120×C(80,3) − K-unsafe スキップ 120）。
- E4: **43 不在主張 k=4 フェーズ全行再現**: 出版 20 行（19 t 集合）を
  全走査し **全行 found=0・scanned=349,385,190/行**
  （= 210×C(81,4) − スキップ 1,260）。
- E5: ヘッドライン n=40 k=3 全 17 種子掃引再実行: **scanned=132,238,920
  （node-exact）・found=1・W40 を s1b から再発見・found 行と ckpt が
  出版と byte-identical**。
- E6: 連鎖構成（target 41・k=4・seed W40）再実行: **W41 を combo 118 で
  再発見**（出版記録と combo 番号まで一致・found=1）。
- E7: 連鎖構成（target 42・k=4・seed W41）再実行: **W42 を combo 48 で
  再発見**（出版記録と一致・found=1）。
- 出版検証器の再実行: verify_witnesses_n40n42.py は出版
  verify_n40n42.txt と byte-identical・monotonic_check.mjs は内容
  byte-identical（出版ファイルにのみ node の stderr 警告 2 行が混入）。

### 再現しなかったもの（開示）

- 43 の k=5 掃引（chain4）は 0100z レーンが継続中の未完走査であり
  本キットの対象外（chain4_state.json は出版時点 si=0 ci=8）。
- run_n41k4.log / run_n42k4.log の全 progress 行（未完走の走査範囲記録）
  は再実行していない（E6/E7 が発見事実を再現・範囲記録は出版ログを
  輸送検証済み）。
- 2254z キット（s(34)..s(39) 証人連鎖）は本キットの対象外（2312z 幾何
  xcheck が既に全件追認済み・本キットの M 軸で maxSat 15/15 も再導出）。

## エピステミック状態

- **11×11 空盤は UNKNOWN のまま**・verdicts 不消費。本キットは放物線
  零和盤の局所結果の第三者検証であり標準ゲームの勝敗を変えない。
- s(40..42) ∈ {9,10}（下界=鳩の巣・上界=独立検証済み証人）。9 点不在は
  主張しない（k=9 完全探索は別レーン）。
- 43 の不在主張は「既知全 20 証人の Hamming≤4 近傍」限定（k=3・k=4
  フェーズの第三者全行再現済み・k=5 は継続中）。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。
- パソコン到達不可（scheduled task 実行）。

## ファイル

- scripts/indep_xcheck_0150z.py — 独立検証器（G/W/M/S 軸・純 Python・
  整数 Bareiss・出版キットとコード共有なし）
- scripts/seeds_xcheck_w.json — E6/E7・k=3 W40/W41 行用の補助 seeds
- output/indep_xcheck_0150z.txt — 独立検証器出力（ALL AXES PASS）
- output/xcheck_transcript_0150z.txt — 全軸の実行トランスクリプト
- output/rerun_ckpt_cal39.json / rerun_found_cal39.jsonl — E2 再実行記録
  （出版 ckpt_cal_n39_s2c37.json / found_cal_n39_s2c37.jsonl と比較）
- output/rerun_ckpt_n40k3.json / rerun_found_n40k3.jsonl — E5 再実行記録
  （出版 ckpt_n40k3.json / found_n40k3.jsonl と比較）
- output/rerun_43k3k4_summary.txt — E3/E4 全行の ALL DONE 行
- output/rerun_chain_rediscovery.txt — E6/E7 の WITNESS 行
