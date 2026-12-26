# w37-ai-scouting-round9-20261226

Round9 AI探索。Muse Ember・DeepSeek V4.1 Flashとも最終回答を得た。未検証提案で確定Kとは別。

- 最初の並列試行はtransport ETIMEDOUT（約19秒、`ATTEMPT1_REPORT.md`参照）。
- tracked round8 runner方式で再試行し、Muse **73.29秒**・DeepSeek plain **72.04秒**、
  両方exit0・stderr空・toolsなし。`muse.answer.md`（500語）、`deepseek.answer.md`
  （388語）、raw NDJSON/meta/prompt/runnerを保存。

## 両モデルの中心提案

Muse:
1. anchored D_Rを1つ固定し、Aを要求せず外側300直線から素な相棒を探す。
2. random-objective anchored extremes ~200件を生成しprofile/autで新型を探す。
3. anchored m4のLP gate+残基完成。
4. t1/t2 obstructions、anchored free parts間Hamming距離最小化。

DeepSeek:
1. 同じ固定D_Rのunanchored partner探索。
2. 複数Y0型coverとのmulti-overlap署名でanchored manifoldを誘導。
3. t1/t2のLP/Farkas・削除極小unsat core・mod2・line profile比較。
4. anchored m4を既知D_R部分固定でseed completion。

## Root/workerによる実行結果

- 固定D_Rの素な相棒CP-SATはroot180秒UNKNOWN（候補なし）。Museの「10%」等は推定。
- random-objective anchored探索はroot20 unique（H_A17,Y0-type3）、worker118 unique
  （H_A94,Y0-type24）、全119標本が既知pseudo1428のSp移送。新profile0、非対称新orbit証拠0。
- opposite anchored pairは素になれず（INFEASIBLE0.26秒）、最小重なりμ=10（OPTIMAL）。
  unionの直接m4完成不能までrootが確認（K3394）。
- t1/t2差は「第一trade=known2covers差、anchored解既知族」「第二trade=anchored2cover不存在」
  として明確化。新m4正例はAI案ではなくrootのautomorphic trade-switchが独立に生んだ
  （K3393、100k画像で1670新cover、76 NEW-ONLY profile）。
DeepSeek1のresidual cut等の細部は未検証、モデル案を証拠にしない。
