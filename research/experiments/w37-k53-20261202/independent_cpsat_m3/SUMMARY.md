# W(3,7) の 3-ovoid に対する CP-SAT 直接攻撃（BLP Question 9.1, q=7）

2026-12-02。目的: **W(3,7) は 3-ovoid（150 点、400 直線すべてとちょうど 3 点で交わる）を持つか**
= Bamberg–Law–Penttila, *Combinatorica* 29 (2009) 1–17, **Question 9.1** の q=7 の場合。

これまでの試み（(a) spread 横断 + extras の CDCL: 全 UNKNOWN、(b) 局所探索: F=8 で停滞、
(c) LP/ILP: 時間切れ）とは別に、**400 変数の直接符号化に CP-SAT のネイティブ基数制約**を
使う。CP-SAT は K(1) の兄弟インスタンスで totalizer+CDCL より桁違いに強かった
（q=5 の対照を 1.0 s で閉じた）ので、その強さをこの問題に移すのが狙い。

## 1. 盤（board）

`research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`
（400 点、400 直線、8 点/直線、`srg(400,56,6,8)`）。

本ディレクトリの `w3q_board.py` は座標から W(3,q) を独立に再構成し、
q=7 では**共有盤と完全一致**することを確認済み（`boards/w37_board_rebuilt.txt`、
`compare ... identical = True`）。較正用に `boards/w35_board.txt`（156 点/156 直線）と
`boards/w33_board.txt`（40 点/40 直線）も同じコードで生成した。

m-ovoid の定義: `|S| = m(q²+1)` かつ全直線がちょうど m 点で交わる。q=7 では
m=3 で 150 点、m=5 で 250 点。3-ovoid の補集合は 5-ovoid（BLP Lemma 3.1）。

## 2. モデル（`cpsat_m3.py`）

直接符号化（spread 還元なし、点変数 400 個）:

```
x_p ∈ {0,1}                                  p = 0..399（点）
各直線 L（400 本）:  Σ_{p∈L} x_p == m        ← CP-SAT のネイティブ基数制約
对称性破り:  x_{p0} == 1                       p0 = 0
对称性破り:  x_{p1} == 1                       p1 = 8（p0 を通る直線 L0 の 2 番目の点）
冗長行（含意）: Σ_{r∈p⊥} x_r + q·x_p == m(q+1) （全 400 点）
冗長行: Σ_p x_p == m(q²+1)
```

### 对称性破りの健全性（重要）

- `x_{p0} = 1`: Sp(4,q) は点に推移的に作用する。m ≥ 1 の m-ovoid は空でないから、
  適当な g で g(O) ∋ p0 にできる。よって SAT/UNSAT は不変（約 400 倍の削減）。
- `x_{p1} = 1`: p0 と L0 の固定群は L0 上に SL(2,q) = PSL(2,q) を誘導し、これは
  L0 の q+1 点上 2-推移的。m ≥ 2 なら g(O) ∩ L0 = {p0} ∪ A, |A| = m−1 ≥ 1 で、
  A の元を p1 に写せる。よって SAT/UNSAT は不変（さらに約 q = 7 倍）。
  **m = 1 では sym=1 のみを使う**（m−1 = 0 で 2 番目の破りが使えないため）。
- 冗長行は線和制約の線形結合なので、モデルの解集合を変えない（CP-SAT の伝播を強めるためだけ）。

`model.Validate()` が空であることを求解前に確認している。
`--mode max`（全直線 ≤ m で |S| 最大化）も実装した（K(m) 用）。

## 3. 較正（答えが既知の小さい場合）

| タグ | 盤 | m | 期待 | 結果 | 時間 | 検証 |
|---|---|---:|---|---|---:|---|
| `calib_q3_m3` | W(3,3) | 3 | UNSAT（奇数 q に ovoid なし → 補集合が 1-ovoid） | **INFEASIBLE** | 0.02 s | — |
| `calib_q5_m3` | W(3,5) | 3 | SAT（78 点、BLP/CCEM） | **OPTIMAL (SAT)** | 0.33 s | 78 点、156 直線すべて 3 点で **PASS** |
| `calib_q7_m1` | W(3,7) | 1 | UNSAT（奇数 q に ovoid なし、古典的） | **INFEASIBLE** | 2.9 s | — |
| `calib_q7_m4` | W(3,7) | 4 | SAT（BLP Cor 5.2, hemisystem） | **OPTIMAL (SAT)** | 25.4 s | 200 点、400 直線すべて 4 点で **PASS** |
| `calib_q7_m2` | W(3,7) | 2 | SAT（BLP Cor 5.2） | **UNKNOWN** (300 s) | — | — |

5 件中 4 件が期待どおり。**m=2 だけは 300 s で解けなかった**（探索の失敗であって
モデルの誤りではない。兄弟実行の既知 2-ovoid を検証器に通すと 100 点・400 直線すべて
2 点で **PASS** する: `results/known_q7_m2_from_ladder37.json`）。

**この m=2 の失敗は結果の解釈に効く**: CP-SAT は q=7 の「疎な」m では既知の解すら
見つけられないことがある。したがって m=3 の UNKNOWN は「存在しない証拠」では**ない**。

**副産物**: `calib_q7_m4` の witness は W(3,7) の**明示的な 4-ovoid（200 点）**であり、
盤から独立に検証済み。`independent_ladder37` は「4-ovoid の明示構成は成功しなかった」
（BLP Cor 5.2 の引用に依拠）と記録しているので、これはその空白を埋める構成物である。

## 4. 主実行

（下の表は `results/*.json` から `summarize.py` で機械生成したもの）

RESULT_TABLE_PLACEHOLDER

## 5. 判定

VERDICT_PLACEHOLDER

## 6. ファイル

| ファイル | 内容 |
|---|---|
| `w3q_board.py` | W(3,q) の座標からの構築・盤ファイル入出力（q=7 で共有盤と一致確認済） |
| `cpsat_m3.py` | CP-SAT モデル本体（`--mode exact/max`, `--sym`, `--perp`, `--hint`, `--model-out`） |
| `verify_witness.py` | **独立検証器**: 盤ファイルだけから全直線を再計算し witness を判定 |
| `summarize.py` | `results/*.json` → Markdown 表 |
| `boards/` | `w37_board_rebuilt.txt`（共有盤と一致）, `w35_board.txt`, `w33_board.txt` |
| `results/` | 各実行の JSON（状態・統計・witness 点リスト） |
| `models/` | `model_*.pb`（CpModel のバイナリ proto）+ `.pb.txt`（モデル記述） |
| `logs_*.txt` | 各実行の標準出力 |

### 再現手順

```sh
python -m venv %TEMP%\ort
%TEMP%\ort\Scripts\pip install ortools
cd research/experiments/w37-k53-20261202/independent_cpsat_m3

# 較正
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w33_board.txt --m 3 --sym 2 \
    --workers 4 --time 60  --tag calib_q3_m3 --out results/calib_q3_m3.json
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w35_board.txt --m 3 --sym 2 \
    --workers 4 --time 120 --tag calib_q5_m3 --out results/calib_q5_m3.json
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w37_board_rebuilt.txt --m 1 --sym 1 \
    --workers 4 --time 300 --tag calib_q7_m1 --out results/calib_q7_m1.json
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w37_board_rebuilt.txt --m 2 --sym 2 \
    --workers 4 --time 300 --tag calib_q7_m2 --out results/calib_q7_m2.json
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w37_board_rebuilt.txt --m 4 --sym 2 \
    --workers 4 --time 300 --tag calib_q7_m4 --out results/calib_q7_m4.json

# 主実行（m=3 直接形 / 補集合 m=5）
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w37_board_rebuilt.txt --m 3 --sym 2 \
    --workers 7 --seed 1 --time 1200 --tag main_m3_sym2 --out results/main_m3_sym2.json \
    --model-out models/model_m3_sym2.pb
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w37_board_rebuilt.txt --m 5 --sym 2 \
    --workers 5 --seed 2 --time 1200 --tag main_m5_sym2 --out results/main_m5_sym2.json \
    --model-out models/model_m5_sym2.pb

# 検証（共有盤の 400 直線すべてを再計算）
%TEMP%\ort\Scripts\python.exe verify_witness.py --witness results/<witness>.json --m <m>
```
