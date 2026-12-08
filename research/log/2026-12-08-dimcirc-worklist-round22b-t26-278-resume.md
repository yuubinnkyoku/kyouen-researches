# dimcirc worklist round22b (2026-12-08 10:50Z session・T26_278 takeover・(2,7,8) T=26 greedy/SA 陰性)

※ round22 (11:xxZ・(2,5,17/18) と b=6 列 SA) は並走セッションの番号
であるため、本セッション (10:50Z 開始) は round22b とする。

## セッション前置き: 小箱スイープの重複判定

本セッション (10:0xZ 開始) は当初 b=2,3,4 列の小箱スイープ
(budget 等号 witness 17 セル + regime-1 予算−1 5 セルの decide 完走 +
2 系統 brute-force 独立検証) を実施したが、出版前に並走 round20/21
(10:08-10:23Z 出版・K1854) と既存 K1743/K1744/K1755 を確認した結果、
**全セルが既出版** であると判明した:

- b=2 列は K1743/K1744、b=3 列は K1743 (m=3..8) + K1755 命題3 +
  K1854 (m=9..11 witness + tail)、b=4 列は K1755 命題4 + K1854、
  (2,4,14)=24 は K1755 命題4 (round21 が再検証・正誤)、
  regime-1 予算−1帯 (m=b, m=b+1) の b≤4 側も K1755/K1743/K1744。
- 本セッションの証拠 (witness 26 件・decide 5 完走・brute-force
  3+3 セル) はすべて第三の独立確認に相当するが、round20/21 が既に
  2 実装一致を出版しており、重複出版の情報価値がないと判断し
  **出版しない** (worklist output/colsmall/ にローカル保存のみ)。
- T24_268 fresh 再実行 (三重確認目的) も round20 が v5 による独立
  再検証を出版済みのため kill した。

## T26_278 ((2,7,8) T=26 decide) の takeover

- **状態確認 (10:41Z)**: state は yielded=151・processed=78・0 解・
  saved_at=06:53:17Z (3.8 時間停滞)。driver 起動前の生存判定
  (saved_at 15 秒以上停滞) を満たすため takeover。
  直前の履歴: round15 が 05:22Z に再開 (yielded 27→151)・
  07:00Z 並走が yielded=151 から再開したが state 更新なく死亡。
- **driver 第 1 レグ (10:51:05Z-11:29Z)**: v5 SYM_REDUCE=1
  (kept 2,058 → 代表元 1,036)・RESUME_FILE=state・
  SAVE_INTERVAL_MS=15000・FLUSH_FILE=state.witnesses.jsonl・
  NODE_OPTIONS heap 2048MB。yielded 151→370・processed 78→297・
  0 解 (代表元の 29%)。~60-70s/代表元 (軽い arrangement は数秒・
  重い all-2s 型は分単位)。11:29-11:30Z の環境リセットで driver
  死亡 (driver278-r22.log喪失・state は atomic rename で生存)。
- **driver 第 2 レグ (11:46Z-)**: 同一コマンドで yielded=370 から
  resume・継続中。
- 判断規則 (README どおり・変更なし): 完走 0 解なら
  **K_circ(2,7,8) ∈ {24,25}** (m=b+1 例外帯 −1 予想 26 の反例)・
  解ありなら **K_circ(2,7,8)=26** (上界 ≤26 [K1787 命題2] と
  あわせ即確定・m=b+1 予算−1 の b=7 継続)。
  witness 発見時は最初の 1 件で witness_check.py 検証の上出版して
  driver を停止する (census 完走不要)。

## (2,7,8) T=26 の witness 探索 (ヒューリスティック・2 系統)

### greedy T2 (driver 起動前 10:44-10:49Z)

| run | restarts | seed | best | 到達 |
|-----|-----------|------|------|------|
| cold | 200,000 | 278001 | 24 | 不可 |
| warm (23点 base_2_7_8_from_2_6_8_23) | 200,000 | 278002 | 24 | 不可 |
| cold2 | 300,000 | 278003 | 23 | 不可 |

計 700k restarts で目標 26 未到達。旧 greedy 1.2M 陰性
[K1787 命題6] と整合。best 24 は既知下界と同値
(witness_check.py catalog-free 検査 safe・新規性なし)。

### 構造強制 SA (anneal_2bm_any.js・11:32-11:44Z)

並走セッションが 10:58Z に出版した anneal_2bm_any.js
(K1755/K1848 必要条件空間: 行サイズ 0..3・Sum2 全行離散 [1,2m−3])
を本セルに初適用。(2,7,8) は U=2m−3=13 が極めて狭く
(T=26 は 12-13 個の離散 pair sum を要求・予算 27 構造の直下)、
initRandom は 400 試行で全失敗するため、決定論的に構成した
Sum2 充足 warm start を使用 (make_warm278b.js 相当の構成・
warm278_*.json として出版):

- warm278_structure.json: 12 行×2点 (sums 1..12) + 2 行×1点
- warm278_B.json: 1 行×3点 (sums 1,3,4) + 10 行×2点 (sums 2,5..13)
  + 3 行×1点 (Sum2 13 個全使用)
- warm278_C.json: 12 行×2点 (sums 2..13) + 2 行×1点
- warm278_A.json: 13 行×2点 (sums 1..13)・1 行空 → ツールバグで
  crash (下記)

| warm | seed | iters | best (violated) | found |
|------|------|-------|-------|-------|
| structure | 278101 | 3M | 4 | false |
| structure | 278102 | 3M | 2 | false |
| structure | 278103 | 5M | 3 | false |
| B | 278202 | 20M | 3 | false |
| C | 278203 | 20M | 3 | false |
| B | 278205 | 20M | 3 | false |
| C | 278206 | 20M | 2 | false |

計 約 74M iteration で best violated 2-4 のプラトー。
FLUSH は全て REFUSED (violated>0・full-catalog 再検査付き)。

- **ツールバグの記録**: anneal_2bm_any.js は空行を含む warm state
  (13 行使用・1 行空) で move が rowMask null の行に触れて
  TypeError crash する (warm278_A・seed 278201 は removeRow
  (line 104)・seed 278204 は move F (line 335)・anneal278_r22c.log)。
  14 行全使用の warm では再現しない。ツール所有セッションへの
  修正依頼を兼ねる。
- **解釈**: b=6 列では同じ SA が予算等号 witness を数十秒で発見して
  いる (並走 round22-24・(2,6,11..18)) のに対し、(2,7,8) T=26 は
  2 系統 (greedy 累計 1.9M restarts・SA 74M iters) で一貫して
  届かない。**K_circ(2,7,8) ∈ {24,25} 側の傍証** (ヒューリスティック
  であり証明ではない。m=b+1 の deficit が b=7 で −1 から −2 に
  深まる可能性)。決着は T26_278 完走時。

## 進捗 (12:11Z push 時点)

- state: **yielded=463・processed=390** (代表元 1,036 の 37.6%)・
  **0 解**・saved_at=12:11:00Z (driver 稼働中・継続)。
  第 1 レグ (10:51-11:29Z・yielded 151→370) + 第 2 レグ
  (11:46Z-・yielded 370→463)。本セッションの進捗 +312 yielded。
- witnesses.jsonl は未生成 (解 0)。type_count 3 型 (all-2s 系) で
  いずれも 0 解。
- 残り 646 代表元。実測レートは arrangement の轻重で 4s-500s
  (中央値 ~60-90s)。完了予測は数時間〜半日オーダー・次回実行での
  chunk 再開を想定 (state は 15 秒保存・push 済み snapshot は 463)。

## エピステミック状態

- greedy/SA 陰性はヒューリスティック (非証明)。decide の進捗は
  完走でない限り値を確定しない。必要条件空間の SA は witness を
  取りこぼしうるが捏造はしない (flush は full-catalog 再検査付き)。
- 標準 11×11 空盤・19 roots・全 closure class は全時点 UNKNOWN・
  verdict 不消費。check.py / build.py 未実行 (repo checkout なし・
  慣例開示)。パソコン到達不可 (scheduled task 実行)。

## 25 点 witness 発見 → K_circ(2,7,8) ≥ 25 (12:20Z 発見)

- T=25 witness 探索 (構造強制 SA anneal_2bm_any.js・warm start 3 構成):
  - D25: 空行バグで crash 2 回 (seed 278301・278304・既報告の空行バグと同一)
  - E25: seed 278302・20M iters・best violated=1・未発見
  - **F25: seed 278303・iter 7,772,543 (wall 120,258ms) で 25 点 witness 発見**
- witness (witness_2_7_8_25.json):
  [1,6,7,12,17,20,24,27,28,30,35,45,50,54,61,66,70,74,79,85,88,95,98,106,111]
- 独立検証 (wcheck_2_7_8_25.json): witness_check.py (catalog-free Fraction・
  JS 実装と独立) で size=25・distinct=25・C(25,4)=12,650 組すべて検査・
  禁止 4 点組 0・safe。
- **主張 (厳密): K_circ(2,7,8) ≥ 25**。従来下界 24 [K1787] から更新。
  上界 K ≤ 26 [K1787 命題2・T=27 decide 0 解] と合わせ
  **K_circ(2,7,8) ∈ {25,26}** に狭窄。
- 決着条件: T26_278 decide の完走が完全決定。0 解 → K=25・解あり → K=26。
  (2026-12-08T12:26:03.482Z 時点: yielded=555・processed=482・0 解・driver 稼働中)
- 解釈の更新: greedy/SA の T=26 陰性 (累計 ~76M iters) は「K ≤ 25 側」の
  傍証として維持 (ヒューリスティック・非証明)。T=25 は 120s で発見できた
  のに対し T=26 は 2 系統で一貫して未到達であり、m=b+1 の deficit が
  b=7 で −2 に深化する (予算 27 に対し K=25) 可能性が強まった。
- 証拠ファイル: anneal278_T25_r22.log (全 run ログ)・
  anneal278_T25_w_F25_278303.json (SA 生出力)・warm278_{D25,E25,F25}.json
  (warm start 構成)・T26_278.state.json (snapshot)。
- エピステミック状態: witness + catalog-free 検査は厳密主張。SA 陰性は
  ヒューリスティック。decide は完走でない限り値を確定しない。
  標準 11×11 空盤・19 roots・全 closure class は全時点 UNKNOWN・
  verdict 不消費・check.py/build.py 未実行 (repo checkout なし・慣例開示)。

## 25 点 witness の極大性 (12:28Z・厳密)

- extend_any.js (catalog-based・k=1..2 完全拡張探索) を
  witness_2_7_8_25.json に適用: **step-1 addable points = 0**・
  k=1・k=2 とも witness 0 (dfs_nodes=0・全 k≥1 で自明陰性)。
  → **25 点 witness は B(2,7,8) 内で極大**。
- 独立検証: catalog-free Python Fraction で候補 87 点 ×
  C(25,3)=2,300 triple を全検査・addable 0 (両手法一致)。
  証拠: extend_2_7_8_25.json。
- 含意: K_circ(2,7,8)=26 ならば任意の 26 点 safe 配置は本 witness と
  共有点 ≤24。(2,7,9) の 27 点 witness が B(2,7,9) で極大だった
  (round14 補完) と同じ挙動。極大性は K=25 の非証明傍証 (1 追加)。
- 決定は引き続き T26_278 decide 完走時 (2026-12-08T12:28:33.860Z 時点: yielded=601・
  processed=528・0 解・driver 稼働中)。
- エピステミック状態: 極大性は完全探索による厳密主張。K の値の確定は
  decide 完走による。標準 11×11 空盤・19 roots は全時点 UNKNOWN・
  verdict 不消費。

## 系: cross-b 埋め込みによる (2,8,8)・(2,9,8) 下界更新 (12:30Z・厳密)

- witness_2_7_8_25.json を B(2,8,8)・B(2,9,8) に id 変換埋め込み
  (禁止 quad は 3D 共円/共線で箱非依存・点集合の safe 性は保存)。
- 検証: witness_check.py (catalog-free Fraction) で両埋め込みとも
  size=25・distinct=25・C(25,4)=12,650 組・0 違反・safe
  (wcheck_embed_278_25.json)。
- **主張 (厳密): K_circ(2,8,8) ≥ 25・K_circ(2,9,8) ≥ 25**
  (従来下界 23 = (2,6,8) 埋め込み [K1786] から更新)。
  セル区間: (2,8,8) {25..29} (cap 29・K1755 全分支公式・round26 訂正)・
  (2,9,8) {25..31} (cap 31)。両セルは r25/r26 所有・本系は
  witness 所有側からの下界供給のみ (探索の所有侵害なし)。
- r25 事前予測 (2,8,8) ∈ {27,28,29}・r26 一次予測 (2,9,8)=29 は
  本系と矛盾しない (予測判定への影響なし)。
- エピステミック状態: 埋め込み系は witness + 幾何的非依存性による
  厳密主張。標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
