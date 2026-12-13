# parabola-ddim-moment-curve-0800z-20261213

0735z レーン「d次元モーメント曲線の球面ゲーム」（K2240–K2246）の続きとして、
0800z セッションが完了した 2 成果のキット。

1. **G_d(0, min+2d) の完全解**（K2247・proposition/proved・全 d≥2）:
   第2最小ノルムゲームの s(n)・K(n)・真の安定化長の全称決定。
2. **K(n) 同伴表**（K2248・computation/computed・69ゲーム）:
   既出版の s(n) 完全解（K2241/K2243）の最大側（K(n)=2n+1−d∞）を全ゲームで確定。

用語は 0735z キットと同じ: s(n) = 飽和 safe 集合の最小サイズ、
K(n) = safe 集合の最大サイズ（最大 safe は自動的に飽和するので max 飽和 safe に一致）、
valid D = (a) 全禁止 F が D と交わる (b) 各 q∈D に証人 τ_q ⊆ board∖D、
D∞ = max valid |D|、d∞ = min valid |D|。

## 成果1: G_d(0, min+2d) 完全解（K2247）

min = d(d+1)(2d+1)/3、c = min+2d、minset = {±1,…,±d}、
A = minset∖{−d,−1} ∪ {−(d+1),0}、B = minset∖{1,d} ∪ {0,d+1}。

- 禁止集合はちょうど A, B の2組（K2245・全 d≥2）。
- A∖B = {−(d+1), 1, d}、B∖A = {−d, −1, d+1}、|A∩B| = 2d−3（全 d≥2）。
- n ≥ d+1 における飽和 safe 集合は board∖D で、valid D はちょうど
  シングルトン {q}（q∈A∩B・2d−3 個）とペア {x,y}（x∈A∖B, y∈B∖A・9 個）。
  ⟹ **D∞=2・d∞=1（全 d≥2）**
- **s(n) = 2n+1 (n≤d) / 2n−1 (n≥d+1)**、**K(n) = 2n+1 (n≤d) / 2n (n≥d+1)**。
  真の安定化長は両側ともちょうど d+1。
- 証明: スロット論法。各 q∈D は「A-alone」（D∩A={q}）か「B-alone」（D∩B={q}）
  のいずれかで、各スロットは高々1点、両方を占める点は |D|=1 を強制する ⟹ |D|≤2。

機械検証（d=2..7・ALL PASS・`output/min2d_theorem_check.log`）:
- V1: 禁止集合の枝刈り全数列挙がちょうど {A,B}。
- V2: 構造恒等式（d=2..30）。
- V3: n∈{d−1,d,d+1,d+2} 各盤面の飽和 safe 集合 bitmask 全数列挙:
  n≤d は盤面全体のみ、n≥d+1 はサイズヒストグラム {2n−1: 9, 2n: 2d−3}。
- V4: valid D の直接全列挙（census と独立）が V3 の補ヒストグラムと一致。
- V5: |D|=1 は 2d−3 個・|D|=2 は 9 個。
- 交叉: 枝刈り列挙 vs naive 全数列挙（`output/naive_xcheck.log`・不一致0）。

## 成果2: K(n) 同伴表（K2248）

骨格定理（K2240）は s(n)=2n+1−D∞ を与える。双対の K(n)=2n+1−d∞ を
d=3（偶数 c=2..118・非剛性35ゲーム・K2241）と d=4（偶数 c=2..150・非剛性34ゲーム・K2243）
の全 69 ゲームで確定した。

- d∞ 分布: d=3 {1: 14, 2: 19, 3: 2}、d=4 {1: 18, 2: 15, 3: 1}。
  **d∞ ≤ 3**（D∞ は c=112/132 で 7〜8 まで増加するのと対照的に平坦）。
- d∞=1 ⟺ 禁止集合全体が共通点を持つ（単体ゲームでは自明、複数禁止でも
  c=34（0∈A∩B）など14+18ゲームで成立）。
- d∞=3 は (d,c)=(3,112), (3,118), (4,132) のみ。
- s(n)=K(n)（d∞=D∞）は 69 ゲーム中 8 ゲームのみ:
  (3,28), (3,42), (3,52), (3,90), (3,108), (4,60), (4,78), (4,130)。
- 最大ギャップ K−s = D∞−d∞ = 5 は G₃(0,110)（d∞=1, D∞=6）。
- 観察: valid |D| ヒストグラムは非連続になりうる（(4,132) は |D|=7 が無いのに
  |D|=8 が存在）。

機械検証（ALL PASS・`output/dmin_companion.log`・737 check）:
- C1: 出版骨格データ（forb/elig/droppable/n0/D_infty/D_sets）の独立再構築が
  69 ゲーム全てで一致（枝刈り列挙は本キットの独立実装）。
- C2: valid D の全数列挙（droppable 冪集合・(b) 単調剪定 DFS）。
  D∞ と最大化 D の個数が出版値と全ゲーム一致。
- C3: 盤面 census（droppable を仮定しない独立実装）で n=n₀ と n₀+1 の
  最小飽和サイズ（s 側・出版値と一致）と最大飽和サイズ（K 側・新規）を
  69 ゲーム×2点で検証。
- C4: 盤サイズ ≤15 のゲームは bitmask 全数列挙ヒストグラムでも交叉（第三系統）。

## ファイル

- `scripts/min2d_complete_theorem.py` — 成果1の検証器（V1–V5）
- `scripts/dmin_companion.py` — 成果2の計算・検証器（C1–C4）
- `scripts/naive_xcheck.py` — 枝刈り列挙の naive 交叉
- `output/min2d_theorem_check.log` / `.json` — 成果1の検証ログ・結果
- `output/dmin_companion.log` / `dmin_companion_results.json` — 成果2の検証ログ・全ゲームデータ
- `output/naive_xcheck.log` — 交叉ログ
- `MANIFEST-sha256` — 各ファイルの SHA-256

## 再現

```sh
python3 scripts/min2d_complete_theorem.py   # ~0.5s
python3 scripts/naive_xcheck.py             # ~1s
# dmin_companion は 0735z キットの出版骨格JSON 2本を実行場所に置く:
#   research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/skeleton_d3_evenfull_results.json
#   research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/skeleton_d4_results.json
python3 scripts/dmin_companion.py           # ~20s
```

## エピステミック状態

- K2247 は全称（紙証明+機械検証 d=2..7）。K2248 は有限完全計算（c≤118/150・外挿でない）。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
- check.py/build.py は repo checkout 無いため未実行（慣例開示）。
