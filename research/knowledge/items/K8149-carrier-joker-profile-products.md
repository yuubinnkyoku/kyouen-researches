---
id: K8149
title: 一般化円上の着手と固定個の外点のprofile交差・行列積による厳密SG
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: related
  target: K0520
  note: 三点選択が可能な局面を色付き三角形支持により処理する。
- type: related
  target: K8127
  note: 円弧交差グラフではなく幾何からprofileを得る別の特殊族。
artifacts:
- path: research/experiments/carrier-joker-profiles-20261230/README.md
  role: proof
  note: profile交差の定理、二整数積と色付きBoolean積、計算量と限界。
- path: research/experiments/carrier-joker-profiles-20261230/general.py
  role: verifier
  note: 色付き隣接bitsetによる小k実装と原始mex照合。
- path: research/experiments/carrier-joker-profiles-20261230/verify.py
  role: verifier
  note: 外点一個の特化式と有限構成の検証。
- path: research/experiments/carrier-joker-profiles-20261230/general-audit.json
  role: data
  note: 凍結実盤の照合結果。
- path: research/experiments/carrier-joker-profiles-20261230/holdout.json
  role: data
  note: 既存凍結7×7残余の同一入力。
- path: research/experiments/carrier-joker-profiles-20261230/independent.js
  role: verifier
  note: 混合辺のcarrier次数を制限した独立乱数clutter監査。
- path: research/experiments/carrier-joker-profiles-20261230/independent-audit.json
  role: data
  note: 400模型の監査集計。
- path: research/experiments/carrier-joker-profiles-20261230/integration.txt
  role: data
  note: 親の証明審査とbyte同一再実行。
- path: research/experiments/carrier-joker-profiles-20261230/MANIFEST.sha256
  role: manifest
  note: 入力成果物のSHA-256。
scope: 合法prefix S、個別合法なlive点のうちN点が一つの一般化円C上、残りk点が外点。profile抽出後の固定k演算量、全初手SG。座標bit計算量、一般clutter、既存ソルバー速度、11×11全盤勝敗は主張しない。
evidence: profile交差・色付き三角形支持およびmex再帰の全称証明、35682抽象例、実盤凍結7×7、独立400模型100146合法状態の照合。親再実行でJSON byte同一。
---

C上の選択可能数は高々 r=3−|C∩S|。外点集合O、C上のU（|U|≤2）に対し Q_U={X⊆O:S∪U∪X は合法} とする。r=3なら三点a,b,cはCを一意に決めるので、三点全部を含む四点禁止辺は第四点もC上に必要となり、prefixや外点からは生じない。従って Q_abc=Q_ab∩Q_bc∩Q_ac。r<3なら三点段階は不要。

三点後は外点のみのゲームでありQの真の合法部分集合上でt(Q,X)=mexを計算。各pair abをQ_abで色付け、色l,mの対称隣接行列Boolean積の(a,b)成分は第三点の存在と一致する。得られた三点profileのtを選択肢とし、外点を加える遷移も含め、pair, singleton, 空集合の順に厳密SGを得る。Q_emptyにない外点集合は共通に除外済み。追加禁止辺はC上の点を含むので必要外点パターンのサイズは≤3、profileと交差の種類は高々2^m, m=Σ_{j=0..3} binom(k,j)。profile抽出後の時間は2^{O((k+1)^3)}(BMM(N)+N²)、同規模の二次空間（行列積workspace別）。座標入力・認識コストは別計上。

k=1の合法pairグラフBと外点選択後の部分グラフJについて、第三点総数T=(B²)_abと外点を残す第三点数s=(J²)_ab（容量・ab∈Jでgate）を整数積で得る。s>0とT>sが二種の第三点optionを区別し、外点自身のoptionも加えてmex。二整数行列積+O(N²)演算。三点を明示列挙しないが、実装のbitset積は真のsubcubic実装ではない。

実7×7凍結標本: k≤1かつlive≥5では根0/36、初手後5/310（全て5点）；k≤3かつlive≥6では根5/33、初手後65/273、最大9点。6点局面は三点carrierが自明であり、認識率・速度の大盤への外挿はしない。

[証明・再現実験](../../experiments/carrier-joker-profiles-20261230/README.md)
