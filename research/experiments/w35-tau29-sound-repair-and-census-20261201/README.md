# w35-tau29-sound-repair-and-census-20261201

K1487（τ(W(3,5)) = 29）の出版探索コードへの erratum（3 欠陥）と、
健全な直線分岐列挙による τ = 29 の再証明、W(3,3) での国勢調査公式の全数検証。
詳細は PROOF.md。

## 内容

- `PROOF.md` — erratum の解析、健全性契約、軌道論証、全結果。
- `build_board.py` — W(3,q) board の自前再構成（q=3: `board3.txt`、q=5: `board.txt`）。
- `group_gen.js` — transvection 生成 G0 の明示 BFS 閉包、点推移性とペア軌道分解
  （`outputs/orbits_q*.txt`）。
- `censusS.js` / `censusS_ind.js` — 健全な直線分岐列挙の 2 実装。
  `node censusS.js <board> <forced,points> <seconds> <K> [mode]`
  （mode sol/first。exit 0 = 完全探索、2 = first で発見、3 = 時間予算）。
- `check_witness.js` — 出版 29 点 witness の blocking 性・ヒストグラム検証
  （出版ラベリングの board `board_pub.txt` に対して実行）。
- `outputs/` — すべての実行出力。
  - `q3_canary_*` — W(3,3) K=11 forced{0}（99 unique、両実装一致）。
  - `q3_orbit_*` / `q3i_orbit_*` — W(3,3) 7 軌道国勢調査（Σ|O_i|n_i = 4455 = 99·45）。
  - `k28_*.txt` / `ki28_*.txt` — W(3,5) K≤28 の 9 部分問題（両実装、
    すべて count=0・EXHAUSTED）→ τ ≥ 29。
  - `witness_check.txt` — witness 再検証（Σ(c−1)=18、ΣC(c,2)=26）。
  - `k29_partial_*` — K=29 部分結果（軌道 {1,2}、未完了・106 unique・下界例示）。

## 主結果

1. τ(W(3,5)) = 29（K(5) = 127）は 2 実装の完全探索で健全に再確定。
2. W(3,3) 最小 blocking set 総数 360 が計数公式経由で再現（K1465 と一致）。
3. 29 点国勢調査は未完了（部分結果のみ）。
