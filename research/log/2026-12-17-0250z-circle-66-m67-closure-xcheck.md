# 2026-12-17 0250z セッションログ — K2555 第三者 xcheck（独立第 3 実装・外部変異・erratum 候補）

## 開始時の状態確認

- 最新 main: 8555e03c（02:51:00Z・0200z セッションの K2556 item + ログ追記）。
  K2555 kit（circle-66-m67-closure-0200z・engine blob e878724b）と
  K2556（m=66 grind バッチ1完了・残 10,742 割当）を確認。
  push 直前の再取得で 03:10:25Z に 3f5f985f（0200z ログ追記2・バッチ2
  部分実行）が入ったことを確認（本セッションの対象ファイルと重複なし）。
- 0200z セッションは終了済み。K2556 バッチ2（[1e6,1e9) 層）は次の毎時実行が
  担当する可能性が高いため、本セッションは重複回避で **K2555 kit の
  第三者 xcheck** を主成果として選定。
- 11×11 空盤は **UNKNOWN**（不変）・verdicts 不消費。

## 今セッションの成果

### X0: K2555 kit 取得・ハッシュ検証 — 全 PASS

- kit 全 26 ファイルを GitHub から取得。git blob SHA 26/26 一致・
  MANIFEST-sha256 25/25 一致・census66on66-compact 結合 sha256
  d706cfec… 一致（89,797 行）。

### X1: 公刊 verifier 再実行 — byte-identical

- `run67on66` 3 回再実行 → 公刊 run67on66.jsonl と byte-identical
  （sha256 508ea777… ×3・summary 3 回同一）。
- 同梱 Python vantage 1 回再実行 → 公刊 vantage.json と byte-identical
  （83b66d71…・36 秒）。

### XR: 独立第 3 実装 vantage（xr66_third.py）— 22/22 PASS（主成果）

- Node（第1）・同梱 vantage（第2）とコード非共有の第 3 実装。
  独立軸: ①直接 F 列挙（補集合でなく保持集合・閉包目標=−pinned 和）
  ②min 基準 budget 枝刈り ③整数交叉乗算円循環検査
  (d·rx−a)²+(d·ry−b)²==a²+b²（第 3 方式）④Fraction(cot) 角度ソート
  ⑤クラス別部分多重集合の t 構造列挙 ⑥独自原始方向/P 導出。
- ハイブリッド: 65 ケース非枝刈り（leaves==xr2 厳密・919,712==919,712）、
  6 ケース x/y 帯枝刈り（closed/cyclic 厳密・leaves≤xr2 許容）。
- T1 割当構造 71/71・T2 総列挙 37,332,936（byK 一致）・
  T3 per-case closed/cyclic 全一致（49,656/0）・T4 恒等式・T5 閉包・
  T0 自己テスト 17 項、全 PASS。3 回 byte-identical
  （7977a7d9… ×3・約 49 秒/回）。
- 検証者側で出版前に修正した自己バグ 2 件を開示
  （①パイプライン対照の chord 始点オフセット→assert 即検出
  ②非枝刈りのみでは遅すぎ→ハイブリッド化）。

### 構造観察（副産物）

- 枝刈り 6 ケースすべてで **pruned leaves == closed**
  （5,712/37,696/1,080×4・計 47,728）。F 側 x/y 帯枝刈りは
  「生き残る葉=閉包する割当」の強い剪定構造。Node の E' 側
  leaves 総和 5,485,513（14.7%）と対照的。数値への影響なし。

### X2: 外部変異テスト — 3 KILL / 1 BENIGN

- MUT-A（boundK 分母 408→407）: KILL（233 ケース・closed 451,392）。
- MUT-B（閉包チェック TY 除去）: KILL（"closed set does not close" 異常終了）。
- MUT-C（cyclicFast M30 符号反転）: KILL（POS-N4M8 陽性対照 FAIL）。
- MUT-D（窓+1）: BENIGN（cost が窓+1 ちょうどの t 構造なし・
  mut66 EXTRACOST と同型機序）。
- kit 内蔵 mut/mut66 7 変異と重複なし。スクラッチコピーで kit 本体無接触。

### X1b + XS: census66on66 全行再照合と独立スポットチェック — 10/10 PASS

- エンジン census66on66 再実行（12 秒・20MB full）が公刊 compact 表と
  全 89,797 行で不一致 0。総列挙 146,093,494,473,324・byK
  {106,556,895,736,892 / 30,960,274,986,684 / 8,576,323,749,748}・
  ゼロ 504・巨大 15・1e6 未満 79,055（K2556 バッチ1層と一致）。
- 第 3 実装流用の xr66_census66_spotty.py が 10/10 PASS:
  S1 ドメイン 416（l2≤205・境界 clean・逆元閉）・S2 窓幅
  8,620,178,457,583/8,034,394,143,857/7,448,609,830,132・
  S3 t 構造 556/385/274・S4 割当集合 89,797 完全一致（byK
  48,120/27,032/14,645）・S5 計数再計算 623 件全一致・S6 総計一致。
  3 回 byte-identical（9f5a1746…・約 4 秒）。
- K2556 バッチ1（m=66 grind・閉包主張なし）の入力ワークロード表の
  正確性が第三者検証で裏付けられた。

### ERRATUM 候補 1 件（chain-owner 判断待ち）

- 0200z ログ実装知見「m=67 キャンペーンでは逆像閉性により
  leaves==列挙だった」は **Node エンジンの run67on66 については誤り**。
  公刊 leaves 総和 5,485,513 ≠ 列挙 37,332,936（14.7%・per-case
  node-leaves ≤ xr2 は 71/71 成立）。leaves==enumeration は
  枝刈りなしの Python vantage 側のみ（構成上自明）。
  m=67-on-67 を指していた可能性も残るが erratum 候補として記録。
  closed/cyclic・閉包主張への影響なし。

## 出版

- xcheck kit: `research/experiments/circle-66-m67-closure-xcheck-0250z-20261217/`
  （README・MANIFEST-sha256・scripts 2〔xr66_third.py・xr66_census66_spotty.py〕・
  output 4〔third-vantage.json・third-case-detail.log・third-determinism.md・
  census66-spotty.json〕・mut/mutation-xcheck.md・x1/rerun-determinism.md・
  計 10 ファイル）。
- K2555 item に第三者検証節を追記。
- 11×11 空盤は **UNKNOWN（不変）**・verdicts 不消費。

## 次回への引き継ぎ

1. K2556 バッチ2（[1e6,1e9) 層）は並走セッションが進行中
   （03:10Z 時点で 1,650 割当・cyclic 0・実測約 156M 列挙/秒・
   環境リセットで部分レコード喪失→公刊 compact 表から resume 再構築
   の手順を 0200z ログ追記2に記載）。本セッションは手を出していない。
   次回はまず最新 main でバッチ2の進捗を確認。
2. （census66on66 独立スポットチェックは本セッションで完了・10/10 PASS）
3. n=65 展開（derive65・P(64) 要導出）・K2555 部分盤論法対比は 0200z 引き継ぎ継続。
4. erratum 候補の chain-owner 判断（0200z ログの文言修正の可否）。
