---
id: K2193
title: "Maker–Breaker ゲームの臨界目標値 — Maker に1手・Breaker に b 手の主張ゲーム（Maker の石は共円4点を含んではならない）で、3×3 は k* = 5,3,3（b=1,2,3)、4×4 は k* = 6,5,4、5×5 は k* = 7,6,5（b=1,2,3 で完全確定）。3×3・b=1 では Maker が容量いっぱい（K₃=5）まで到達し、勝ち初手は中心のみ"
kind: computation
status: computed
topics: [geometry, maximal-safe, strategy-length, verification, search-methods]
aliases:
- critical target in the Maker-Breaker cocircular game
- k*(3,1)=5, k*(4,1)=6 in Maker-Breaker kouen
- biased positional game on the cocircular hypergraph
relations:
- type: depends_on
  target: K0001
  note: "禁止族（同一円または同一直線上の4点）をそのまま使い、役割の非対称性だけを新規に導入する：Maker の石だけが安全性の制約を受け、Breaker の石は純粋なブロッカーである"
- type: related
  target: K0029
  note: "単独の最大安全サイズ（3×3は5、4×4は7）が Maker の到達目標の上限を与える。本項の k*(3,1)=5 は上限ちょうどであり、k*(4,1)=6 は1つ下である点が対照的である"
- type: related
  target: K0026
  note: "K0026 は最大と最小極大という単独の極値を区別した。本項は「反対者が盤を奪う」場合の到達可能性という第三の量（臨界目標値）を、バイアス b の関数として与える"
artifacts:
- path: research/experiments/maker-breaker-20261212/solver/main.go
  role: solver
  note: "Go による厳密ソルバー。可達グラフの BFS＋キュー伝播による retrograde 解析（前任者は状態キーから再生成し辺リストを持たない）"
- path: research/experiments/maker-breaker-20261212/brute.py
  role: solver
  note: "独立実装の Python メモ化 minimax（Laplace/Sarrus 行列式）。Go とは状態数・辺数まで含めて27セルで一致"
- path: research/experiments/maker-breaker-20261212/run_all.py
  role: solver
  note: "決定的ドライバ。セルごとに results.json を増分保存し、単調性と状態数閉形式の照合を行う"
- path: research/experiments/maker-breaker-20261212/test_brute.py
  role: verifier
  note: "24 テスト：行列式恒等式、手計算の小盤結果、手数えのグラフ（n=3,k=1 は10状態9辺、n=2,k=3,b=1 は35状態52辺）。2026-12-12 再実行 OK"
- path: research/experiments/maker-breaker-20261212/output/results.json
  role: data
  note: "n=3,4 の全セルと n=5,b=1 の上限セルを含む全結果（時間情報なしで byte 安定）。sha256 は experiment README に記載"
- path: research/experiments/maker-breaker-20261212/solver2/main.go
  role: solver
  note: "DFS minimax ソルバー（転置表＋手順ヒューリスティクス）。36セル完全表で retrograde と一致して検証済み"
- path: research/experiments/maker-breaker-20261212/output/n5_results.json
  role: data
  note: "n=5 試行2の結果（k=5,6,7 Maker勝ち・k=9 Breaker勝ち・k=8 未決着）。sha256 は experiment README に記載"
- path: research/experiments/maker-breaker-20261212/solver3/main.go
  role: solver
  note: "D4正規化キー付き DFS minimax（solver2の拡張）。36セル完全表で retrograde と一致し、k=8 を Breaker勝ちと証明した"
- path: research/experiments/maker-breaker-20261212/output/n5_canonical.json
  note: "n=5 試行3（D4正規化）の結果（W(5,8,1)=Breaker、k*(5,1)=7確定）。sha256 は experiment README に記載"
  role: data
- path: research/experiments/maker-breaker-20261212/output/n5_b23_results.json
  role: data
  note: "n=5 試行4（b=2,3列）の結果（k*(5,2)=6確定、k*(5,3)∈[5,6]）。sha256 は experiment README に記載"
- path: research/experiments/maker-breaker-20261212/output/mb640_record.json
  role: data
  note: "640M転置表での W(5,6,3) 決着記録（flex／center 両順序とも Breaker勝ち、完走）。k*(5,3)=5確定の根拠"
- path: research/experiments/maker-breaker-20261212-thirdparty-xcheck-1500z-20261212/README.md
  role: verifier
  note: "1500z 第三者検証キット（別セッション・Go ツールチェーンなし）。出版5ファイルの git blob SHA がすべて byte-exact、出版 brute.py の再実行で n<=4 の36セル中33セルが勝敗・状態数・辺数まで一致、残り3セルは fill bound（k+b(k-1)>n^2）の証明で breaker、独立第三実装（Bareiss+frozenset・brute.py と無共有）で21セル一致、quads のソート済みリストは SHA-256 まで一致、K_3=5/K_4=7 の安全集合 census 再現、(5,4,1) は D4 6軌道の初手固定 subgame が全て maker で first_moves_winning=全25点も確認、README vs results.json 57項目一致（XCHECK1500Z OK=10 BAD=0）"
scope: "正方盤 n=3（全 k=1..5、b=1..3）と n=4（全 k=1..7、b=1..3）の完全な勝敗表、および n=5,b=1 の k=4（Maker勝ち、19,882,646状態で完走）。追補として n=5,b=1 の k=5,6,7 は Maker勝ち、k=9 は Breaker勝ちを DFS minimax（solver2）で解決し、残った k=8 も D4正規化キー付き DFS（solver3）で Breaker勝ちと証明した（k*(5,1) = 7 が確定）。臨界目標値 k*(n,b) は Maker勝ちとなる最大の k であり、k についての単調性（0違反を確認）により表は一意に決まる。"
evidence: "結果（k*）: n=3 は b=1→5、b=2→3、b=3→3。n=4 は b=1→6、b=2→5、b=3→4。n=5,b=1 は k=4 が Maker勝ち（19,882,646状態）、k=5,6,7 も Maker勝ち（DFS minimax・solver2、54,703／261,155／1,643,260 ノード）、k=9 は Breaker勝ち（2,183,359 ノード）、k=8 も Breaker勝ち（D4正規化 solver3、54,188,636 ノード・正規化キー28,438,613件。手順3種すべて Breaker で一致）。よって k*(5,1)=7 が確定する。検証：Go（retrograde）と Python（独立 minimax）が27セルで一致し、solver2 は36セル全て（n=3,4 の全表）で勝敗と勝ち初手リストまで一致。禁止四点数は n=3,4,5 で 14,194,826 と SHA-256 ハッシュで一致。親セッションの独立 Python DFS minimax で n=5 の k=5（Maker）と k=9（Breaker）を再証明した。追補（試行4）: n=5,b=2 は k=5,6 Maker勝ち・k=7,8 Breaker勝ちで k*(5,2)=6 が確定（k=7 は160M転置表で解決、独立 Python DFS で k=5 を再証明）。n=5,b=3 は k=4,5 Maker勝ち・k=7 Breaker勝ちで k*(5,3)∈[5,6]（k=6 のみ4予算すべて limit。独立 Python DFS で k=4 を再証明）。n=3,k=5,b=1 は中心（index 4）からの初手のみが Maker の勝ち手である。"
---

# Maker–Breaker ゲームの臨界目標値

## 1. ルール

新しい規則軸として、位置ゲーム（Maker–Breaker）版の共円ゲームを定義する。

- Maker と Breaker が交互に空点を主張する。Maker は1手に1点、Breaker は1手に b 点を主張する（バイアス b）。
- Maker の石集合は常に安全でなければならない：Maker の手は、禁止四点組（同一円または同一直線上の4点）を Maker の石の中に完成させてはならない。
- Breaker の石は純粋なブロッカーであり、安全性の制約を受けず、禁止四点組の判定にも参加しない。
- Maker は自分の石数が目標値 k に達した瞬間に勝ち、Maker の手番開始時に合法手（安全な空点）が無ければ負ける。
- `k*(n, b)` を Maker が勝てる最大の目標値とする。

単独プレイの最大安全サイズ K_n（K0029）が上限を与えるが、反対者が盤を奪うため Maker が実際に到達できるのは一般にそれ以下になる。

## 2. 結果

臨界目標値：

| | b=1 | b=2 | b=3 |
|---|---:|---:|---:|
| n=3 | **5** | 3 | 3 |
| n=4 | **6** | 5 | 4 |
| n=5 | 7 | 6 | 5 |

- **n=3, b=1 では k*(3,1) = 5 = K₃**：Maker は1手ずつの交換でも最大安全サイズちょうどまで到達できる。ただし k=5 の勝ち手は中心からの初手のみである。
- **n=4, b=1 では k*(4,1) = 6 < K₄=7**：容量いっぱいには到達できない。
- バイアスが上がると k* は速やかに下がる（n=3: 5→3、n=4: 6→5→4）。
- n=5, b=1: k=4,5,6,7 は Maker勝ち（k=5 は54,703ノード・0.8秒で解決）、k=8,9 は Breaker勝ち。k=8 は通常キーの DFS では転置表上限（80Mエントリ・148Mノード）で止まったが、D4正規化キー（軌道代表への付け替え）により28.4Mエントリ・54.2Mノードで Breaker の必勝が証明された（3種の手順で一致）。よって **k*(5,1) = 7**。フルグラフは k=5 で約271M状態、k=9 で約5.1B状態であり、retrograde では判定不能である。

勝敗表の単調性（k が増えれば Maker勝ちは保たれない）と状態数閉形式の照合で、全セルが相互に整合している。

## 3. 検証

- Go retrograde と独立 Python minimax の二重実装が 27 セルで
  勝敗・状態数・辺数まで完全一致し、親セッションの第三実装でも
  n=3 全セルと n=4 スポットセルが一致した。
- 1500z 第三者検証（verifier キット、Go なし）は 33セルの直接再実行、
  3セルの fill bound 証明、独立第三実装、quads の SHA-256、K_n census、
  (5,4,1) の D4 6軌道 subgame まで再現し、すべて BAD=0 だった。
- 禁止四点集合は両実装の行列式（Bareiss / Laplace+Sarrus）で
  SHA-256 ハッシュ一致（n=3,4,5 で 14, 194, 826 個）。
- 安全集合 census から導いた状態数の閉形式が 36 セル全てで一致し、
  探索木の数え上げ漏れが無いことを裏付ける。
- ソルバーは各セルで到達可能グラフを尽くすため、limit 以外のセルは
  完全な判定である。n=5 の limit は上限到達の正直な記録であり、
  勝敗の主張は含まない。

## 4. 限界と次の一手

- n=5, b=1 の列は完全に決着した（k*(5,1)=7）。b=2 の列も決着した
  （k*(5,2)=6。k=7 は D4正規化DFS＋160M転置表で Breaker勝ち）。
  n=5,b=3 の k=6 も 640M転置表の flex／center 両順序で Breaker勝ちと証明され
  （各々2.55B／2.97Bノード、転置表上限未満で完走）、k*(5,3)=5 が確定した。
  残るのは n≥6 の全面である。
- Maker の安全制約を「完成させた側が負ける」形に変える亜種
  （Breaker の石も禁止判定に参加する版）は未調査であり、
  ブロッカーの二重の役割が臨界値をどう変えるかが次の比較点になる。
- 2色 Sim 型（各プレイヤーが自分の色の禁止四点組を完成させると負け）は
  本実験の枠組みの自然な拡張として残されている。
