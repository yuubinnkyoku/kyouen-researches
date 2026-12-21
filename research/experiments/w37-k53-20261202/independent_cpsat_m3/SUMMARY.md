# W(3,7) の 3-ovoid に対する CP-SAT 直接攻撃（BLP Question 9.1, q=7）

2026-12-02。目的: **W(3,7) は 3-ovoid（150 点、400 直線すべてとちょうど 3 点で交わる）を持つか**
= Bamberg–Law–Penttila, *Combinatorica* 29 (2009) 1–17, **Question 9.1** の q=7 の場合。

これまでの試み（(a) spread 横断 + extras の CDCL: 全 UNKNOWN、(b) 局所探索: F=8 で停滞、
(c) LP/ILP: 時間切れ）とは別に、**400 変数の直接符号化に CP-SAT のネイティブ基数制約**を使う。
CP-SAT は K(1) の兄弟インスタンスで totalizer+CDCL より桁違いに強かった（q=5 の対照を 1.0 s で
閉じた）ので、その強さをこの問題に移すのが狙い。

## 0. 結論（先に）

**Q9.1 の q=7 は決着しなかった。** 直接形（m=3）も補集合形（m=5）も 20 分 × 7/5 ワーカーで
**UNKNOWN**（解なし証明も解の発見も得られず）。**UNSAT は得ていないので完全性の主張はしない。**

- `main_m3_sym2`: UNKNOWN, 1200.2 s, 886,479 conflicts, 12,188,487 branches（7 workers）
- `main_m5_sym2`: UNKNOWN, 1200.1 s, 19,520 conflicts, 957,827 branches（5 workers）

較正は 7 件すべて既知の答えと一致した（下表）。特に **q=7 の m=2 は既知の 2-ovoid が存在するのに
789 s かかった**。つまり CP-SAT が q=7 の疎な m で解を見つけられないことは「存在しない証拠」では
**ない**。この事実が m=3 の UNKNOWN の解釈を規定する。

一方で**副産物 3 件**は確定した事実である（いずれも盤から独立検証済み）:

1. **W(3,7) の明示的な 4-ovoid（200 点、400 直線すべて 4 点）を構成した。**
   `independent_ladder37` は「4-ovoid の明示構成は成功せず、BLP Cor 5.2 の引用に依拠」と
   記録しているので、この空白を埋める。
2. **W(3,7) に 1-ovoid が存在しないことの独立な計算機証明**（CP-SAT が 2.93 s で INFEASIBLE）。
3. **W(3,5) の 3-ovoid（78 点）を 0.33 s で発見**。兄弟実行の「CP-SAT は q=5 の対照を
   1.0 s で閉じた」という主張を、この枠組みで独立に再現した。

## 1. 盤（board）

`research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`
（400 点、400 直線、8 点/直線、`srg(400,56,6,8)`）。

`w3q_board.py` は座標から W(3,q) を独立に再構成し、q=7 では**共有盤と完全一致**することを
確認済み（`boards/w37_board_rebuilt.txt`, `compare ... identical = True`）。較正用に
`boards/w35_board.txt`（156 点/156 直線）と `boards/w33_board.txt`（40 点/40 直線）も
同じコードで生成した。

m-ovoid の定義: `|S| = m(q²+1)` かつ全直線がちょうど m 点で交わる。q=7 では m=3 で 150 点、
m=5 で 250 点。3-ovoid の補集合は 5-ovoid（BLP Lemma 3.1）なので m=3 と m=5 は同値な問い。

## 2. モデル（`cpsat_m3.py`）

直接符号化（spread 還元なし、点変数 400 個）:

```
x_p ∈ {0,1}                                   p = 0..399（点）
各直線 L（400 本）:  Σ_{p∈L} x_p == m          ← CP-SAT のネイティブ基数制約
对称性破り:  x_{p0} == 1                        p0 = 0
对称性破り:  x_{p1} == 1                        p1 = 8（p0 を通る直線 L0 の 2 番目の点）
冗長行（含意）: Σ_{r∈p⊥} x_r + q·x_p == m(q+1)  全 400 点
冗長行: Σ_p x_p == m(q²+1)
```

### 对称性破りの健全性（新規性の主張の核）

- `x_{p0} = 1`: Sp(4,q) は点に推移的。m ≥ 1 の m-ovoid は空でないから、適当な g で
  g(O) ∋ p0 にできる。SAT/UNSAT は不変（約 400 倍の削減）。
- `x_{p1} = 1`: p0 と L0 の固定群は L0 上に SL(2,q) = PSL(2,q) を誘導し、これは L0 の
  q+1 点上 2-推移的。m ≥ 2 なら g(O) ∩ L0 = {p0} ∪ A, |A| = m−1 ≥ 1 で、A の元を p1 に
  写せる。SAT/UNSAT は不変（さらに約 q = 7 倍）。**m = 1 では sym=1 のみ**（A が空なので
  2 番目の破りは使えない）。
- 冗長行は線和制約の線形結合（`Σ_{L∋p} |O∩L| = m(q+1)` を展開）なので解集合を変えない。
  CP-SAT の伝播と LP 緩和を強めるためだけに入れている。

`model.Validate()` が空であることを求解前に確認している。`--mode max`（全直線 ≤ m で
|S| 最大化、K(m) 用）と `--hint` も実装した。モデルファイルは `models/*.txtproto`
（CpModel の text proto、861 KB）。

## 3. 較正（答えが既知の場合）— 7/7 で既知の答えと一致

| タグ | 盤 | m | 既知の答え | CP-SAT | 時間 | witness 検証 |
|---|---|---:|---|---|---:|---|
| `calib_q3_m3` | W(3,3) | 3 | 存在しない（補集合が 1-ovoid、奇数 q に ovoid なし） | **INFEASIBLE** | 0.02 s | — |
| `calib_q5_m2` | W(3,5) | 2 | 存在（BLP Cor 5.2） | **SAT** | 1.19 s | 52 点 `{2:156}` **PASS** |
| `calib_q5_m3` | W(3,5) | 3 | 存在（BLP/CCEM, 78 点） | **SAT** | **0.33 s** | 78 点 `{3:156}` **PASS** |
| `calib_q7_m1` | W(3,7) | 1 | 存在しない（奇数 q に ovoid なし） | **INFEASIBLE** | 2.93 s | — |
| `calib_q7_m2` | W(3,7) | 2 | 存在（BLP Cor 5.2） | UNKNOWN（300 s では不足） | — | — |
| `calib_q7_m2_rerun` | W(3,7) | 2 | 存在 | **SAT** | **788.96 s** | 100 点 `{2:400}` **PASS** |
| `calib_q7_m4` | W(3,7) | 4 | 存在（hemisystem, 200 点） | **SAT** | 25.37 s | 200 点 `{4:400}` **PASS** |

読み方:

- q=5 の m=3 は **0.33 s**。兄弟実行の「CP-SAT は q=5 の対照を 1.0 s で閉じた」を独立に再現。
- q=7 では同じ m=3 が 20 分でも閉じない。**q=5 → q=7 の差は m=3 では極端に大きい**
  （K(1) の兄弟インスタンスでは CP-SAT が強かったが、その強さはここでは再現しない）。
- **m=2 は 300 s で解けず、1200 s 上限の再実行で 789 s かけて解けた。** 既知の解が存在する
  インスタンスですらこの時間なので、m=3 の UNKNOWN は「存在しない証拠」ではない。
- m=1 の UNSAT（2.93 s）と W(3,3) m=3 の UNSAT（0.02 s）は、この実装が UNSAT を正しく
  出せることの対照実験になっている。

## 4. 主実行の結果

| タグ | 盤 | m | mode | sym | workers | 上限 (s) | status | 実行 (s) | conflicts | branches | det. time | witness | 検証 |
|---|---|---:|---|---:|---:|---:|---|---:|---:|---:|---:|---|---|
| `main_m3_sym2` | w37 | 3 | exact | 2 | 7 | 1200 | **UNKNOWN** | 1200.2 | 886,479 | 12,188,487 | 1905.1 | — | — |
| `main_m5_sym2` | w37 | 5 | exact | 2 | 5 | 1200 | **UNKNOWN** | 1200.1 | 19,520 | 957,827 | 1200.0 | — | — |

（この表は `summarize.py` が `results/*.json` から生成する。完全版は `results_table.md`。）

観察:

- 直接形（m=3）は**競合数が非常に多い**（886k conflicts / 12.2M branches）。探索はよく進んで
  いるが、20 分では足りない。基数制約 `Σ = 3`（8 変数）の伝播は強く、矛盾は大量に出るが、
  それは「局所的に矛盾」であって全探索の完了には程遠い。
- 補集合形（m=5）は**競合が 45 倍少ない**（19.5k）が branch は同程度（958k）。m=5 は
  「8 変数のうち 5 個真」で、真理値の偏りが逆になるため CP-SAT の探索の性格が変わる。
  どちらも 20 分では閉じない。
- `main_m3_sym2` の det. time が 1905 なのは 7 ワーカー分の合計が上限を超えているため
  （wall は 1200 s で打ち切り）。**UNKNOWN は「時間切れ」であり、UNSAT ではない。**

## 5. 判定と、何が言えて何が言えないか

**言えること**

1. W(3,7) の 3-ovoid 問題を、400 変数の直接符号化 + ネイティブ基数制約 + 点推移性の
   对称性破り（p0, p1 の 2 点固定、約 2,800 倍の削減）で CP-SAT に載せた。モデルは
   `model.Validate()` を通り、較正 7 件すべてで既知の答えを再現した。
2. 4-ovoid（200 点）の明示構成、1-ovoid 非存在の独立証明、W(3,5) 3-ovoid の 0.33 s 発見。
3. q=7・m=3 の探索は 20 分・886k conflicts・12.2M branches で **UNKNOWN**。

**言えないこと**

- 「3-ovoid は存在しない」とは**言えない**。UNSAT は得ていない。CP-SAT が UNSAT を返すのは
  完全探索を終えたときだけであり、今回は時間切れで UNKNOWN だった。**完全性の主張はしない。**
- 逆に「存在する」とも言えない（witness なし）。
- したがって `K(3) = 149`, `K(5) = 249` も**未確定のまま**。もし将来 UNSAT が出れば、
  `K(3) ≤ 149`（既知の下界 142 と合わせて幅 142–149）および `K(5) ≤ 249`（既知の下界 243）が
  従う。`K(3) = 149` ちょうどを主張するには 149 点の 3-safe 集合の構成が別途必要。

## 6. 次に効きそうな手（本ラウンドで試せなかったもの）

1. **tight set 行の追加**（本命）。BLP Thm 4.3 により m-ovoid O と i-tight set T は
   `|O ∩ T| = mi` を満たす。W(3,7) には 40 点 5-tight（A6 軌道）、120 点 15-tight、
   280 点 35-tight があり、それぞれ `Σ_{p∈T} x_p = 15 / 45 / 105` という**線和制約から
   導けない大域基数制約**になる。適用前に「その集合が本当に i-tight か」を、検証済みの
   2-ovoid・4-ovoid witness で予言（10 / 20 点）を当てることで確認できる（自己検証可能）。
2. **hint / LNS**: 既知の 142 点 3-safe 集合を hint にして CP-SAT の LNS で 8 点追加を狙う
   （`--hint` 実装済み）。ただし近傍限定なので完全性はない。
3. **DRAT 証明**: 全 Boolean モデルなので `output_drat_proof` が使える。UNSAT が出た場合に
   drat-trim で外部検証できる形で保存するのが望ましい（今回は UNSAT 自体が出ていない）。
4. **spread 横断ハイブリッド**: 50 本の spread 直線に 3 点ずつ（150 変数）だけを残し、
   他 350 直線を cardinality で縛る形。変数が 400→150 に減るが、線形制約の形が崩れる。
5. **対称性の追加**: p0, p1 の固定に加え、L0 上の 3 点目を「集合として」固定する、
   あるいは L0 を含む plane の軌道で場合分けする（PSL(2,7) は 3-推移的でないので
   3 点目の固定は不可、plane 分岐は可）。

## 7. ファイル

| ファイル | 内容 |
|---|---|
| `w3q_board.py` | W(3,q) の座標からの構築・盤ファイル入出力（q=7 で共有盤と一致確認済） |
| `cpsat_m3.py` | CP-SAT モデル本体（`--mode exact/max`, `--sym`, `--perp`, `--hint`, `--model-out`, `--dump-only`） |
| `verify_witness.py` | **独立検証器**: 盤ファイルだけから全直線を再計算し witness を判定 |
| `summarize.py` | `results/*.json` → Markdown 表（`results_table.md` を生成） |
| `results_table.md` | §4 の表の完全版 |
| `boards/` | `w37_board_rebuilt.txt`（共有盤と一致）, `w35_board.txt`, `w33_board.txt` |
| `results/` | 各実行の JSON（状態・統計・witness 点リスト）。`known_q7_m2_from_ladder37.json` は兄弟実行の 2-ovoid を再検証したもの |
| `models/` | `model_m3_sym2.txtproto`, `model_m5_sym2.txtproto`（CpModel text proto, 861 KB ずつ）+ `.txt`（モデル記述） |
| `logs_*.txt` | 各実行の標準出力 |

### 再現手順

```sh
python -m venv %TEMP%\ort
%TEMP%\ort\Scripts\pip install ortools        # ortools 9.15.6755
cd research/experiments/w37-k53-20261202/independent_cpsat_m3

# 較正
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w33_board.txt --m 3 --sym 2 \
    --workers 4 --time 60  --tag calib_q3_m3 --out results/calib_q3_m3.json
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w35_board.txt --m 2 --sym 2 \
    --workers 3 --time 240 --tag calib_q5_m2 --out results/calib_q5_m2.json
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w35_board.txt --m 3 --sym 2 \
    --workers 4 --time 120 --tag calib_q5_m3 --out results/calib_q5_m3.json
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w37_board_rebuilt.txt --m 1 --sym 1 \
    --workers 4 --time 300 --tag calib_q7_m1 --out results/calib_q7_m1.json
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w37_board_rebuilt.txt --m 2 --sym 2 \
    --workers 4 --time 300 --tag calib_q7_m2 --out results/calib_q7_m2.json
%TEMP%\ort\Scripts\python.exe cpsat_m3.py --board boards/w37_board_rebuilt.txt --m 2 --sym 2 \
    --workers 4 --time 1200 --tag calib_q7_m2_rerun --out results/calib_q7_m2_rerun.json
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
%TEMP%\ort\Scripts\python.exe summarize.py
```

環境: AMD Ryzen 7 5800HS（8 cores / 16 threads, 39 GB）、Python 3.12.13、
OR-Tools 9.15.6755、Windows。venv は repo 外の `%TEMP%\ort`。
