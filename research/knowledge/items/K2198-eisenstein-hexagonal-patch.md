---
id: K2198
title: "六角形 Eisenstein パッチの勝敗と容量 — R=1 は後手勝ち、R=2 は先手勝ちで勝ち初手は中心 (0,0) のみ・空盤 Grundy は 3、R=3 は K=11・s=6 を確定。菱形パッチ（K2181）との違いは切り取り方だけであり、勝敗列が変わる"
kind: computation
status: computed
topics: [geometry, grundy, maximum-safe, maximal-safe, verification]
aliases:
- hexagonal Eisenstein patch winners and capacities
- the unique winning first move at the centre of the radius-2 hexagonal patch
- patch shape changes the outcome in the triangular lattice game
relations:
- type: extends
  target: K2181
  note: "K2181 は菱形パッチ B_n を解いた。本項は同じ三角格子で切り取り方だけを六角形 H_R に変え、判定・エンジンを共有しつつ勝敗列が変わることを示す。R=2（19点）の勝者は先手で空盤 Grundy 3、菱形 n=4（16点）も先手・Grundy 3 だが、勝ち初手の様子は異なる（菱形は10点、六角形は中心のみ）"
- type: depends_on
  target: K0001
  note: "標準の共円ゲームのルールをそのまま使う（禁止は同一円または同一直線上の4点）"
artifacts:
- path: research/experiments/eisenstein-hexpatch-20261212/geom_hex.py
  role: source
  note: "H_R の点集合と D6 群（60°回転・反射で生成、位数12を assert）。禁止判定は ../eisenstein-lattice-20261212/geom.py から import し、再導出しない"
- path: research/experiments/eisenstein-hexpatch-20261212/engine.py
  role: solver
  note: "安全集合列挙・Grundy DP・D6 軌道数・Python 分枝限定・最小極大探索"
- path: research/experiments/eisenstein-hexpatch-20261212/solver/bnb.go
  role: solver
  note: "R=3 の最大安全サイズを確定する Go 分枝限定（5,354,546 ノードで完走）。Python 側の分枝限定は 3,000,001 ノードで上限に達し同じ下界 11 を与えた"
- path: research/experiments/eisenstein-hexpatch-20261212/run_all.py
  role: solver
  note: "決定的ドライバ。Go があれば Go B&B も実行し証人を Python 側で再検査する"
- path: research/experiments/eisenstein-hexpatch-20261212/test_hex.py
  role: verifier
  note: "7 テスト：点数 1/7/19/37、群の位数12と等長性、2判定の一致（R≤2 全四点組）、R=1 の禁止が外周6点の15組に限ること。2026-12-12 再実行 OK"
- path: research/experiments/eisenstein-hexpatch-20261212/output/results.json
  role: data
  note: "R=0..3 の全結果。sha256 は experiment README に記載"
scope: "六角形パッチ H_R = {(i,j) : max(|i|,|j|,|i+j|) ≤ R}。R≤2 は全安全局面の Grundy まで完全計算。R=3 は禁止四点数（両判定で一致）、K_3=11（Go 分枝限定で完全証明、証人を Python 側で再検査）、s_3=6（サイズ3,4,5の完全排除＋サイズ6証人）までで、Grundy は未計算（37点では安全局面列挙が重い）。R=3 の Python 分枝限定はノード上限で止まり下界11を与えたが、Go 版が完走して確定値を裏付けた。"
evidence: "結果：R=1 点7・禁止15（外周6点の4点組すべてが共円、中心を含む禁止四点は0）・後手勝ち・g(空)=0・K=s=4・安全局面84（Grundy分布は0と1が42ずつ）。R=2 点19・禁止324（D6軌道44）・先手勝ち・g(空)=3・K=8（12配置・1軌道）・s=5（45配置・6軌道）・安全局面17,864・分布 0:5197 1:5416 2:4518 3:2190 4:507 5:36、勝ち初手は中心 (0,0) のみ。R=3 点37・禁止3,096（D6軌道335、両判定一致）・K=11（Go 分枝限定 5,354,546 ノードで exhausted、証人は Python 側でも全禁止四点組に対して安全を確認）・s=6（サイズ3:7,699ノード、4:62,965、5:357,883 の各完全探索で不存在、サイズ6証人を発見）。"
---

# 六角形 Eisenstein パッチ

## 1. 設定

三角格子（Eisenstein 整数）の切り取り方を菱形（K2181）から六角形に変える：
`H_R = {(i, j) : max(|i|, |j|, |i+j|) ≤ R}`（第三座標 −i−j の立方体ノルム）。
点数は 1, 7, 19, 37…で、対称群は位数 12 の D6
（60° 回転 `(i,j) ↦ (−j, i+j)` と反射 `(i,j) ↦ (j,i)` で生成）。
ルールと禁止判定は K2181 と同一で、判定コードも共有する。

## 2. 結果

| R | 点数 | 禁止四点 | 勝者 | g(空盤) | K | s | 安全局面数 |
|---:|---:|---:|---|---:|---:|---:|---:|
| 0 | 1 | 0 | 先手 | 1 | 1 | 1 | 2 |
| 1 | 7 | 15 | 後手 | 0 | 4 | 4 | 84 |
| 2 | 19 | 324 | 先手 | 3 | 8 | 5 | 17,864 |
| 3 | 37 | 3,096 | — | — | 11 | 6 | — |

要点：

- **R=2 の勝ち初手は中心 (0,0) の 1 点のみ**である。空盤 Grundy は 3。
  菱形 n=4（16点、先手・g=3・勝ち初手10点）と比べると、勝者は同じだが
  勝ち初手の構造が全く異なる。
- R=1 では中心を含む禁止四点が存在しない（外周6点は同一単位円上にあるため
  その4点組15個だけが禁止）。K=s=4 で、全ての極大配置が最大配置と一致する。
- K は 1,4,8,11 と増加し、菱形の K_n=1,4,5,7,10,12 と同規模だが一致はしない。
- s は 1,4,5,6 と増加する（菱形は 1,4,4,5,5,6）。

## 3. 検証

- 2 判定（整数行列式と Q(√3) 外接円）の一致を R≤2 の全四点組と
  R=3 の全四点組（66,045組中3,096禁止）で確認した。
- D6 群の位数12・閉包・禁止四点組の保存・等長性（ノルムと双線形形式の保存）を assert。
- R=3 の K=11 は Python 分枝限定（3,000,001 ノードで上限到達、下界11）と
  Go 分枝限定（5,354,546 ノードで完走）の両方で得られ、証人は
  Python 側で全禁止四点組に対して安全であることを再検査した。
- s_3=6 はサイズ3,4,5の完全探索での不存在とサイズ6証人で確定した。

## 4. 限界と次の一手

- R=3（37点）の Grundy は未計算。安全局面の列挙は専用化が必要。
- 中心付き菱形（正六角形に近い切り取り方）や、辺の長さが偶奇で変わる
  「準菱形」パッチなど、パッチ形状の系統的な比較は未調査。
  K2181 との対照で「同じ格子でも切り取り方で勝敗列が変わる」ことは
  示されたが、形状パラメータと勝敗の関係の一般形は開いている。
