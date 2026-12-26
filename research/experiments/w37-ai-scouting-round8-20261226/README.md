# w37-ai-scouting-round8-20261226

Round8 opencode AI探索。最初のai-round8 workerはrunnerの`--model`フラグ不備/タイムアウトで
回答を得られず、既知の`-m` CLIで再実行し**Muse・DeepSeek両方から回答**を得た。
未検証提案であり確定Kとは別。prompt/raw/meta/answerを保存。

## 呼び出し

- Muse Ember `opencode/muse-ember-1.1-free#max`: 60.16秒、exit0、stdout5129B、
  `muse.answer.md` 4014文字（592語）。toolsなし。
- DeepSeek V4.1 Flash plain `opencode/deepseek-v4.1-flash-free`: 180.78秒、exit0、
  stdout6244B、`deepseek.answer.md` 4991文字（723語）。toolsなし。
- 両者stderr空。round7と違いDeepSeekも最終回答を返した。

## Muse提案

1. 最近接catalog coverから`x_R=1,x_A=0`、Hamming距離最小化CP-SAT/HiGHS。新m4とA-switch。
   → root/workerが実質実行。rootは最近接seed p5 idx116(R20/24,badA3)とp3_01 idx2024
   (A21/24,badR3)、および最小編集C0からCP-SAT300秒16workers走らせたが両方UNKNOWN、
   incumbentなし。a24-ext2はLNS/Greedy repairを追加検証。
2. 対になった2-cover X⊃R,Y⊃Aを重なり最小化。stageAでXだけでも新2-cover。未実行。
3. catalog差を点共有成分に分解し14–23 tradeを探す。→ **rootが実際に実行**:
   14162 coverの高交差≥170全2900対を連結成分分解。成分サイズは25(106),28(148),
   29(2332),30(314)のみで**24未満0**。全pairs≥170外もrootが以前全max交差を調べ
   最大175、175超なし。よってcatalog差から小トレードなし。Museの見積15%は外れ。
4. 構造証明: Uの補集合208点に完全に含まれる直線、24×24交差二部グラフのspectrum/aut。
   未実行。DeepSeek Idea1の一部「U内の候補線」はrootが実行。

## DeepSeek提案

1. `U=A∪R`を24直線partialspreadに分解し直す。A,R以外の第三分解Tがあれば共通線
   キャンセルでa<24トレード。→ **rootが両方のa24で完全列挙実行**:
   - first a24: Uに完全に含まれる直線はちょうど48本=A∪R。exact cover解は2個のみ
     （A自身とR自身）。第三分解なし。
   - second a24（rootがround8に別途発見した新トレード）: U内候補線54本、exact cover解は
     2個のみ（A,R）。第三分解なし。
   **両a24はsupports内でrigid**。Muse rank4の枠組みでは支持拡張の材料に乏しい。
2. Automorphic trade-switching sweep: random Sp images of(R,A)を27426 m4等へ照合。
   未実行（5.4e8 tests C++必要）。低確率。
3. Trade-anchored residual 2-cover: R固定で各点残荷重1(U)/2(外)、352変数。stageAで
   新2cover候補、stageB素な相棒。未実行・重い。UNSATならclean negative。
4. F2 incidence code low-weight search weights28..46 for trades a14..23。未実行・重い。
   なおmod2 codewordは必ずしも整数tradeへliftしないと本人注記。

## 評価

両モデルとも今回は回答したが、提案の一部は未検証。rootが実行したものは
(a) catalog差分解→小トレードなし、(b) a24 Uの第三分解→各2解のみrigid、
(c) 最近接cover warm-start→UNKNOWN。実前進はround8 root/workerの計算結果。
モデル文章は証拠にせず、未実行案はアイデア記録に留める。
