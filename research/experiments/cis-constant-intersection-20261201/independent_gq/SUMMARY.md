# Constant-intersection spectrum of GQ(q,q) and a rank/eigenvalue identity

独立実計算 (independent_gq) — 2026-12-01.  Repo の code は一切 import せず、
定義から盤を構成し直した独立検証。 計算時間 合計 約 122 秒 (時間枠 8 分以内)。

## Files

| file | role |
|---|---|
| `gqcore.py` | board construction (doily / W(3,3) / W(3,5)), exact rank over Q (`Fraction` RREF + kernel basis), srg パラメータと固有値, 参照用の素朴な CIS 列挙 |
| `gqfast.py` | bitmask 版 CIS 列挙 (同一アルゴリズム; 全 0/1 解の厳密列挙) |
| `runner.py` | 全計算を実行し `result.json` を書き出す |
| `probe_w35.py` | W(3,5) の時間見積り用 probe |
| `result.json` | machine-readable 結果 (board ごとのキー) |

再現: `python runner.py` (このディレクトリで; Python 3.12, numpy のみ使用).

## Boards (definitions から構成)

- **doily GQ(2,2)**: 点 = {1..6} の 2-部分集合 15 個; ブロック = 3 個のペアへの分割 15 個。
- **W(3,q)**: 点 = F_q^4 の 1 次元部分空間; ブロック = B(x,y)=x0y1−x1y0+x2y3−x3y2 に関する
  完全等方 2-空間 (q+1 点)。

検証した GQ 公理 (`result.json` の `gq_axioms_ok`, `parameters_ok`):
v = b = (q+1)(q²+1), k = r = q+1, 点対は高々 1 ブロック共有, ブロック対は高々 1 点共有,
さらに GQ 公理 (点 p ∉ 直線 L に対し L 上に p と collinear な点がただ 1 個) — 3 盤すべて True。

## 結果表

| board | v | b | k=r | rank(A) | corank | mult of −(q+1) | spectrum (collinearity graph) |
|---|---|---|---|---|---|---|---|
| doily GQ(2,2) | 15 | 15 | 3 | 10 | 5 | 5 | 6¹, 1⁹, −3⁵ |
| W(3,3) GQ(3,3) | 40 | 40 | 4 | 25 | 15 | 15 | 12¹, 2²⁴, −4¹⁵ |
| W(3,5) GQ(5,5) | 156 | 156 | 6 | 91 | 65 | 65 | 30¹, 4⁹⁰, −6⁶⁵ |

rank は **Q 上の厳密 rank** で、次の 2 点で certificate 済み (`rank_certified: true`):
(i) GF(2³¹−1) 上の rank r_p は常に rank_Q 以下、(ii) RREF が与える c = v − rank 個の
kernel ベクトルは free column に単位ベクトルを持つので 1 次独立で、しかも A z = 0 を
厳密に検証済み → nullity_Q ≥ c → rank_Q ≤ v − c = rank。よって r_p = rank = rank_Q。
固有値は srg パラメータ (k, λ, μ) から trace 方程式を `Fraction` で厳密に解いて求め、
numpy の数値固有値で多重度まで一致を確認 (`spectrum.numeric_eigenvalues`)。

## 検定: corank(A) = mult(−(q+1)) は成り立つか

**3 盤すべてで成立** (`corank_equals_multiplicity: true`)。しかも偶然ではなく恒等式である:

N を点–直線接続行列とすると、GQ(q,q) では任意の 2 点が高々 1 直線を共有するので

  A_Γ = N Nᵀ − (q+1) I      (A_Γ: collinearity graph の隣接行列)

実(有理)行列で rank(NNᵀ) = rank(N) だから

  corank(N) = nullity(N) = nullity(NNᵀ) = mult₀(NNᵀ) = mult_{−(q+1)}(A_Γ).

つまり両辺は同一量で、値は閉じた形 **corank = q(q²+1)/2** = 5, 15, 65 になる。
（この 3 盤の数値一致はこの恒等式の確認であり、独立な 2 量ではない。）

## 定数交差スペクトル (CIS)

各 t = 0..k について A x = t·1 (x ∈ Q^v) を厳密に解き、さらに 0/1 解を全列挙した。

- A·1 = (q+1)·1 なので x = t/(q+1)·1 は常に有理解 → 方程式系は全 t で consistent。
  よってアフィン解空間の次元は **d_t = corank = 5 / 15 / 65 (t に依らず一定)**。
  d_t = 0 になる t は存在しないため、「唯一の有理解が 0/1 か」を問うケースは発生しない
  (代わりに 0/1 解の個数を厳密に数えた)。kernel 次元は上記 rank certificate で厳密。
- 列挙はブロック駆動 DFS + 完全伝播 (選んだブロックの全点を確定させる)。実装は
  素朴版との一致および 2^v 全探索 (doily 2¹⁵ とランダム 40 系) で検証済み。
  解は 1 個ずつ重複なく数えられる。

| board | t=0 | t=1 | t=2 | t=3 | t=4 | t=5 | t=6 |
|---|---|---|---|---|---|---|---|
| doily (k=3) | 1 | **6** | **6** | 1 | — | — | — |
| W(3,3) (k=4) | 1 | **0** | **432** | **0** | 1 | — | — |
| W(3,5) (k=6) | 1 | **0** | ≥13182* | **≥4804*** | ≥16620* | 0 | 1 |

\* 時間打ち切り (各 40 秒) による **下界**。厳密値ではない (`count_status: lower_bound_only`)。
厳密に確定した値は t=0,1,k−1,k (W(3,5) では加えて t=5) と W(3,3)/doily の全 t。

備考:

- **doily**: t=1 の 6 個は ovoid (5 点, 各直線と 1 点で交わる) で、具体的には
  「固定した i を含む全ペア」= 6 個の star。t=2 の 6 個はその補集合 (10 点)。t ごとに
  1/6/6/1、計 14 個。ovoid は 6 個で PGL(2,5) 風の対称性と整合。
- **W(3,3)**: t=1 と t=3 は 0 — W(3,q) (q 奇数) に ovoid が無いという古典的事実と一致。
  t=2 は 20 点集合で各直線と 2 点で交わる **hemisystem** で、厳密に **432 個**。
  432 = |PSp(4,3)|/60 = 25920/60 なので、単一軌道なら stabilizer 位数 60 (≅ A5) と整合
  (軌道分解そのものは本計算では未証明)。補集合対応で t ↔ k−t の個数が一致する
  (1,0,432,0,1) ことも確認。
- **W(3,5)**: t=1 は 534 node で **完全探索して 0** — ovoid 不在を厳密に確認。
  t=3 (hemisystem 行) は **解が存在する**: 40 秒で 4804 個を列挙 (下界)。
  既知の 78 点 hemisystem の存在を独立に追認した。総数は 10⁵ 規模の可能性が高く
  8 分の時間枠では厳密確定できず、下界報告に留めた。補集合対応から t=2 と t=4 の
  真の個数は相等しいはずで、観測下界 (13182 と 16620) は矛盾しない。
- 打ち切り下界は実行ごとに変動する (締切が実時間のため)。probe (低速実装, 40 秒) では
  t=2: 9519, t=3: 3702 であった。

## まとめ (verdict)

1. パラメータ v=b=(q+1)(q²+1), k=r=q+1 と GQ 公理は 3 盤すべて成立。
2. rank(A) = 10 / 25 / 91、corank = 5 / 15 / 65 (厳密, certificate 付き)。
3. corank(A) = mult(−(q+1)) は **3 盤すべてで成立**し、これは
   A_Γ = NNᵀ − (q+1)I と rank(NNᵀ) = rank(N) から従う恒等式 (値 q(q²+1)/2)。
4. CIS: d_t は t に依らず corank に等しい (A·1 = (q+1)·1 のため常に consistent)。
   0/1 解の個数は doily 1,6,6,1; W(3,3) 1,0,432,0,1; W(3,5) 1,0,≥13182,≥4804,≥16620,0,1。
