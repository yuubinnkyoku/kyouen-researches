# w37-ai-scouting-round5-20261226

Round5 opencode AI探索の記録。確定したK3315/K3316とは別。

## 実行

- **Muse Ember** `opencode/muse-ember-1.1-free#max`, `--format json`, one text step,
  exit0, stdout16011B。生stream・抽出回答 `muse_answer_extracted.md` を保存。
- **DeepSeek V4.1 Flash** `opencode/deepseek-v4.1-flash-free#max` は300秒timeout。
  生stdoutは開始/step-finishのみ、output token0・reasoning32000で最終回答なし。
  meta_deepseek.jsonに記録。DeepSeekの提案は今回得られていない。

## Muse回答の要旨

1. **Nearest-catalogue Y0-extension**: overlap t=71のp5 m4 cover S*から出発し、
   300変数x∉Y0でAx=4·1、H(距離)≤D=80のCP-SAT feasibility。単一trade D=58は
   mod p rankで先診断。重いが新規な近傍。root所見: 局所探索は重なり5の2-coverと
   重なり0非cover残差まで到達済みで、m4 cover近傍とは別。未実行。
2. **Catalogue-weighted random m=2 sampling + nauty orbit census**: 混在classの
   cover和に±1重みを付けた線形目的でCP-SATを多数走らせ、各2-coverをcanonical化し
   Aut軌道・安定化群を数える。**本roundの局所探索P1は既知pseudo族移送と判明した**
   ので、今後はnauty/Bliss正準化で新profile・自明安定化群を早期判定する価値。
   未実行。nautyが環境にあるか未確認。
3. **Small-trade walk uphill to Y0**: 重なりt=71のm4 coverからkernel tradeで
   Y0重なりを上げる。rootはK3315でa=25の3既約トレードを構成したが、これらは
   p5族を閉じるだけで適用可能な他群cover0。K≤24 trade poolは未探索。
4. **LP vertex faces + kernel rounding** for disjointZ: 300変数Az=2·1の
   ランダム重みLP頂点、整数固定後の分数coreをSVD/L1丸め→CP-SAT完成。未実行。
5. **Sparse signed combination K=5 or7** of mixed-class covers: (1,1,-1)/2のK3は
   結局pair intersection r2で既に閉。K5が最初のopen。低確率。未実行。

## 代数check（Muse）

Aを400×400 point-line incidenceとすると AA^T=8I+Adj(point graph W(3,7))。
Adjの固有値56,6,-8、重複度1,224,175。B=8I+Adjは固有値64,14,0 → rank B=225、
rank A=225、dim_Q kerA=175。ker_Z Aはrank175の飽和格子。p5_02固定部分空間は
直線80軌道で次元80、p5のみの線形結合は全てp5不変で、不変m2は0、不変m4は既知872内
に閉じるので新2-coverには無効。この議論はK3314の全数性と整合。
Muse自身が「trade最小supportや格子indexは未計算」と限定。モデル回答は未検証案で
あり証拠にしない。

## その他

- seeded CP-SAT/LNSのm4-diversify workerはサーバ障害で最終回答なし。残存ログでは
  p5 cover c2と関係する既知集合のtriple screen等を準備したが新coverの最終検証なし。
  rootのtrade解析は別途K3315で確定。
- 実際の前進はC局所探索→既知族移送の厳密同定→Sp移送でY0重なり5明示証人と
  非cover残差I408（K3316）。MuseのIdea2にある「正準化・安定化群で新規性を早期判定」
  は今回の教訓（見かけの新2-coverが既知移送だった）とまさに一致する。
