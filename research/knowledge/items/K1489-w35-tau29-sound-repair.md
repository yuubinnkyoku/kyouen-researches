---
id: K1489
title: "W(3,5) τ=29 の健全再証明 — dfsq.js（K1487 出版コード）の 3 欠陥を確定し、直線分岐列挙で 28 点非存在を独立に再確定。W(3,3) 完全国勢調査は 99 個・N=360 が K1465 と一致"
kind: verification
status: verified
topics: [geometry, search-methods, maximum-safe, verification]
aliases:
- sound repair of the W(3,5) tau=29 proof
- dfsq.js waste accounting defect
- census of W(3,3) blocking sets (99 at K=11)
- orbit-forced line-branching enumeration
relations:
- type: verifies
  target: K1487
  note: τ=29 の健全な独立再証明。K1487 の探索コード dfsq.js に 3 欠陥（D1 会計・D2 float tie・D3 共有バッファ）を発見・記録し、構造の異なる直線分岐列挙で同じ結論を再確定
- type: verifies
  target: K1465
  note: W(3,3) の K=11 完全国勢調査 99 個・N = 40·99/11 = 360 が K1465 の独立出版値と完全一致
- type: verifies
  target: K1478
  note: 29 点 witness の再検証（blocking 性・交差ヒストグラム {1:145,2:5,3:5,4:1}・Σ(c−1)=18）
- type: related
  target: K1600
  note: K(s) ラダーの K(5)=127 行の根拠を健全側に置き換える
- type: related
  target: K1490
  note: 本項の 106 witness が K1490 の pencil 構成で構造同定された（106/106 族内、k-profile 22 個 k∈{1,4}・84 個 k∈{2,3}）。軌道別目標 n_i と計数恒等式 9425·C(28,2) = Σ|O_i|·n_i = 3,562,650 も K1490 で確定
artifacts:
- path: research/experiments/w35-tau29-sound-repair-and-census-20261201/PROOF.md
  role: proof
  note: 欠陥の数学的証明・健全性契約・軌道論証・全結果の全文
- path: research/experiments/w35-tau29-sound-repair-and-census-20261201/censusS.js
  role: source
  note: 健全な直線分岐列挙（主実装・枝刈り P1-P4 すべて admissible、env MEMO=1）
- path: research/experiments/w35-tau29-sound-repair-and-census-20261201/censusS_ind.js
  role: verifier
  note: 独立実装（候補順序・データ構造・枝刈り起動条件すべて相違）
- path: research/experiments/w35-tau29-sound-repair-and-census-20261201/group_gen.js
  role: verifier
  note: transvection u⊥0 の BFS 閉包 G0=15000 元・9 ペア軌道・推移性 156/156 の軌道証明書生成
- path: research/experiments/w35-tau29-sound-repair-and-census-20261201/outputs/orbits_q5.txt
  role: data
  note: 9 ペア軌道 sizes [60,125,125,375,750,1500,3000,3000,3000]（sum 11935 = 156·155/2 − 156·5/2 − 検証項、Stab(0) ペア分割と整合）
- path: research/experiments/w35-tau29-sound-repair-and-census-20261201/outputs/k28_*.txt
  role: data
  note: W(3,5) K≤28 forced{0,a,b} 9 軌道代表の完全探索ログ（両実装・すべて 0 解 EXHAUSTED）
- path: research/experiments/w35-tau29-sound-repair-and-census-20261201/outputs/k29_partial_unique_0-1-2.txt
  role: data
  note: 'K29 部分国勢調査 forced{0,1,2}: 106 個の unique 29 点 blocking set（BUDGET で未完・部分結果）'
scope: W(3,5) τ=29 証明（K1487）の検証可能性の修復。旧実装 dfsq.js の欠陥分析、直線分岐による健全な全数列挙の再構築、W(3,3) での外部値による計数公式の検証、W(3,5) での健全再証明、および 29 点 blocking set 国勢調査の最初の部分結果。
evidence: "① dfq.js 欠陥確定: D1 会計 bug（waste は ΣC(c,2) を蓄積するが予算は Σ(c−1)=6K−156 と比較する。witness の ΣC(c,2)=26 > 18=Σ(c−1) が会計不一致の直接証拠。3 点以上の直線を含む解をすべて刈る。D2 浮動小数の tie-break。D3 共有 cand バッファによる枝の汚染）。② 健全な直線分岐列挙 censusS.js/censusS_ind.js を 2 実装で構築: 未カバー直線で分岐し既約 blocking set はすべて到達可能。枝刈り P1（既約性: 未カバー直線上の選択点を強制）、P2（点対称の同型刈りは不使用）、P3（結合 LP 双対: λ·u(p)>SCALE の λ は実行不可能として棄却。clamp すると不健全で q3 カナリアで実際に捕捉）、P4（サイズ上界）はすべて admissible。③ W(3,3) K=11 全数: 99 unique blocking set（両実装一致）。軌道ペア分解 Σ|O_i|n_i = 4455 = 99·C(10,2) が厳密に再現し、計数公式 X·C(K−1,2)=Σ|O_i|n_i, N=NP·X/K から N = 40·99/11 = 360 が K1465 の独立出版値と一致。④ W(3,5): G0=15000 元、9 ペア軌道（推移性 156/156 全チェック済み）。軌道代表ペア forced{0,a,b} の K≤28 を 9 ペアすべて 2 実装で完全探索しすべて 0 解・EXHAUSTED・TIMEOUT なし（最大 657571/638305 nodes）。論証: 点推移性 → WLOG 0∈B → 最小性より既約 → 直線分岐で捉えられる → 9 軌道代表ペア強制で被覆。τ ≥ 29 再確定、K(5)=127。⑤ 29 点 witness 再検証（blocking ✓・ヒストグラム {1:145,2:5,3:5,4:1}・Σ(c−1)=18）。⑥ K29 国勢調査は部分結果のみ: forced{0,1,2} 240 秒で 28,049,408 nodes STATUS BUDGET、262,623 raw → dedup 後 106 unique 29 点 blocking set（全数 blocking 性再検証済み）。同一集合への平均到達 ~2477 回、MEMO=1（訪問済み状態集合の重複除去）は q3 で健全検証済みだが q5 K29 では OOM。完全国勢調査は未完。"
---

# W(3,5) τ=29 の健全再証明と W(3,3) 完全国勢調査

## 位置づけ

K1487 は τ=29 の結論を出版したが、その探索コード dfsq.js に健全性を損なう 3 欠陥が
あった。本項は (a) 欠陥の確定、(b) 構造の異なる健全な列挙による同じ結論の再確立、
(c) W(3,3) での外部値による検証、(d) 29 点 blocking set 国勢調査の最初の部分結果、
をまとめる。

## dfsq.js の 3 欠陥（erratum）

1. **D1（会計）**: waste を Σ_{lines} C(c_L, 2) で蓄積するが、予算は
   Σ_{lines} (c_L − 1) = 6K − 156 と比較する。K=28 で予算 12 に対し、29 点
   witness を K=28 に写した場合の ΣC(c,2) は 26 > 18 = Σ(c−1) となり、
   3 点以上の直線を含む解が系統的に刈られる。**方向は conservative 側**（偽の
   非存在には向かない）が、witness 側の会計の記述と矛盾し検証可能性を損なう。
2. **D2（float tie）**: 浮動小数 λ の等号比較による tie-break が非決定的。
3. **D3（共有バッファ）**: 候補バッファが深さ間で共有され枝が汚染されうる。

K1487 の結論 τ=29 自体は本項の健全な再証明で維持される。

## 健全な直線分岐列挙（censusS.js / censusS_ind.js）

- 現在カバーされていない直線を 1 本選び、その直線上の各点で分岐する。
  最小 blocking set は既約（どの点を除去しても blocking が崩れる）なので、
  すべての既約 blocking set に到達可能。
- 枝刈り P1-P4 はすべて admissible:
  - P1 既約性: 未カバー直線上の点選択を強制。
  - P3 結合 LP 双対: λ·u(p) > SCALE の λ は当該ノードで実行不可能として
    棄却する（**clamp すると不健全**。この不健全化は W(3,3) カナリアで
    実際に検出され 99 解のうち 8 解が失われた）。
- 2 実装（候補順序・データ構造・起動深さすべて相違）が W(3,3) K=11 で
  99 unique に完全一致。

## W(3,3) 完全国勢調査（外部検証）

- K=11 forced{0} で **99 個** の unique blocking set（両実装一致、EXHAUSTED）。
- 7 ペア軌道分解: Σ|O_i|·n_i = 4455 = 99·C(10,2) が厳密に再現。
  計数公式 `X·C(K−1,2) = Σ|O_i|·n_i`（X=unique 数、n_i=軌道内重複到達数）、
  `N = NP·X/K`（NP=順序つき解数）により **N = 40·99/11 = 360**。
- これは K1465 の独立出版値と完全一致し、軌道計数の公式そのものが
  外部値で検証された。

## W(3,5) τ=29 の健全再証明

- 群側: transvection u⊥0 の BFS 閉包 **G0 = 15,000 元**、9 ペア軌道
  sizes [60, 125, 125, 375, 750, 1500, 3000, 3000, 3000]（和 11935）、
  点推移性 156/156 を全チェック。
- 9 軌道代表ペア {1,2},{1,6},{1,31},{1,56},{6,7},{6,8},{6,11},{6,12},{6,13} の
  forced{0,a,b} K≤28 を 2 実装で完全探索: **すべて 0 解・EXHAUSTED・TIMEOUT なし**
  （主実装 nodes 281353〜657571、独立実装 89131〜638305）。
- 論証: 点推移性 → WLOG 0∈B → 最小性より既約 → 直線分岐ですべて捉えられる →
  Stab(0) の 9 ペア軌道代表の強制で被覆。よって **τ ≥ 29**。
- τ ≤ 29: 29 点 witness 再検証（blocking ✓、ヒストグラム {1:145,2:5,3:5,4:1}、
  Σ(c−1)=18、各点ちょうど 5 本の private line）。
- 結論: **τ = 29、K(5) = 127**（K1487・K1600 と同じ値、健全な経路で再確定）。

## 29 点 blocking set 国勢調査 — 部分結果

- forced{0,1,2}（1/9 軌道代表ペア）を 240 秒探索: 28,049,408 nodes、
  STATUS BUDGET で未完。262,623 raw 到達 → dedup 後 **106 個**の unique
  29 点 blocking set（全数の blocking 性を再検証済み）。
- 同一集合への平均到達回数 ~2477。MEMO=1（訪問済み状態集合による重複除去）は
  W(3,3) で健全性を検証済み（99 解が各 1 回、ノード数不増）だが、
  W(3,5) K29 ではメモリ不足で使用不能。
- 完全国勢調査には長時間実行・canonical branching・ディスク dedup が必要。
  部分結果として 106 個の実在サンプルと到達統計を出版する。

## 限界と後続課題

- K29 国勢調査は部分結果（1/9 の軌道代表ペア・未完了探索）。106 は下界サンプル
  であり総数ではない。
- 完全国勢調査のための canonical branching（到達順に依存しない同型初期化）の設計が
  次の実行可能課題。11×11 長期レーンに影響する枝刈り・計数公式の知見
  （軌道計数の外部検証済み公式、P3 clamp 不健全化の実例）は PROOF.md に記録済み。


## 追記（2026-12-01、K1490 による構造同定）

- K29 部分国勢調査の 106 unique witness はすべて K1490 の pencil 族
  B(r;T₁..T_k) に属する（族メンバーシップ 106/106、ベクトルモデル列挙 +
  line bitmask による blocking 再検証）。k-profile: 22 個は k∈{1,4} の分解を、
  84 個は k∈{2,3} の分解を持つ。
- 軌道別目標（三重組 {0,a,b} を含む族集合数）: {1,2}:165, {1,6}:0,
  {1,31}:0, {1,56}:150, {6,7}:615, {6,8}:615, {6,11}:150, {6,12}:454,
  {6,13}:454。計数恒等式 Σ|O_i|·n_i = 9,425·C(28,2) = 3,562,650 が厳密成立
  （本項の公式 X·C(K−1,2) = Σ|O_i|·n_i と同形、X=9,425 は族側の値）。
  {0,1,6}・{0,1,31} を含む族集合は 0 個なので、これらの分岐で K=29 の解が
  見つかれば pencil 型でない最小 blocking set（分類予想の反例）になる。
  両分岐の探索は STATUS BUDGET で未完（K1490 outputs/probes_BUDGET.txt）。
- 族の全列挙: 140,400 インスタンス・50,700 distinct 集合（うち 0 を含む 9,425）。
  family_q5.json は 6.4MB のため sha256 のみ K1490 に記録し、スクリプトで再現可能。
