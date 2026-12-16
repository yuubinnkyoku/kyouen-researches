# K2533 キット第三者 xcheck（circle-primitive-direction-cap・1620z長期レーン）

日: 2026-12-16・長期レーン（1620z セッション・16:21Z 開始）。
対象: `research/experiments/circle-primitive-direction-cap-1615z-20261216/`
（K2533・出版 16:17:45Z・commit de966135）。**結論: XCHECK1620Z_OK（全層 PASS・erratum 0）**。

出版済みデータのみで実施（repo checkout なし・mount 不使用・PC 到達不可）。
独立実装は README/K2533 項目の数学的記述のみから構築（出版 verifier とコード共有なし。
log フィールド `snWindows` の意味解読のためのみ script 該当行を閲覧・開示済み）。

## X0: fetch 正本再hash（3/3 PASS・git blob SHA 3/3 一致）

GitHub API fetch → git blob SHA 照合（sha1("blob <len>") ローカル計算）:
script `2154dba2…`・log.json `106fd150…`・README `8f4a045c…` すべて repo 側と一致。
sha256 再hash も MANIFEST 3 エントリ完全一致（script `838302c9…`・log `f0c9a16e…`・
README `668b0271…`）。

**教訓（fetch 経路の 1 バイト欠落）**: 4 ファイル中 3 ファイル
（script・README・MANIFEST）は fetch テキスト化で**末尾改行 1 バイトが欠落**
（repo 側は LF 終端・log.json のみ終端改行なしで最初から byte-exact）。
blob SHA 不一致で即検出→復元→再照合。MANIFEST 再hash の前に git blob SHA 照合を
挟むことで欠落と MANIFEST 誤記を区別できる（本件は MANIFEST は正しく fetch 経路の
喪失だった）。

## X1: 出版 verifier 3 回再実行（byte-identical PASS）

Node v22.23.5 で 3 回実行（rc=0×3・stdout 要約 3 回同一 md5 `726b9ad1…`）。
生成 log.json は出版 log.json と **byte-identical（md5 `ee9c63e968720d42c0abc7085820d0e8`・
README 主張と一致）**。出版キットは script が `../output/log.json` に書くため
output/ dir の作成が必要（初回 ENOENT を観測・スクリプト自体は無傷）。

## X2: 主張と log の照合（全 PASS）

- 41 チェック allPass・閾値 4 本（b·n 規約 118/184・b·(n−1) 規約 116/182）・
  honesty（117/183/115/181）・margins・`totalCircles=633708`・`maxM=16`・
  `tightEq=790`・`prim=129232`/`all=212520`・変異 6/6・`snWindows` 40 行・
  lbCross 8 点（117:10・118:11・162:11・163:12・664:17・4492:31・4493:32・4913:32）・
  `snNewExactTable`（12→163・16→453・他 K2532 と同一）・`snImprovedRows`
  （k=12: 164→163・k=16: 454→453）すべて README/K2533 記載と一致。
- **X2-外部（公刊キット間 provenance）**: K2532 キット（circle-svsum-cap-1540z）の
  `n0=182`/`n1=184`/`sWindowAtN0=[930.50906023319, 930.509060233372]`/
  `budgetAtN0=928.5807730839873`/N_k 表 13..40 と、K2529 キット
  （circle-chordbudget-cap-1535z）の `n0=664`/`Dstar=507/64`/
  `minF0=7159223977561343/10783042523136`/`uniqueCirclesTotal=633708`/
  `budget=122901/23956` がすべて K2533 log の再現主張と一致。

## XR: 独立再実装（README 数学記述のみから・Python/Fraction・全 PASS）

`scripts/xr_core.py`・`scripts/xr_exh.py`・`scripts/xr_extra.py`（出版 JS とコード共有なし）。
数値判断はすべて厳密: 有理数は Fraction・平方根和は整数スケール区間
（isqrt 下方丸め・s=64bit から不定時 4 倍エスカレーション）・
和の等号は squarefree 正規化による代数的同一性判定。

- **定数**: b = 2·(355/113)·(577/408)·(153/265) = 122901/23956（厳密）。
  π < 355/113 は自前 Machin 型証明書（atan(1/5)・atan(1/239) 交代級数の
  Fraction 剰余評価）で証明。√2 < 577/408（577² > 2·408²）・
  √3 > 265/153（265² < 3·153²）は整数一行検査。
- **列挙**: box [−230,230]² で原始 129,232 本・全体 212,520 本（log と完全一致）。
  r₂ 約数公式交叉（m ≤ 2000）・Möbius 原始表現数交叉（m ≤ 2000）とも一致。
  半径 230 円内原始本数 101,096 ≥ 10⁵ で n ≤ 10⁵ 域の P(k) は完全域。
  `primitiveLengthsUpTo61`（120 エントリ）と完全一致。
- **閾値（厳密・8 本とも一致）**: n0P=118（honesty: P(117) ≤ b·117）・
  n0Pm1=116（P(116) > b·115・P(117) > b・honesty: P(115) ≤ b・114）・
  n0S=184（honesty: S(183) ≤ b·183）・n0Sm1=182（honesty: S(181) ≤ b·180）。
  マージン float は出版値と 10⁻¹³ 一致（marginP118 = 2.3050622528509166 vs
  出版 2.3050622528509215 等・P(118) = 607.678…・b·118 = 605.373…）。
- **補題A**: P(k)/k・S(k)/k の広義単調を全列挙域（129,232/212,520）で確認。
  P は真に増加も確認。全称傍証: [118,10⁵] で b·n・b·(n−1) 両規約 0 侵犯・
  NM1-WIDE [116,2000] 0 侵犯・境界の厳密検査（P(116)>b·115・P(2000)>b·1999・
  P(10⁵)>b·10⁵）。補題A と P(118) > b·118 の厳密成立の合わせで
  maxCircle(n) < n（全 n ≥ 116）の証明チェーンを独立実装で確認。
- **LB' 表**: LB'(n) = min{k ≥ 4 : n²−k ≤ C(k,3)(n−3)} を自前実装。
  N_k（k → min n ≥ 17 with LB' ≥ k）は 7→17・8→32・…・**12→163**・…・16→453・…・
  32→4493 まで snNewExactTable と完全一致。K2532 Nk 表（13..40）と 13..32 が
  完全一致・N_12 のみ 182→163 改善・k=16 の旧複合表 454→453 も再現。
  奇数 163..181 の 10 個は LB' = 12（旧 safe 11 → exact 12 の改善を確認）。
  lbCross 8 点・`snWindows` 40 行（n² − C(k,3)n + 3C(k,3) − k ≤ 0 の整数解窓の
  独立導出・k=44 [3,13241] を含む）も完全一致。
- **K2529 グリッド交叉**: F_n(D) = (355/113)(D+577/816)² + (122901/23956)·n/D
  （D = k/64・k ∈ [256,896]）の n=664 グリッド最小値が
  **7159223977561343/10783042523136 @ D* = 507/64** として公刊有理数と完全一致
  （Fraction 厳密計算）・n = 600..663 の正直性（min F_n ≥ n）も再現。
- **K2532 交叉**: S(182) = 930.5090602332745（自前計算・K2532 公刊窓
  [930.50906023319, 930.509060233372] に内包）・b·181 = 928.5807730839873
  （K2532 公刊値と桁まで一致）。
- **小盤全列挙（XR-exh・最重要）**: n = 3..12 の全円を三重ループ整数外接円キー
  （正規化 (ux, uy, D) + 既約 r²）で独立列挙。**per-n 円数 34/223/997/3402/9141/
  21665/46390/90874/167539/293443・計 633,708・maxM 4/8/8/8/8/12/12/12/12/16
  がすべて出版値と完全一致**。各円で弦ベクトル相異（侵犯 0）・有向方向相異
  （侵犯 0・cross=0 かつ dot>0 の衝突判定を整数演算で）・予算 Σ|v| ≤ b·n
  **および b·(n−1)**（両規約で侵犯 0・b·(n−1) は本キット追加の強い側）・
  P(m) ≤ Σ（侵犯 0・**tightEq = 790 は出版値と完全一致**・squarefree 正規化に
  よる代数的等号判定）・S(m) ≤ Σ（侵犯 0）。**新規観測: S 側の等号も
  790 件（P 側と同数・等号円はすべて m ≤ 8 と推定される構造的帰結）**。

## MUT: 外部変異 3/3 検出（出版キット無接触・scratch copy）

- m1: `n0P === 118` pin を 117 に改変 → CHK-THRESH-P-PIN fail・rc=1。
- m2: `B_NUM = 122901n` を 122900n に改変 → CHK-CONST-B + CHK-K2529-CROSS-MIN
  fail・rc=1。
- m3: `totalCircles === 633708` を 633707 に改変 → CHK-CIRCLE-EXH-COUNT-K2529
  fail・rc=1。

（出版キット自身の内部 CHK-MUT 6 種は X1 の再実行で PASS を確認済み。）

## エピステミック状態（慣例開示）

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。M(n)=n（全 n ≥ 17）は
  K2533 の全称数学定理であり 11×11 の勝敗とは独立（11×11 は有限盤・
  M(n)=n プログラムの直接の対象外）。
- 定理は全称命題で、有限実験（全列挙・合成対照・universal corroboration）は
  corroboration のみ。証明チェーン（補題V・B は K2486/K2529 から引用・
  補題P・A は初等）のうち計数側（P・A・閾値）を本 xcheck が独立実装で確認。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- mount 不使用（scheduled task・PC 到達不可）。全入力は GitHub API fetch の
  公開データのみ。
- 並走活発（push 直前 HEAD 再取得・fetch-back git blob SHA 照合）。

## ファイル

- `scripts/xr_core.py`・`scripts/xr_exh.py`・`scripts/xr_extra.py`: 独立実装
- `output/xcheck-results.json`: 全層の結果統合
- `evidence/fetch-hashes.txt`: X0 の hash・blob SHA 記録
- `evidence/x1-rerun.md`: X1 の 3 回実行記録
- `evidence/mutations.md`: MUT 3 種の詳細
- `evidence/k2532-k2529-cross.md`: 公刊キット間 provenance 照合
