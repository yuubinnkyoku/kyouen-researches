# parabola-ddim-moment-curve-0800z-20261213

0735z レーン「d次元モーメント曲線の球面ゲーム」（K2240–K2246）の続きとして、
0800z セッションが完了した 4 成果のキット。

1. **G_d(0, min+2d) の完全解**（K2247・proposition/proved・全 d≥2）:
   第2最小ノルムゲームの s(n)・K(n)・真の安定化長の全称決定。
2. **K(n) 同伴表**（K2248・computation/computed・69ゲーム）:
   既出版の s(n) 完全解（K2241/K2243）の最大側（K(n)=2n+1−d∞）を全ゲームで確定。
3. **第3最小ノルム定理の一般 d 証明**（K2246 amend・proposition/proved・全 d≥2）:
   pred(A) の完全特徴づけ（4対 P1–P4）+ チェーン論法で第5push の機械確定
   （d=2..7）を全称証明に昇格。エラッタ（pred(A) 第4ノルム min+6d+2→min+6d+4）
   を訂正。
4. **第4最小ノルム定理**（K2249・proposition/proved・全 d≥2）:
   pred の多段化（pred(P2w)/pred(P1w)/pred(C) の完全特徴づけ）で第4値を確定。
   **d=6 のみ witness 4組という sporadic 例外**を発見・証明。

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

## 成果3: 第3最小ノルム定理の一般 d 証明（K2246 amend）

第5push（0735z）で d=2..7 完全列挙 + d=2..9 pred 解析により機械確定していた
第3最小ノルム μ₃ を、**pred(A) の完全特徴づけ（補題 L1）+ チェーン論法
（補題 L2）により全 d≥2 で完全証明**した（K2246 を computation/computed から
proposition/proved に amend）。

**補題 L1（pred(A) の完全特徴づけ・全 d≥2）**: CE(T)=A となる
T = A∖{x,y}∪{x−1,y+1} について、相異性（x−1,y+1∉A）から
x∈{−(d+1),−(d−1),0}・y∈{−(d+1),−2,d}。ブロック構造から x=0 は常に
不成立（first block が {−(d+1)} 単独になり top が x−1=−1 と不整合）・
y=−(d+1) は y>x で不可能。有効対はちょうど:

| 対 | 条件 | norm |
|----|------|------|
| P1=(−(d+1),−2) | d≥3 | min+4d |
| P2=(−(d−1),−2) | d≥4 | min+4d−4 |
| P3=(−(d−1),d) | d≥3 | min+6d |
| P4=(−(d+1),d) | 全 d≥2 | min+6d+4 |

各1 witness・pred(B)=鏡像。**エラッタ**: 旧 K2246 本文の第4ノルム
「min+6d+2」は転写誤記で正しくは **min+6d+4**（出版ログは最初から正しい）。

**補題 L2（チェーン論法）**: K2244 の終端分析（CE 不能な零和 2d 集合は
minset のみ）+ K2245 の pred(minset)={A,B,C} により、min+2d < norm < μ₃ の
集合は存在せず（チェーン最終前が {A,B} に固定され、その前は pred(A)∪pred(B)
の最小ノルム ≥ μ₃ で矛盾）、norm=μ₃ の集合はチェーン長 ≤ 2 で
pred(A)∪pred(B)∪{C} に帰着して witness 数が確定する:
**μ₃ = d=2: min+4d+2（C のみ）・d=3: min+4d・d≥4: min+4d−4（鏡像2組）**。

機械検証（`scripts/thirdnorm_theorem_check.py`・`output/thirdnorm_theorem_check.log`・ALL PASS・~0.4s）:
- **W1**（d=2..12）: pred(A)/pred(B) のブルートフォース列挙が L1 の予言と
  厳密一致（4対の構造・ノルム公式・各1 witness・鏡像）。
- **W2**（d=2..7）: 独立枝刈り全数列挙でスペクトル [min,μ₃] がちょうど
  {min, min+2d, μ₃}・witness 数 {1,2,w₃}・witness 同一性を確認
  （列挙総数は各 d ちょうど5組・d=2 は4組 = [min,μ₃] の完全リスト）。
- **W2x**（d=2..5）: 枝刈り DFS が naive 全数列挙と完全一致。
- **W3**（d=2..8・各40 random）: 正準交換チェーンの minset 到達・厳密減少。
- **W4**（d=2..12）: pred(minset)={A,B,C}・μ₃ 公式・witness 数・同一性。

## 成果4: 第4最小ノルム定理（K2249）

第3最小（K2246 amend）に続き、**pred の多段化**（μ₃ witness の pred を
完全特徴づけ）で第4値を全 d≥2 で完全証明した。

**μ₄ と witness**: d=2: min+6d+4（**3組**: P4w・鏡像・自明鏡像
{−3,−2,2,3}）・d=3: min+4d+2（**1組**: C）・d≥4: min+4d（2組: P1w・鏡像）。
μ₃ と μ₄ の間に値なし。**d=6 のみ witness 4組**: P1w・鏡像に加え
P2c = P2w∖{−(d−2),−3}∪{−(d−1),−2} と鏡像（P2c の norm min+6d−12 が
μ₄ = min+4d と一致するのは 6d−12=4d ⟺ d=6 のときのみ）。

**補題の構成**:
- L3: pred(P2w)（d=4 {min+8d} / d=5 {min+6d−6, min+8d−6, min+8d} /
  d≥6 {min+6d−12, min+6d−6, min+8d−6, min+8d}）— P2w の3ブロック構造
  [−(d+1),−d]∪[−(d−2),−3]∪[−1,d] の bottom×top 9対の場合分け。
- L4: pred(P1w)（d=3 {58} / d≥4 {min+6d, min+8d+6}）。
- L5: d=2,3 の pred(C)・pred(P4w)・pred(自明鏡像)。
- L6: チェーン論法の拡張 — d≥4 は C がチェーンに現れず
  X_{k−2}∈{P2w,P1w}・X_{k−3}∈pred(P2w) のみ分岐（d=6 で P2c が μ₄ 到達）。

機械検証（`scripts/fourthnorm_theorem_check.py`・`output/fourthnorm_theorem_check.log`・ALL PASS・~0.2s）:
- **U1/U2/U3**（d=2..12）: pred(P2w)/pred(P1w)/pred(C)/pred(P4w) の
  ブルートフォース列挙が L3–L5 の予言と厳密一致。
- **U4**（d=2..7）: 独立全数列挙（norm ≤ μ₄）でスペクトル [min, μ₄] が
  ちょうど4値・witness 数 {1,2,w₃,w₄}・witness 同一性を確認
  （**d=6 は counts [1,2,2,4] を直接確認**・d=2 は [1,2,1,3]）。
- **U5**（d=2..12）: pred 多段プール経由で μ₄ 公式・witness 数・同一性。
- **U6**（d=2..5）: naive 交叉。

## ファイル

- `scripts/min2d_complete_theorem.py` — 成果1の検証器（V1–V5）
- `scripts/dmin_companion.py` — 成果2の計算・検証器（C1–C4）
- `scripts/naive_xcheck.py` — 枝刈り列挙の naive 交叉
- `scripts/thirdnorm_theorem_check.py` — 成果3の検証器（W1–W4+W2x）
- `scripts/fourthnorm_theorem_check.py` — 成果4の検証器（U1–U6）
- `output/min2d_theorem_check.log` / `.json` — 成果1の検証ログ・結果
- `output/dmin_companion.log` / `dmin_companion_results.json` — 成果2の検証ログ・全ゲームデータ
- `output/naive_xcheck.log` — 交叉ログ
- `output/thirdnorm_theorem_check.log` / `.json` — 成果3の検証ログ・結果
- `output/fourthnorm_theorem_check.log` / `.json` — 成果4の検証ログ・結果
- `MANIFEST-sha256` — 各ファイルの SHA-256

## 再現

```sh
python3 scripts/min2d_complete_theorem.py   # ~0.5s
python3 scripts/naive_xcheck.py             # ~1s
python3 scripts/thirdnorm_theorem_check.py  # ~0.4s
python3 scripts/fourthnorm_theorem_check.py # ~0.2s
# dmin_companion は 0735z キットの出版骨格JSON 2本を実行場所に置く:
#   research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/skeleton_d3_evenfull_results.json
#   research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/skeleton_d4_results.json
python3 scripts/dmin_companion.py           # ~20s
```

## エピステミック状態

- K2247 は全称（紙証明+機械検証 d=2..7）。K2248 は有限完全計算（c≤118/150・外挿でない）。
- K2246 は 0800z amend で全称証明に昇格（紙証明 L1+L2・機械検証 W1–W4 は
  d=2..12・W2 独立全数列挙は d=2..7）。
- K2249（第4最小ノルム定理）は全称（紙証明 L3–L6・機械検証 U1–U5 は
  d=2..12・U4 独立全数列挙は d=2..7）。第5値以降は未解析
  （d=7 で C と pred(P2w) 中間ブロック対のノルム衝突の見込み）。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
- check.py/build.py は repo checkout 無いため未実行（慣例開示）。
