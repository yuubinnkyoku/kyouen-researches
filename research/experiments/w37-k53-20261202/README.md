# W(3,7) の τ と K(1)、W(3,q) のモーメント恒等式

2026-12-02。`tau-q7-and-w35-census-20261202` の続き。目的は
`τ(W(3,7)) ∈ [53,55]`（下界は Klein–Metsch 2005 Thm 1.3 の q=7 代入、上界は二重鉛筆構成）を
詰めること、および関連する量（`K(1)` = 最大 partial ovoid、`m`-ovoid、最小ブロッキング集合の数）を決めること。

## 主な結果

| 項目 | 結果 | 状態 |
|---|---|---|
| モーメント恒等式（全 q） | `Σ_u C(e(u),2) = (q+1)C(K,2) − C(q+1,2)(v−K) − (q+1)²X + 2qE` | **証明**（K1511） |
| 二重平面の外側 f 点 | `f ≤ q−1` で `≥ q²+q−1+f`、`f = q` で最小は `q²+q−1` のまま（「星」型が等号） | **証明**（K1510, K1512） |
| q=7 の 53 点 | どの共線二重平面の外側にも **15 点以上**必要（全 Z を 1 ILP で厳密に、F ≤ 14 で最小 55） | 計算（K1512） |
| `τ(W(3,7))` | **53 ≤ τ ≤ 55**（未決） | CDCL/DFS とも ~10¹⁵ ノード規模で届かず |
| `K(1)(W(3,7))` | **33 ≤ K(1) ≤ 43**（下界 33 は新規、上界は Tallini） | MILP 未閉、max-clique で挑戦中 |
| H の構造 | 343 点 48 正則、Heisenberg 群 `H₃(F₇)` の Cayley グラフ（スペクトル `48, 6^168, (−1)^48, (−8)^126`） | 検証済み |
| 二重平面 2 つの合併 | q=7 で 3 構成とも最小 55（q=5 は 29） | 計算（K1509 追記） |

## ディレクトリ

| ディレクトリ | 内容 |
|---|---|
| `independent_sat/` | k=53 の CDCL（86 軌道 × 2 符号化）。決着せず。`run_sweep.py` は再開可能 |
| `independent_dfs/` | k=53 の完全 DFS（4 枝刈り）。86/86 時間切れ、k=51 は完全 UNSAT |
| `independent_k1/` | `K(1)` の MILP（343 変数）と 33 点 witness、Heisenberg Cayley 構造 |
| `independent_k1_clique/` | `K(1)` の最大クリーク分枝限定（本ラウンド） |
| `independent_k1_sym/` | `K(1)` の対称性固定 MILP（294 変数、本ラウンド） |
| `independent_k54/` | k=54/53 の局所探索（未被覆 7/14、mu は 35 で停滞） |
| `independent_theory/` | f = q の臨界性、f₀ = 14、数え上げの障害（K1512） |
| `independent_theory2/` | τ ≥ 54 への別路線（本ラウンド） |
| `independent_dp_plus_f/` | 外側 f 点の全 Z 厳密計算（F ≤ 14 で 55） |
| `independent_m3/` | W(3,7) の 3-ovoid 探索（BLP Q9.1、本ラウンド） |
| `independent_census55/` | 二重鉛筆型 55 点集合の全数（本ラウンド） |
| `independent_audit99/`, `independent_audit100/` | 前ラウンドの独立監査 |
| `independent_lit/`, `independent_lit_m3/` | 文献 |

## 直下のスクリプト

- `moment_identity.py`, `moment_fit.py`, `moment_stress.py` — モーメント恒等式の検証と係数の発見
- `two_double_planes.py` — 二重平面 2 つの合併の最小値（`two_double_planes_q{5,7}.json`）
- `w37_spread_count.py` — W(3,7) の spread 数（1,176）と各直線の所属数（147）
- `build_w37.py` などは `tau-q7-and-w35-census-20261202/` 側にある

## 未解決

- `τ(W(3,7))` の 53/54 の可否。CDCL は 1 軌道あたり ~10^7 conflict、DFS は ~10^15 ノード必要と
  見積もられ、現実的な計算予算では届かない。理論的な下界（KlM の改良）が要る。
- `K(1)(W(3,7))` の厳密値（33〜43 のどこか）。
- W(3,7) の 3-ovoid の有無（BLP Q9.1、q>5 で未解決）。
