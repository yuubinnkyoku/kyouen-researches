---
id: K3315
title: "W(3,7)直線側m=4 cover間に片側25直線の初の明示トレード: p5不変872 coverの最大交差175から3種の既約トレードを構成。各辺は同じ200点を1回ずつ覆う25直線の部分spread、二部incidenceグラフは25+25頂点・8正則・200辺の単一連結成分で部分トレードに分解不能。K3296のa=3..7不可能の先にあるa=25実例。既知他群coverには適用可能0件"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- explicit incidence trades of side size 25 in W(3,7) line covers
- three indecomposable trades from differences of p5-invariant m=4 covers
- partial spread trades covering the same 200 points with 25 lines each
- maximum intersection 175 among 872 p5 covers gives a=25 trades
- no a=8..24 lower bound is claimed; a=25 explicit and indecomposable
relations:
- type: depends_on
  target: K3296
  note: "K3296は |A|=|R|=a のincidenceトレードをa=3..7でSAT UNSAT、a=8以上未試験とした。本項はa=25の明示トレードを構成し、しかも各々が部分トレードへ分解不能であることを二部グラフの単一連結性で証明。a=8..24の非存在は依然未決"
- type: depends_on
  target: K3314
  note: "round4で完全列挙されたp5_02不変m4 cover 872個の全対交差を調べた。正の交差は最小25最大175、最大175を与える106対から3種のトレードを得る。872個の生データから独立assert"
- type: related
  target: K3310
  note: "トレード端点はK3314のp5証人を含む872個。代表T0の端点idx35→29、T1 idx97→29、T2 idx161→142。p5不変族はこれらトレードで閉じるが、非対称coverへの適用は未発見"
- type: related
  target: K3292
  note: "K3292はoverlap2 seedから局所編集≤40で素な2-coverが出ないこと。本項のトレードはm=4 coverからm=4 coverへの保存則であり2-coverへの直接移動ではない。新しい非対称容器生成の足がかりとして区別"
artifacts:
- path: research/experiments/w37-trades25-20261226/README.md
  role: source
  note: "最大交差175・3既約トレード・部分spread性・二部グラフ連結性・端点適用・制限の説明"
- path: research/experiments/w37-trades25-20261226/verify_trades25.py
  role: verifier
  note: "p5完全872 TSVとwplane座標から全交差分布、106対/3クラス、各辺25直線が同じ200点を1回ずつ覆うこと、部分spread、二部グラフ25+25 8正則単一成分[50]、端点適用をassert"
- path: research/experiments/w37-trades25-20261226/output/trades25_verified.json
  role: certificate
  note: "3トレード各々のP_lines,N_lines(25ずつ)、共通support200点、SHA256、代表端点、全対一覧、成分サイズ[50]"
- path: research/experiments/w37-trades25-20261226/output/verification.log
  role: log
  note: "独立再実行exit0のログ"
scope: "p5_02不変m4 cover872個の差から生じるトレードに限る。全379,756対の交差分布は完全に計算。a=25の明示3既約トレードとその二部グラフ分解不能性は証明。一般トレードの最小値、a=8..24の非存在、非対称m4/2-coverの構成・固定Y0拡張は主張しない。"
evidence: |
  **(1) 872 coverの交差分布** p5_02不変m4 cover完全872個のmask（各200直線）全379,756
  unordered pairsの交差サイズをビット演算で数えた。正の交差は25,35,40,45,...,175
  （全て5の倍数）。最小正=25、最大=175。交差175の対は106個。
  差集合 P=A∖B, N=B∖A は各 `200−175=25` 直線。同型重複を除くと
  **3種類の未向きトレード**。それぞれの結ぶ対数は52,52,2（合計106）。

  **(2) トレードの幾何構造** 3種全てで |P|=|N|=25, P∩N=∅。各辺P,Nについて:
  - 辺内25直線は互いに素（部分spread）。すなわち25本は相異なる等方直線で、
    共通点を持つ2本はない。
  - 辺の直線が覆う点はちょうど200点、各点は辺内でただ1本に載る
    （point incidence histogram `{0:200,1:200}`）。よって8|P|=200=8|N|、
    点別 incidence ベクトルが等しく、`d=1_P−1_N` は直線-点 incidence行列の
    カーネルに入る。m=4 cover Cに片側を加え他方を除くと再びloads4になる。
  - PとNは同じ200点集合を覆う、異なる2つの部分spread分解。

  **(3) 既約性（部分トレードへ分解不能）**
  P∪Nを頂点（25+25）、各共通被覆点を、その点を通るPの直線とNの直線を結ぶ辺と
  する二部グラフGを構成。辺の重複なし、各頂点次数8、辺数200。
  ```
    trade  P-side/N-side  Gの成分サイズ  代表端点（Nを含む→Pを含む）
    T0          25/25          [50]             idx35 → idx29
    T1          25/25          [50]             idx97 → idx29
    T2          25/25          [50]             idx161→ idx142
  ```
  いずれもGは連結（単一成分、両側25ずつ）。
  もし `P'⊂P,N'⊂N` が非空で同じincidenceを持つなら、P'の直線が覆う各点では
  対応するN側直線もN'に含まれ、逆も成立する。よってP'∪N'はGの連結成分の
  合併。逆に1成分に含まれる全P頂点・全N頂点を取ると、その成分内の全辺が
  被覆点集合を等しくする。さらに8|P'|=|被覆点|（Pは部分spreadで各点1回）=
  8|N'|なので各成分は同数のP,N頂点を持つ。Gが単一成分なので、非自明な
  印加可能部分トレードは存在しない。すなわち **T0,T1,T2はインデコンポーザブル**。

  **(4) 適用可能性** 端点idx35のcoverはN(T0)を25本全部含みP(T0)を全部避ける。
  `(35∖N)∪P = idx29`。同様にT1:97→29、T2:161→142。p5列挙内の向き適用数は
  各T0,T1,T2で104,104,4件（未向き52,52,2対）で、交差175の全106対と一致。
  一方、既知の他群cover（p3_00 2683 C、p3_01 10583 C、B closed10、C外部closed12、
  zero-fixed pseudo parent C,D）で、どちらか向きの適用条件
  「片側25本を全て含み、他側25本を全て避ける」を満たすものは **0件**。
  この検査範囲外の非対称m4 coverの存在・非存在は主張しない。

  **(5) K3296との関係** K3296はa=3..7のincidenceトレードがSAT UNSAT、
  a=8以上未試験。本項は初の明示大サイズトレードを **a=25** で与え、
  さらに印加可能部分トレードを含まない既約性まで示す。a=8..24が不存在という
  主張ではなく、p5 cover対の差の中の最小aが25である。非対称m4 coverを
  作る目的でtrade片側固定のCP-SAT予備探索をrootが30秒×3行ったがUNKNOWN、
  新coverなし。一般のトレード最小値・新cover生成は未決。
---

## 要約

p5_02不変m=4 cover 872個の差から、初めて明示的な**片側25直線のincidenceトレード**
を3種類構成した。各辺は同じ200点を1回ずつ覆う25直線の部分spreadであり、
P側とN側を結ぶ二部グラフは25+25頂点・8正則・200辺の単一連結成分。したがって
各トレードは非自明な部分トレードへ分解できず、既約である。K3296が未決とした
a≥8の領域にa=25の実例を置いた。一方、既知の他群の対称m4 coverにはこのトレードが
向き適用できるものはなく、新しい非対称m4 coverの生成や固定Y0拡張は未到達。

詳細・証明は [実験 README](../experiments/w37-trades25-20261226/README.md)。

**round7更新**: このa=25はround5時点の初の明示既約例。round7にシード付きCP-SATが
同型の**a=24部分spreadトレード**を発見し明示最小を更新した（K3390）。一般トレードの
ソルバ下界はa≥14、分離可能型は三重点数え上げでa≥15。a25自体は今も有効な明示例。
