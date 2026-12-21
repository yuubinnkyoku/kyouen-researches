# 2026-12-01 W(3,5) τ=29 健全再証明・erratum・K29 部分国勢調査（高速レーン）

## 概要

K1487（τ=29）の出版コード dfsq.js に 3 欠陥があることを確定し、構造の異なる
健全な直線分岐列挙で同じ結論を再確立した（K1489）。あわせて W(3,3) の完全国勢調査
（99 unique、N=360）で軌道計数公式を外部値で検証し、29 点 blocking set の
国勢調査の最初の部分結果（106 unique）を得た。

## 成果

1. **dfsq.js の 3 欠陥を確定**（コード検査で数学的に証明可能）:
   - D1 会計 bug: waste は ΣC(c,2) を蓄積するが予算は Σ(c−1)=6K−156 と比較。
     witness の ΣC(c,2)=26 > 18=Σ(c−1) が直接証拠。3 点以上の直線を含む解を
     すべて刈る（方向は conservative 側）。
   - D2 浮動小数 tie。D3 共有 cand バッファ。
2. **健全な直線分岐列挙を 2 実装で構築**（censusS.js / censusS_ind.js）:
   未カバー直線で分岐し既約 blocking set はすべて到達可能。
   枝刈り P1-P4 すべて admissible（P3 結合 LP 双対で λ·u(p)>SCALE の λ は
   実行不可能として棄却。clamp すると不健全で、W(3,3) カナリアで 99 解のうち
   8 解が失われることで実際に捕捉）。
3. **W(3,3) 全数検証**: K=11 forced{0} で 99 unique（両実装一致）。
   N = 40·99/11 = 360 が K1465 の独立出版値と完全一致。
   7 軌道ペア分解でも Σ|O_i|·n_i = 4455 = 99·C(10,2) が厳密に再現。
   計数公式 `X·C(K−1,2)=Σ|O_i|n_i`、`N=NP·X/K` が外部値で完全検証された。
4. **W(3,5) τ≥29 の健全再証明**: G0=15000 元（transvection u⊥0 の BFS 閉包）、
   9 ペア軌道 sizes [60,125,125,375,750,1500,3000,3000,3000]、推移性 156/156。
   軌道代表ペア 9 組の forced{0,a,b} K≤28 を 2 実装で完全探索し、
   すべて 0 解・EXHAUSTED・TIMEOUT なし（主実装 281,353〜657,571 nodes）。
   29 点 witness 再検証（histogram {1:145,2:5,3:5,4:1}、Σ(c−1)=18）→ **τ=29, K(5)=127**。
5. **K29 国勢調査の部分結果**: forced{0,1,2} を 240 秒、28,049,408 nodes で
   STATUS BUDGET（未完）。262,623 raw → dedup 後 **106 unique 29 点 blocking set**
   （全数 blocking 性再検証済み）。同一集合への平均到達 ~2477 回。
   MEMO=1（訪問済み状態集合による重複除去）は q3 で健全検証済み
   （99 解各 1 回・nodes 不増）だが q5 K29 では OOM。

## 実験

`research/experiments/w35-tau29-sound-repair-and-census-20261201/`
（PROOF.md、censusS.js、censusS_ind.js、group_gen.js、build_board.py、
check_witness.js、board*.txt、outputs/ 40 ファイル）

## 知識反映

- K1489（新規）: τ=29 の健全再証明・erratum・W(3,3) 完全国勢調査・K29 部分結果
- K1487（更新）: erratum セクション・verified_by→K1489・K1489 実験の PROOF.md 追加
- K1477（更新）: τ=29 の根拠に K1489 を追加（二重化）

## 次の実行可能課題

- K29 完全国勢調査: canonical branching（到達順に依存しない同型初期化）の設計と
  ディスク dedup。残り 8 軌道代表ペアの実行。
- 11×11 長期レーンへの接続: 軌道計数公式（外部検証済み）と P3 clamp 不健全化の
  実例は大規模探索の枝刈り設計に直接効く。
