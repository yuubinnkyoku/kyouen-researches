# k6-prelim-0511z-20261219 — k=6 予備調査（T6a 較正・failure 地図・CC センサス・厳密スポット）+ 角度化（ANG・TIE 自明性・σ の cot 閉形式）

高速レーン 0511z。k=5 予備調査（k5-prelim-0312z）の枠組みを k=6 に一般化し、
さらに t 直線の構造を角度パラメータ φ = arctan(1/t) に落とす一連の厳密恒等式
（ANG・TIE）と、K2652 の σ₁/σ₂/τ の新しい cot 閉形式を確定した。

## 主張

### 厳密（機械検証・全称構造の較正）

- **T6a モデル較正（系 Tka の k=6 機械検証への拡張）**: z_j =
  (t−i)^{12−j}(t+i)^j・26 点・rung 7 本のモデルが、Z[i] 類の整数点集合
  （(A+iB)^j(A−iB)^{12−j}u・mod 4 filter）と 8/8 ケース（p ∈ {5,13,17,29,41,37}・
  u ∈ {1,3}）で集合として完全一致、u=1 の 6 ケースは全 C(26,5) = 65,780
  部分集合の厳密 W/D も完全一致（CALIBRATE OK 8/8）。K5CHECK（k ≤ 5）の
  k=6 延長。
- **ANG（角度等間隔補題）**: z_{j+1}(t−i) = z_j(t+i)（多項式恒等式・j=0..5）・
  x_r² + H_r² = (t²+1)^{12}（r=0..6）・モデル点集合 = 半径 R = (t²+1)^6 の
  円上の等角 rung 族（偏角 2rφ・φ = arctan(1/t)）。帰結: W/D/CC/pos の
  構造は t を φ だけで見る。k=6 の衝突（rung 方向一致）cot 格子は
  20 φ 値（すべて無理 t。k6ang.json の 25 エントリは s 別で φ が重複）。
- **TIE（tie 三角法・144/144 恒等式）**: 任意の rung 対 (a,b) について
  x_a ∓ x_b・H_a ∓ x_b 型 4 恒等式が
  (t²+1)^{k−a}·Re/Im((t+i)^{a+b})·Re/Im((t+i)^{a−b})
  の積に厳密分解される（k=5・k=6 全対・rung 0 込み）。O8 = Re((t+i)^8)・
  σ₂ octic = Im((t+i)^9) を直接再現し、K2652 の x₅−x₃ = −4t·O8・
  x₅+x₄ = −2t·OCT9 を機械的に導出。
- **SIGCOT（σ の cot 閉形式・厳密証明書）**:
  - σ₂ の octic 9t⁸−84t⁶+126t⁴−36t²+1 = Im((t+i)^9) =
    **(3t²−1)(3t⁶−27t⁴+33t²−1)** と厳密分解（新規因数分解）。
  - 三角恒等式 (3t²−1)² − 3t²(t²−3)² = −(3t⁶−27t⁴+33t²−1) と
    tan 3θ = √3 (θ = π/9) から **cot(π/9) は cubic の根**。
  - Sturm: cubic・octic とも (a₂,b₂)（K5BOUNDS 認証 zone 端点）に
    ちょうど 1 根 → **σ₂ = cot(π/9) = 2.7474774194546225…**（厳密）。
  - σ₁ = cot(3π/16)・τ = cot(π/16): ℚ(√2) の厳密証明書
    （(√2−1)²(4+2√2) = 4−2√2・(1+√2)²(4−2√2) = 4+2√2・倍角公式）で
    既知の閉形式と一致。
  - すべての rung-pair tie は t = cot(πm/(2s))（s = a+b または |a−b|）
    でのみ起きる（cot 格子）。Olmsted の定理により有理 t > 1 では
    tie も衝突も起きない（26 点は常に相異なる・手証明）。

### 発見専用（float・境界は未認証・k5map と同格）

- **failure 地図**: k=6 の failure（D = W）は **2 区間**のまま:
  (≈1.627219, ≈1.861197) と (≈3.336380, ≈3.497703)。
  **区間 1 は t = 1 に接しない**（k=5 型・k=4 型の退化なし）。
  failure 値は 2|x₆|（区間 1 全体・交代なし）と 2|x₆| → 2|x₅|
  （区間 2・交代点は x₅+x₆ = 0 の根）。**交代点は二分法で
  cot(π/11) = 3.405687238889… と 1e-12 一致**（TIE 予測の直接検証）。
  区間 1 は三重衝突点 t = √3 = cot(π/6)（rung {0,3,6}・{1,4}・{2,5} 一致）
  を含み、そこで W = D = 2|x₆| = 0 に崩壊（k ≤ 5 にない新しい型）。
  t = 50..10000 は非 failure。
- **CC センサス（crossing census・方法論を k=5 で較正済み）**:
  k=5 で同じ手続きは CC5 の 18 内部点を 18 crossing として完全再現し、
  境界一致 σ₁ を 1 tangency 候補として検出（= 19・完全一致）。
  k=6 では **22 crossing・tangency 候補 0**（per-i: 1:3, 2:2, 3:3, 4:4,
  5:4, 6:6）。**CC6 推定値は 22** であり、k=3/4/5 の 1/10/19 から外挿した
  +9 系列（→28）は k=6 で破れる（発見レベル・要認証）。

### 厳密スポット（有限支持・整数演算）

- **Farey 電池 1,421 点**（Farey B ≤ 12・t ∈ (1,30] + CC 候補 ±1e-6 的定
  + 衝突 cot ±1e-6 的定 + 決定的乱数）: (★) W ≠ 2|H_i| 違反 0・
  (P3) pos ≤ 2（maxpos = 2・緊密）・(P0) 2|H₀| > W 違反 0・
  gap = D − W ≥ 0 違反 0。pos = 2 の rung 対（有限 census）:
  {1,3},{1,4},{1,6},{2,5},{2,6},{3,4},{4,5},{5,6}（i=0 を含む対なし）。
- (P0) の float 支持も全 grid（4,000+ 点）で g0 = W − 2|H₀| < 0。

## 再現

```sh
cd scripts
python3 k6prelim.py calibrate   # CALIBRATE OK 8/8・約 1 秒
python3 k6prelim.py ang         # ANG OK・衝突 cot 格子 25 値・約 1 秒
python3 k6prelim.py tie         # TIE OK 144/144 + O8/OCT9・約 1 秒
python3 k6prelim.py sigcot      # SIGCOT OK・約 1 秒
python3 k6prelim.py map         # failure 地図・約 11 秒
python3 k6prelim.py cc          # CC センサス・約 50 秒
python3 k6prelim.py farey 1 6   # 厳密スポット・約 6 秒
python3 k6prelim.py farey 7 9   # 約 6 秒
python3 k6prelim.py farey 10 12 # 約 7 秒
python3 k6prelim.py report      # outputs/k6prelim-report.json
python3 k5cc.py cc              # k=5 方法論較正（18 crossing + 1 tangency）
```

- 依存: Python 3 標準ライブラリのみ（fractions・itertools・math）。
- 決定性: 全 11 出力 JSON は fresh 2 回実行で byte 一致。
- 4 対称群（x 反転・y 反転）による canonical subset 縮約（65,780 → 17,475）
  は全部分集合との一致を 3 点で検証済み。

## ファイル

- `scripts/k6prelim.py` — 本体（モデル・較正・ANG・TIE・SIGCOT・地図・
  センサス・Farey・報告。全モード決定的）。
- `scripts/k5cc.py` — k=5 方法論較正版（K=5・同一コードの定数差し替え）。
- `outputs/*.json` — 機械可読報告（較正・ANG・TIE・SIGCOT・地図・センサス・
  Farey chunk・統合報告・k=5 較正）。
- `outputs/k6run-*.log`, `outputs/k5xcc-run.log` — 実行ログ。
- `proof.md` — 主張・方法・検証プロトコル・開示。
- `k6collapse.py` / `k6collapse.json` — 追補（同セッション）: 格子 20
  φ 値の多重度完全列挙（多重度 ≥ 5 ⟺ φ = π/6）+ t = √3 での
  W = D = 0 直接厳密検証（ℚ(√3)・65,780 部分集合・全 C1/C2/C3 OK）。
- `MANIFEST-sha256.txt` — 全ファイル sha256。

## 関連

- K2655（k=6 予備調査・観測/予想）・K2656（TIE 三角法・σ cot 閉形式・補題）
- 依存: K2649（系 Tka）・K2651/K2652（T5a・C5・σ₁/σ₂・zone 端点）・
  K2653/K2654（(★)/(P3)/CC の定義と k ≤ 5 値）
