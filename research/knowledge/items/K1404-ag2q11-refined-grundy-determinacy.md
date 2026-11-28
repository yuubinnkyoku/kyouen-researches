---
id: K1404
title: "AG(2,q) s=2 の refined Grundy 決定性 — 個数プロファイルは q=11 で不十分、depth-2 (profile + 子M多重集合) で完全決定"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- profile refinement does not restore M-determinacy at q=11
- depth-2 geometric determinacy of Grundy for AG(2,q) s=2
relations:
- type: related
  target: K1388
  note: M(S) 決定性 (q=9 はプロファイルで分離・q=11 は崩壊)。本項目はそのレジューム課題「q=11 でプロファイル拡張は成り立つか」を決着: 成り立たない
- type: related
  target: K1389
  note: AG(2,11) 完全スペクトル。混合 7 シグネチャの全数は本項目の基準値 (全盤 513,473,180 未決定) と一致
- type: related
  target: K1298
  note: 一様パリティ則 (single-M は (t-k) mod 2)。本実験の全キー計算でも違反 0
- type: related
  target: K1353
  note: 錐＋枠二重数え上げ法 (本実験の手法基盤)
- type: related
  target: K1402
  note: AG(2,8) s=2 (偶素体冪)。本項目は q=5,7,9,11 のみで q=8 は未調査
artifacts:
- path: research/experiments/ag2q11-refined-determinacy-20261128/out/refined_q11.json
  role: data
  note: q=11 の refined 分類 (混合 (k,M) 7 シグネチャ→プロファイル後 7 クラス 1,680 位置・witness 56 mask)
- path: research/experiments/ag2q11-refined-determinacy-20261128/out/level2_q11.json
  role: data
  note: q=11 の A/B/C/D キー別分類 (B/D は唯一の 90 位置混合クラス、C は 0)
- path: research/experiments/ag2q11-refined-determinacy-20261128/out/level2_q5.json
  role: data
  note: q=5 の A/B/C/D 分類 (すべて混合 0)
- path: research/experiments/ag2q11-refined-determinacy-20261128/out/level2_q7.json
  role: data
  note: q=7 の A/B/C/D 分類 (すべて混合 0)
- path: research/experiments/ag2q11-refined-determinacy-20261128/out/level2_q9.json
  role: data
  note: q=9 の A/B/C/D 分類 (すべて混合 0・K1388 の q9 プロファイル分離を包含)
- path: research/experiments/ag2q11-refined-determinacy-20261128/out/refined_q11_node_verify.json
  role: data
  note: node BigInt 独立実装の検証 (混合 7 クラス同一)
scope: AG(2,q)（q=5,7,9,11）の s=2 キャップゲームにおける「G(S) はどの幾何不変量キーまで関数になるか」。
profile(S) = S を含む極大キャップのサイズ別個数、childM(S) = {M(S∪p) : p は合法手} の多重集合。
evidence: 各盤で三角形 F={0,1,q} の錐 (cone_size 57/993/21353/476720) の完全 Grundy DP。
プロファイルは錐内極大位置の submask 蓄積 (q=11 で work 34,688,256)。
検証: (1) 自前 DP 全集計が出版錐 JSON (K1388/K1389 kit・sha256 pin) と完全一致、
(2) 二重計数恒等式 Σ_{|S|=k} profile(S)[t] = #size-t 錐内極大 × C(t-3,k-3) が全 (k,t) で厳密成立、
(3) 独立アルゴリズム (増加順 DFS) で q=11 混合クラス全 1,680 位置 + 無作為 3,000 位置のプロファイル全件一致、
(4) 全混合クラスの構成員再列挙・witness 56 mask のキー再導出一致、
(5) node BigInt 独立実装 (盤・DP・プロファイル DFS が別実装) で refined 混合 7 クラス・level2 B/C/D 混合クラス集合が 4 盤すべて同一、
(6) 宣言 (commit 720b751c・publish-then-execute・宣言前 scratch 開示) の事前登録値と fresh 再実行が完全一致 (出力 byte-identical)。
結果: A=(k,M,profile) は q=9 まで完全決定 (q=9 の単一例外 5|7.8.9 を含めて分離・K1388 の再現) するが
q=11 では 7 クラス・錐内 1,680 位置 (全盤 22,360,800 = 0.719%) が未決定のまま残る
(3 値混合 6|8.9 は {1,3} 240 と {0,3} 120 の 2 クラスに分裂し 3 値クラスは消滅)。
B=(k,M,childM多重集合) は q=5,7,9 で完全決定、q=11 では唯一の混合クラス 90 位置
(シグネチャ 5|8.9.10.12、G∈{1:30,2:60}、子 39 個の M 多重集合 {8.9×11, 8.9.10×21, 8.9.12×7}、全盤 2,395,800 = 0.077%)。
D=純子シグネチャ多重集合でも同一の 90 位置 (点ラベル順を含む人工キーは AGL 不変でなく過大決定性を与えるので採用しない)。
C=(k,M,profile,childM多重集合) は 4 盤すべてで混合クラス 0、すなわち
G(S) は「S を含む極大キャップのサイズ別個数」と「各合法手で伸ばした位置の極大キャップサイズ集合の多重集合」
というゲーム独立な幾何データ (depth 2) の関数である。
基準: (k,M) のみでは q=11 で全盤 513,473,180 (16.51%) が未決定 (K1389 一致)。
AGL(2,q) 三角形推移性により錐→全盤 (3,109,816,887 局面) に転写 (キー値は F 非依存)。
---

# refined Grundy 決定性定理 (有限全計算)

## 定理 (q=5,7,9,11, 有限全計算による)

キーごとの「G が決まらない位置」(錐内 / 全盤換算、AGL(2,11): N3=266,200):

| q | (k,M) | +profile | (k,M,childM) | 純子シグネチャ | (k,M,profile,childM) |
|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 |
| 9 | 75 / 583,200 | 0 | 0 | 0 | 0 |
| 11 | 38,092 / 513,473,180 | 1,680 / 22,360,800 | 90 / 2,395,800 | 90 / 2,395,800 | **0** |

- q=9 の (k,M) 未決定 75 位置は profile で完全分離 (K1388 の結果の包含的再現)。
- q=11 では profile だけでは 7 クラス残る (うち 6|8.9 の 3 値混合は 2 値クラス 2 個に分裂)。
- q=11 の depth-2 障害はシグネチャ `5|8.9.10.12` の 90 位置 (G∈{1,2}) ちょうど 1 クラス。
- profile + childM 多重集合で全 4 盤が完全決定。

## 注意

- 有限盤の完全計算による主張であり一般 q への外挿ではない。q=13 (錐法で到達可能・
  C 実装は 169 点 > 128 bit の拡張が必要) と q=8 (偶素体冪) は次課題。
- childM は「合法手すべての子」の幾何データで、子の G が子の (k,M) で決まらない
  場合にも mex として親の G が決まることまで含めて有限全計算で示している
  (機構の一般証明ではない)。
- 標準 11×11 盤の verdict は消費しない (全時点 UNKNOWN)。
