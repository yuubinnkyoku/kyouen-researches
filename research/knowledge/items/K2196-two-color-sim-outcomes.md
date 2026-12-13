---
id: K2196
title: "二色 Sim の厳密勝敗 — 2×2 と 3×3 は引き分け、4×4 は後手必勝（2,790,043 状態の retrograde で全到達状態が決着し引き分け残存は0）。4×4 の後手必勝はミラー定理（K2197）の計算確認でもある"
kind: computation
status: computed
topics: [geometry, maximal-safe, strategy-length, verification, search-methods]
aliases:
- "two-color Sim on the square board: draw at 2x2 and 3x3, second-player win at 4x4"
- exact retrograde solution of the partizan cocircular game up to 4x4
relations:
- type: depends_on
  target: K2197
  note: "4×4 の後手必勝は K2197 のミラー定理の系である（180°回転ミラー＋K₄=7≤16/2−1）。本項はその有限盤での完全な勝敗表と状態数を与える"
- type: related
  target: K2193
  note: "Maker–Breaker（K2193）とは別の非対称化：本項は両プレイヤーが自分の色だけを持ち、完成させた側が負けるパートザン型であり、ブロッカーは存在しない。同じ禁止族・同じ retrograde 方式で解かれている"
- type: related
  target: K0001
  note: "禁止族（同一円または同一直線上の4点）は標準の共円ゲームから継承する。負け条件だけが「自分の色の中での完成」に変わる"
artifacts:
- path: research/experiments/two-color-sim-20261212/solver/main.go
  role: solver
  note: "Go 製3値 retrograde ソルバー（可達グラフ BFS＋前任者再生成伝播、完成手はダミー終端への辺）"
- path: research/experiments/two-color-sim-20261212/brute.py
  role: solver
  note: "独立実装の Python retrograde（Laplace 行列式）と BFS 数え上げ"
- path: research/experiments/two-color-sim-20261212/run_all.py
  role: solver
  note: "Go（n=2,3,4）と Python（n=2,3 完全解、n=4 は状態数・辺数照合）の一一致を assert するドライバ"
- path: research/experiments/two-color-sim-20261212/test_brute.py
  role: verifier
  note: "5 テスト：行列式恒等式、2×2・3×3 引き分け、4×4 でのミラー戦略シミュレーション（ランダムな先手に対して後手が先に完成させない）。2026-12-12 再実行 OK"
- path: research/experiments/two-color-sim-20261212/output/results.json
  role: data
  note: "n=2,3,4 の勝敗・状態数・辺数・領域サイズの全結果。sha256 は experiment README に記載"
- path: research/experiments/two-color-sim-20261212/sim_hex.py
  role: solver
  note: "六角形パッチ二色 Sim の完全解（R=1）と R=2 の状態数 census。判定は ../eisenstein-hexpatch-20261212/geom_hex.py を共有"
- path: research/experiments/two-color-sim-20261212/solver_hex/main.go
  role: solver
  note: "汎用対称性 retrograde ソルバー（D6/D4 正規化キー＋明示辺リスト）。正方3×3引き分け・4×4後手必勝と六角形R=1引き分けを再現して検証済み"
- path: research/experiments/two-color-sim-20261212/output/hex_r2.json
  role: data
  note: "六角形R=2の厳密解（後手必勝、正規状態2,382,897）。sha256 は experiment README に記載"
scope: "正方盤 n=2,3,4 の完全解（3値 retrograde：先手必勝/後手必勝/引き分け）。n=4 は 2,790,043 到達状態・20,650,824 辺を Go で解き、Python の独立 BFS で状態数・辺数・禁止四点数（194）まで一致を確認した。n=5 以上は未計算。引き分けは「両者とも相手の必勝を避けられる」残存領域として定義される通常の retrograde 意味である。"
evidence: "結果：n=2 引き分け（35状態・52辺、全状態が引き分け領域）、n=3 引き分け（5,702状態・18,697辺、後手必勝領域3,192状態が存在するが初期局面は引き分け）、n=4 後手必勝（2,790,043状態・20,650,824辺、先手必勝領域581,860・後手必勝領域2,208,183・引き分け0）。Go と Python の独立実装（行列式は Bareiss と Laplace）が n=2,3 で勝敗・状態数・辺数・領域サイズまで一致し、n=4 は状態数・辺数・禁止四点ハッシュで一致した。テストではミラー戦略をランダムな先手の応答に対して300試行シミュレーションし、後手が先に完成させないことを確認した。"
---

# 二色 Sim の厳密勝敗（n≤4）

## 1. ルール

二色版（パートザン型）の共円ゲーム：

- 両プレイヤーが交互に自分の色の石を空点へ置く（先手が1手目）。
- 自分の色の石集合の中に禁止四点組（同一円または同一直線上の4点）を
  完成させたプレイヤーは**その手で負ける**。
- 盤が埋まっても誰も完成させなければ引き分け。

通常版（K0001）との違いは負け条件の非対称化のみである：
完成の判定は自分の色の中だけで行われる。

## 2. 結果

| 盤 | 結果 | 到達状態数 | 辺数 | 先手必勝領域 | 後手必勝領域 | 引き分け領域 |
|---|---|---:|---:|---:|---:|---:|
| 2×2 | 引き分け | 35 | 52 | 0 | 0 | 35 |
| 3×3 | 引き分け | 5,702 | 18,697 | 0 | 3,192 | 2,510 |
| 4×4 | **後手必勝** | 2,790,043 | 20,650,824 | 581,860 | 2,208,183 | 0 |

- 2×2 は石数が足りず（各色最大2石）誰も4点を完成させられないため自明に引き分け。
- 3×3 は引き分けだが、後手必勝の到達状態が3,192存在する：
  先手はそれらを避ける（中心を取る等）ことで引き分けに持ち込む。
- 4×4 は後手必勝で、しかも**引き分け領域が空**である：
  到達可能な全ての局面から、どちらかが必ず完成させて負ける運命にある。
  これは K2197 のミラー定理（K₄=7 ≤ 16/2−1）の帰結と整合する。

## 3. 検証

- Go と Python の独立 retrograde が n=2,3 で全数値一致し、
  n=4 は状態数・辺数・禁止四点数まで一致した。
- 3値 retrograde の残存領域（未決着）は引き分けとして処理され、
  伝播の規則（自分の勝ち手があれば勝ち、全部が相手の勝ちなら負け）を
  両実装で共有している。
- ミラー戦略の直接シミュレーション（テスト）で、4×4 では
  ランダムな先手の列に対しても後手が先に完成させないことを確認した。

## 4. 限界と次の一手

- n=5（25点）は三値状態数が爆発的であり、現ソルバーでは未計算。
  対称性商（D4）による圧縮が次の課題。
- 奇数盤のミラー戦略（中心を取ってからの回転ミラー）は
  3×3 では完成を避けられない反例がある（中心＋3点が共円になる配置）ため、
  奇数盤の一般定理は単純なミラーでは得られない。3×3 が引き分けであることと
  整合した未解決の構造として残る。
- Eisenstein 盤（二色版）：菱形偶数 n は K2197 のミラー定理の系として
  後手必勝が証明済みであり（計算は不要）、六角形 R=1（7点）は本項の追補として
  引き分けを完全計算した（735状態・1,869辺、後手必勝領域327状態を含むが
  初期局面は引き分け。中心は禁止四点組に現れないフリーパスとして働く）。
  六角形 R=2（19点）は D6 正規化 retrograde（solver_hex）で **後手必勝** と
  解決した（正規状態2,382,897・辺22,660,998・引き分け残存0）。
  中心に固定点を持つ盤でも後手が勝つ点で、単純ミラーでは説明できない
  （中心ミラーの反例構造がこの盤では回避可能）。対称性なし版での照合は継続中。
