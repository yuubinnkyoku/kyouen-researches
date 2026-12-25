# w37-near-repair-overlap2-20261226

修復可能性の探索: 固定 2-cover `Y0` の最良射影像（overlap 2）から出発し、
`Y0` と素な 2-cover を得るための厳密な近傍排除。

## 結果

- K3290 の全 PSp/GSp 軌道のうち最小 overlap は 2。PSp witness
  `M2=[[6,1,6,1],[1,1,0,0],[0,4,4,3],[0,4,6,3]]` は `Z=M2(Y0)` を 2-cover に移し、
  `Y0∩Z={103,117}`（互いに素な 2 直線）だけが重なる。
- `Zfree=Z\Y0` は 98 本の自由直線。各点の荷重は **{1:16, 2:384}**（L1 欠損16）。
  欠損点集合 D は 2 本の互いに素な直線 E={103,117} の和集合（16点）。
  残り自由直線 U（202本）のうち、D に2点以上乗るのはちょうど8本で、
  それらは D を8つのペアに分割し、D に1点乗るのは64本、0点は130本。
  `Zfree` 側で D に1点乗るのは16本、0点は82本。従って1本の追加で D に
  寄与できるのは最大2点。削除本数 `r=|R|`、追加 `a=|A|=r+2`（最終100本）なら
  編集数 `|A|+|R|=2r+2`、D の荷重を満たすには `2a≥16` → `r≥6`。
  `r=6` は A が8本の「両Eに交わる」直線に一意に強制されるが、その8本が
  D 以外に作る48点（荷重1）を覆う `Zfree` 側の直線が無く不可能（構造で排除）。
- 編集上限付き SAT は `K=14,16,18,20,22,24,26,28,30,32,34,36,38,40` の全てで
  **UNSAT**。CaDiCaL195 の DRAT 証明を生成し、drat-trim が全件
  `s VERIFIED`（exit 0）。従って overlap-2 seed `Zfree` から編集距離 **40 以下**
  の場所に、`Y0` と素な 2-cover は存在しない（距離は偶数なので次は42以上）。
- K42 は証明なしソルバで UNSAT（442.1 s）、K44 も UNSAT（733.4 s）と観測したが、
  本項では **未証明の補助観測**として分離する。生の CNF/DRAT は大きい
  （K40 の DRAT は 124,000,893 bytes）ため commit せず、SHA-256 を記録。

## 境界付き SAT 符号化（`bounded_sat.py`）

`Y0` を除く300自由直線に変数 `x_l`。各点には自由直線がちょうど6本あり、
- exactly-2-of-6: at-most-2 の `C(6,3)=20` 個の負3節と、at-least-2 の6個の正5節。
  400点で 10,400 節。変数300。
- 編集数: `Zfree` の各直線は外れたら1（literal `-x_l`）、`U` の各直線は入ったら1
  （literal `x_l`）、計300 literal の `AtMost(K)` を totalizer で符号化。
- 計 2,788 変数・57,739 節（K14..40 共通サイズ）。
- SAT witness なら `verify_lines` が100本・Y0と素・全点荷重2・和集合200本/荷重4
  を検証する。全件 UNSAT なので witness 分岐は未行使だが、符号化は手順として明示。

`|A|-|R|=100-98=2` は全点荷重が2であることから従う。`K` は偶数だけ調べればよく、
UNSAT は K について単調減少（Kを増やすと制約が緩む）なので、K40 の UNSAT は
それ以下の全 K を覆う。ただし証明は各 K を独立に drat-trim 検証している。

## 証明検証表（`proof_summary.jsonl`）

証明付き実行は CaDiCaL195 (`pysat.solvers.Solver(..., with_proof=True)`)、検証は
drat-trim（upstream `drat-trim.c` を `gcc -O2 -Dgetc_unlocked=getc` でビルド）を
別プロセスで実行。全件 `drat_exit=0`, `verified=true`。`wall_s` は CNF生成・SAT・
DRAT書き出し・検証を含む。

| K | 証明なし solve_s | 証明付き wall_s | DRAT bytes | 検証 |
|---:|---:|---:|---:|---|
| 14 | 1.15 | 3.5 | 670,753 | VERIFIED |
| 16 | 1.11 | 4.4 | 882,314 | VERIFIED |
| 18 | 1.72 | 6.4 | 1,614,621 | VERIFIED |
| 20 | 2.97 | 6.3 | 1,370,674 | VERIFIED |
| 22 | 3.23 | 9.0 | 3,166,483 | VERIFIED |
| 24 | 7.18 | 8.8 | 4,279,528 | VERIFIED |
| 26 | 10.78 | 13.2 | 5,418,387 | VERIFIED |
| 28 | 12.71 | 17.8 | 9,354,879 | VERIFIED |
| 30 | 15.01 | 27.3 | 12,339,118 | VERIFIED |
| 32 | 35.62 | 38.8 | 18,136,941 | VERIFIED |
| 34 | 60.63 | 76.6 | 35,309,962 | VERIFIED |
| 36 | 92.91 | 130.0 | 54,725,140 | VERIFIED |
| 38 | 143.53 | 176.4 | 74,850,654 | VERIFIED |
| 40 | 240.92 | 295.8 | 124,000,893 | VERIFIED |

証明なしの追加観測: K42 UNSAT 442.147 s、K44 UNSAT 733.384 s
（`log_o2_K42.txt`, `log_o2_K44.txt`。DRAT 未検証なので定理には含めない）。
各 K の CNF は 1,028,032 bytes、SHA-256 と DRAT の SHA-256 は
`proof_summary.jsonl` に全件記録。生 CNF/DRAT/検証ログは scratch 側にのみ残し、
本ディレクトリには小さい実行ログと digest だけを置く。

## 適切な主張範囲

これは **K3290 の overlap-2 seed の近傍（編集距離≤40）** に限定した証明付き
計算。任意の抽象 2-cover Z が Y0 と素に存在しないことは証明しない。
K3290（射影軌道の全数）・K3291（Singer 不変 4-cover 12個の非分割）と合わせて、
固定 Y0 を m=4 に拡張する道のうち「射影像」「Singer 不変な既知 4-cover の分解」
「最良射影像からの近傍」が閉じた。非射影同値で遠い 2-cover を入れ物とする
一般問題は未決のまま。

## ファイルと再実行

このディレクトリは scratch 作業から正準スクリプト・証拠だけを抜き出して整理した。
`REPORT.md` は作業者が書いた詳細報告で、保存時に scratch 固有のパス表記だけ
相対パスへ正規化した（数値・主張は不変）。探索途中の旧 overlap-3 seed 用の
probe や MILP 補助は本結果に不要なので収録しない。

- `geom.py`, `verify_seeds.py`, `seed_verification.json`: 独立な座標・J・Y0 の
  読み込み、M2/M3 のシンプレクティック性・順像・荷重・重なり検証。
- `residual_overlap2.py`, `residual_overlap2.json`: 欠損点 D16 の構造、U/Zfree の
  寄与分類、r≥6 の下界、r=6 の全数排除、100直線 superset benchmark。
- `bounded_sat.py`: 境界付き SAT の正準実装。例:
  ```powershell
  python bounded_sat.py 40 cadical195 --seed o2 --proof proof.drat --dump-cnf cnf.cnf --save-json record.json
  ```
  `--save-json` は SAT witness 用。UNSAT では stdout の JSON に proof_lines を記録。
- `run_proofs.ps1`: K=14..40 の CNF/DRAT 生成・drat-trim 検証・SHA-256 記録を
  再実行するスクリプト（既定は `proofs_run/` へ出力）。
- `log_o2_K*.txt`: 証明なし実行ログ、`log_o2_K*_proof.txt`: 証明付き実行ログ、
  `drat_o2_K*.log`: drat-trim の `s VERIFIED` 出力。
- `proof_summary.jsonl`: K14..40 の CNF/proof SHA-256、bytes、wall、検証成否。
- `results_summary.json`: 集約結果。`REPORT.md`: 詳細な一次報告（K=14 の CNF
  SHA-256、正準スクリプトがその CNF を再現することの確認を含む）。

AI 探索の記録は別ディレクトリ `w37-y0-ai-scouting-20261226` にあり、
本結果は auditor の full-GSp histogram が与えた
真の最小 overlap-2 witness を出発点にした。以前の overlap-3 seed の r≥8 等の探索は
本結果に含めない。
