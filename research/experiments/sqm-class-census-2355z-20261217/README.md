# 平方M類センサス（全残差類）— sqm-class-census 2355z 2026-12-17

高速レーン 2355z。知識ファイルのレジューム③「120 loophole の理論化（平方M軸対称・
K2572/K2573 failure 構造との接続）」に対応する、平方M（M = m², m ≤ 200000）クラスの
全残差類センサス。既知の平方M witness は q0=30（901²）と q0=120（19729²）のみだった
→ 全 q0 ∈ [1,200]・全残差類 w0 ∈ [0,q0)² で sqMin(q0) =（平方M類の ncut5 最小値）を
完全列挙し、first(q0) との関係を定量した。

## 主結果

1. **sqMin(q0) 表（200 分母・完全有限列挙）**。
   メイン域: q0 ∈ [1,200] 全残差類、m ≤ 50000（M ≤ 2.5e9）。447,632 個の原始 ≥5 類を
   列挙。ディープ域: オープン 4|Q 7 分母 {168,176,180,188,192,196,200} は
   m ≤ 200000（M ≤ 4e10）まで延長。**全既知 first に対し sqMin ≥ first（違反ゼロ）**。
   出力: `outputs/census.json`（全勝利類に点列付き）・`outputs/sqmin-table.json`。

2. **平等集合 {7, 8, 17, 30, 31, 40, 49, 120}（8 分母）**。
   sqMin(q0) = first(q0) ⟺ first(q0) が平方M部分族だけで達成可能、が確定した分母。
   30・120 は既知（出版 witness が平方M）。**7, 8, 17, 31, 40, 49 の 6 分母が新規**
   （m = 65, 65, 325, 1025, 1769, 2501。すべて size-5・軸類・D4 軌道 1 本）。
   例: q0=7, m=65, w0=(0,5), ncut5=19=first(7)。点列（原点平行移動）:
   [[0,0],[0,16],[7,-1],[7,17],[14,8]]。

3. **オープン 4|Q 7 分母への初の認証済み first 上界**（ディープ域・witness 付き・
   独立検証済み・すべて size-5・D4 軌道 1 本）:

   | q0 | first(q0) ≤ | m | M = m² | w0 | 備考 |
   |---|---|---|---|---|---|
   | 168 | 337 | 31705 | 1,005,207,025 | (121,0) | M ∈ (1e9,2e9] = 1945z スラブ内 |
   | 176 | 353 | 36305 | 1,318,053,025 | (49,0) | 同上 |
   | 180 | 811 | 87061 | 7,579,617,721 | (59,0) | |
   | 188 | 1223 | 114985 | 13,221,550,225 | (71,0) | |
   | 192 | 917 | 89305 | 7,975,383,025 | (167,0) | |
   | 196 | 1391 | 144625 | 20,916,390,625 | (23,0) | |
   | 200 | 1816 | 195857 | 38,359,964,449 | (185,32) | **非軸**勝者（初観察） |

   168/176 の勝者 M は 1945z レーンのスラブ走査 (4e8,2e9] の範囲内 →
   **minM(168) ≤ 1,005,207,025・minM(176) ≤ 1,318,053,025** が本キットで認証。
   さらに 168/176 とも (4e8,1e9] に平方M類ゼロ（mRangeHit.to1e9=0）。
   並走レーンが 1e9 を超えて未ヒットなら次ヒット候補はこの平方M類。

4. **未発表 25 分母への初の first 上界**（奇数 101..199 のうち 18 分母 + 上記 7 分母）。
   例: q0=113 ≤ 259（m=14705）, q0=119 ≤ 247（m=14645）, q0=127 ≤ 259（m=16385）,
   q0=161 ≤ 327（m=26245）, q0=167 ≤ 343（m=28565）, q0=199 ≤ 403（m=40001）。
   全リスト: `outputs/analysis.json` の `upperBounds`。

5. **loophole の定量**（`analysis.json` の `loopholeQuantification`）:
   - q0=120: gap 0（平方M最適・m=19729）。
   - q0=164: **gap 220**（first=191 は非平方M witness、平方M最小は 411 @ m=34465,
     M=1,187,836,225）。
   - q0=184: **M ≤ 2.5e9 で平方M原始 ≥5 類ゼロ**（出版 witness M は非平方）。
   - さらに 21 分母 {87,95,128,134,136,138,140,146,148,150,152,156,162,166,172,174,
     178,184,186,190,194} で「first 既知だが M ≤ 2.5e9 に平方M類ゼロ」を認証。

6. **K2573 完全クロスチェック（第三者再現）**: 本センサスを軸類・奇数 q0 ∈ [3,99]・
   m ≤ 3162（M ≤ 1e7）に制限した部分が、出版 strict_two_sqhunt.js のセンサスと
   **類数 3,608・失敗 140・ルート 21 すべて完全一致**（ルートは 21 行すべて
   q0/M/m/size/n/d/w0 逐次一致）。平方M軸類センサスの独立実装による全再現。

7. **2i 軌道機構の確認**: 失敗類 (q0,m,w0) → (q0,2m,2i·w0 mod q0) は失敗性を保存
   （ncut5 → 2n−1, ndiag → 2d で n=d+1 不変）。全失敗は奇数 m のルートに戻る。
   ルート表の正準形（点群対称軌道 {w0,−w0,refl,−refl} の type-c 最小 b）も再現。

## 構造観察（有限観察・証明付きのものは明記）

- **type-c 鏡映補題（証明済み・自明）**: w0=(0,b) 類は x ≡ 0 mod q0 の reps から
  成るため、z=(x,y) ∈ 類 ⟹ (−x,y) ∈ 類（−x ≡ 0 mod q0・|−x,y|=|z|）。点写像は
  w0x=0 のとき x 反転と可換 → **type-c 類の点集合は x=0 について鏡映対称**。
  （type-d は y 鏡映。）勝利点列が「鉛直対 + 軸上 1 点」の形になる理由。
- **勝利類の j 構造**: 軸勝者類の reps の x 脚は q0 の整数倍（j 値）。観察された
  勝者はすべて「軸 rep (0,±m) 1 本 + 共役対 2 組」の size-5（例: q0=30, m=901:
  脚 j=2, 26 → reps (0,−901),(±60,899),(±780,−451)）。span は
  max(2·j_max, yrange) で決まる。`analysis.json` の `axisWinnerJStructure` 参照。
- q0=200 の勝者が非軸（w0=(185,32)）は初観察。D4 軌道サイズ 8。

## 手法

- 類 = (q0, m, w0): 点集合 {(z+w0)/q0 : z ∈ reps(m²), z ≡ −w0 mod q0} = 中心
  (w0x/q0, w0y/q0)・半径 m/q0 の円の格子点全体。原始性 gcd(w0x,w0y,q0)=1。
  同一 (m,残差) の g 円は互いに整数平行移動 → span 同一（1 類で代表）。
- reps(m²) はガウス因数分解で独立生成
  （z = 単位元·2^e0·Πq_j^f_j·Ππ_i^c π̄_i^(2e_i−c)）、重複除去 +
  **件数 assert = r2(m²) = 4·Π(2e_i+1)**（全 140,121 m で不発火）。
- ncut5 = minWindow5(点集合)+1。minWindow5 は出版アルゴリズムの意味等価コピー
  （二分探索 + two-pointer）。minWindow5 = minSpan5（5 部分集合の最大ペアワイズ
  Chebyshev の最小値）と同値: w×w 窓に 5 点 ⟺ ペアワイズ Cheb ≤ w。
- 実行 22 秒（Node 22・2 コア）。決定性: 2 回実行の census.json は elapsedMs 以外
  byte-identical（sha256 一致・`outputs/determinism.txt`）。

## 検証電池

- **アンカー 3 種**: q0=120/m=19729/w0=(0,49)/size5/ncut5=293（出版 witness 点列 +
  shift(0,−164) と集合一致）・q0=30/m=901/w0=(0,1)/size5/ncut5=61（出版 q30-s60
  config + shift(0,−30) 一致）・q0=3/m=205/w0=(0,1)/size9/n=105/d=104（K2573
  ルート表第 1 行）。すべて JS 内蔵 + Python で再確認。
- **K2573 クロスチェック**: 3,608/140/21 完全一致（上記 6）。
- **独立 Python オラクル**（`scripts/verify_winners.py`・JS とコード共有ゼロ）:
  円の直接掃引（x 範囲全体・完全性構成による）+ brute C(k,5) span + 45°回転 brute。
  - A1: 全 707 勝利類（200 分母）: 円方程式・完全性・原始性・brute span == ncut5−1。
  - A2: 標本 451 (q0,m) 対・906 類: JS 類表と Python brute（x-scan reps + グループ化）
    が類キー・サイズ・原始 flag・点集合・span すべて一致。
  - A3: q0 ∈ {168,176}・m ≤ 20000（M ≤ 4e8・出版 nPrimGe5=0 域）: Python brute で
    **原始 ≥5 類ゼロを独立確認**（非原始 1,956 類は JS と一致）。
  - B: アンカー 3 種。C: K2573 ルート 21 本を直接掃引 + brute で再導出
    （n=d+1 全成立・表値一致）。D: 整合性（sqMin ≥ first・平等集合・上界存在）。
  - **failedChecks = 0**（`outputs/verify-output.txt`）。
- **変異電池 4/4 KILL**（`scripts/mutation_battery.sh`）: m1 原始性フィルタ除去・
  m2 span+1 オフバイワン・m3 JS 負剰余 % バグ・m4 reps 半生成（r2 assert 発火）。
  全変異がアンカー不一致/クラッシュで検出。無変異対照は合格。
- 決定性 2 回実行 sha256 一致。

## エピステミック状態

- sqMin(q0) の各値は「明示 M 範囲（2.5e9・ディープ 7 分母は 4e10）での完全有限列挙」
  による確定値。**first(q0) の下界は本キットでは主張しない**（上界のみ）。
- 平等集合・loophole 定量は上記範囲内の確定。「〜は平方Mでは達成できない」は
  M ≤ 2.5e9（または 4e10）での言明。
- j 構造・D4 軌道観察は有限観察。type-c 鏡映補題は証明済み（本文 3 行）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py 未実施
  （repo checkout なし・慣例開示）。PC 到達不可（scheduled task）。

## own-bugs（全て公開前に検出・解決）

1. q30 アンカーの shift 符号を最初 (0,+30) と誤記 → スモークテストの ptsMatch=false
   で即検出し (0,−30) に修正（幾何的導出で確認: census = published + (w0−g)/q0）。
2. ref ファイルが GitHub ツールのラッパー行（"successfully downloaded...")付きで
   保存されていた → sed で除去し JSON 検証で回復。
3. 初回本番実行の tee が OUTDIR 未作成で失敗（census.json 自体は正常）。
4. TypeScript 型注記 (`: any`) が 1 行 JS に残存し初回構文エラー → 即修正。
5. **push 時の UTF-8 二重エンコード**: ファイル内容を base64→atob で文字列化して
   push した際、非 ASCII バイト（—、≡ 等）を含む 9 ファイルが Latin-1→UTF-8
   二重エンコードで化けた → fetch-back の git blob SHA 比較で全検出
   （ASCII のみのファイルは 10/10 一致・非 ASCII の 9 ファイルは全不一致と
   きれいに分離）→ TextDecoder による UTF-8 デコードに修正して再 push・
   再検証で全 20 ファイル blob SHA 一致を確認。

## ファイル

- `scripts/sqm_census.js` — メインセンサス（環境変数でドメイン指定可）
- `scripts/dump_classes.js` — 標本 (q0,m) 対の類表ダンプ（Python 検証器入力）
- `scripts/gen_pairs.py` — 標本対リスト生成（seed 20261217・決定的）
- `scripts/verify_winners.py` — 独立 Python 検証器（円掃引 + brute span）
- `scripts/mutation_battery.sh` — 変異電池 4 種
- `outputs/census.json` — 主出力（勝利類全点列・K2573 クロスチェック・整合性）
- `outputs/sqmin-table.json` — 200 分母の sqMin/first/equality 表
- `outputs/analysis.json` — 平等・上界・loophole 定量・j 構造・並走接続
- `outputs/class-dump.jsonl` — 40,449 対の類表（3 分割: `.0.part` `.1.part` `.2.part`、
  `cat class-dump.jsonl.*.part > class-dump.jsonl` で復元・sha256 一致確認済み）
- `outputs/pairs.json` — 標本対リスト（勝利 153 + ランダム 300 + ゼロヒット 39,998）
- `outputs/verify-output.txt` — Python 検証器ログ（failedChecks=0）
- `outputs/determinism.txt` — 2 回実行比較
- `outputs/mut-battery-output.txt` — 変異電池ログ（4/4 KILL）
- `outputs/run-summary.txt` — 本番実行サマリー

## 再現

```sh
MMAX=50000 QMIN=1 QMAX=200 DEEP_Q0=168,176,180,188,192,196,200 DEEP_MMAX=200000 \
  OUTDIR=outputs node scripts/sqm_census.js
python3 scripts/gen_pairs.py outputs/census.json
PAIRS=outputs/pairs.json OUT=outputs/class-dump.jsonl node scripts/dump_classes.js
python3 scripts/verify_winners.py   # failedChecks=0 で終了
bash scripts/mutation_battery.sh    # killed=4 survived=0
```
