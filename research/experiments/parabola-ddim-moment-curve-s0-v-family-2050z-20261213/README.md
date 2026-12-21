# V族（窓拡張族）: 6族統一と cap 20m 被覆閉包・μ₄₉以降の block-sporadic モデル

s0放物線モーメント曲線・高速レーン 2026-12-13 2050z セッション。
K2285（L′/R 族）の直接の続き: K2283 §6 の残課題「cap 20m での被覆完全性と
merged μ-index 延伸」に取り組み、その過程で既知6族を厳密に統一する
**V族（window-extension family）** を特定した。

## 何が起きたか

1. cap 20m census を m=100 で再検査したところ、K2285 後もなお
   **4つの未説明値 [1796, 1988, 1992, 1996]** が残存（m∈{33,50,58,64} は L′/R で完全被覆）。
2. witness を解析すると、4値とも「窓 [A,B] を両端から 1〜2 拡張し、3穴を開ける」
   共通構造。A相対座標で一般化すると **V(i,j;b,c)** 4パラメータ族になる。
3. 代数確認で、**V族は H(1;・)・L・M・K・L′・R の6族を状態identityで厳密に包含**
   （J/N は4穴構造で V外）。GA=L(1)=V(1,1;1,0)、GC=M(2)=V(2,1;1,0)。
4. 新4値は V(1,1;1,1)=18m−4、V(1,1;2,1)=20m−12、V(1,2;2,0)=20m−8、
   V(2,1;2,1)=20m−4。いずれも既知族の値と m=100 でのみ偶然一致が切れる
   （K2285 の m=58残余と同一機構）。
5. stack+V で cap 20m 被覆は **10サンプルすべて完全**（33,40,45,50,58,64,70,85,100,125）。
6. μ-index は K2284 の μ₂..μ₄₈ 普遍性が sharp であることを確認し、
   μ₄₉以降を **block B = [14m−8..14m+8]（step 4）と pool sporadic
   s(m)=2·8·(m−7)=16m−112 の歩行モデル** で完全に特徴づけた。

## V族の定義（A相対座標、A=0, H=m, B=4m）

- 状態: X = [0, 4m] \ {a, m−b, 4m−c} ∪ {−i, 4m+j}、ただし **a = b + c + j − i**
- 増分: **inc = (8j + 2b + 8c)·m + (i² + j² − a² − b² − c²)**
- 有效性: i, j ≥ 1（両端拡張）、3穴は相異なり窓内、和保存は a の式で自動
- 包含（状態identity・proved）:
  L(p) = V(p,p;1,0)、M(p) = V(p,1;1,p−2)、K(p,c) = V(p,p+c;−c,0)、
  L′(p) = V(p,1;1,p−1)、R(p) = V(p,p;−2,2)、H(1;x1) = V(1,1;x1,0)（値identity）

## ファイル

- `scripts/v_family_check.py` — 検証器 V1..V6（下記）。**ALL PASS ×2 byte-identical**
- `scripts/mu_ext_probe.py` — 出発点: cap 20m 被覆（L′/Rのみ）で m=100 に4残余を検出
- `scripts/m100_unexplained_probe.py` — 4値の pmax 拡張再検査（pmax=60/100 でも未説明）+ witness
- `scripts/v_family_probe.py` — V値の層別吸収表（5サンプル、全 V値が census 内・既知層と一致 or 新値）
- `scripts/v_reach_check.py` — R1 公式+和保存 / R2 V状態のBFS到達可能性（182状態、違反0）
- `scripts/fresh_coverage_probe.py` — 新規サンプル m∈{40,45,70,85,125} で V込み被覆完全
- `scripts/mu_index_table.py` — K2283規約での決定的 μ-index 表（μ₄₇=最初の非普遍）
- `scripts/window_scan.py` — 位置47..51の m=50..58,64,100 スキャン + m=58 tag
- `scripts/block_scan2.py` — block-sporadic 予測の m=59..125 検証（予測完全的中）
- `scripts/s0_minnorm_theorem.py` ほか verbatim 依存6本（1930zキットと同一blob）
- `output/v-family-check.log` — 検証器2回実行（byte-identical）
- `output/probes.log` — 探索ログ（上記プローブ出力）
- `output/v-family-probe-rerun.log` — v_family_probe 完全出力（177行）

## v_family_check.py の検証項目（ALL PASS ×2）

- **V1** inc公式+和保存: box (i,j∈[1,4], b∈[−2,8], c∈[0,8])、m∈{13,25,33,50,58,64,100,125}
  の333有効状態、違反0
- **V2** 包含identity: L/M/K/H(1;・)/L′/R の公式と V 公式が m 8値×632組で完全一致
- **V3** V状態のBFS到達可能性: m∈{58,100}、72状態、未到達0
- **V4** cap 20m 被覆（stack+V）: m∈{58,100} で unexplained=[]
- **V5** block-sporadic モデル: m∈{50,51,52,53,55,57,58,59,61,64,100} で
  vals[47:52] == sorted(set(B∪{s}))[:5] かつ s∈census
- **V6** m=100 witness identity: census witness(1796/1988/1992/1996) == V状態

## 結果の格付け

- V族の inc 公式・包含identity: **proved**（代数identity + 機械検証 V1/V2）
- V状態の到達可能性（box内）: **computed**（有限検査、全称は予想）
- cap 20m 被覆完全性: **computed**（10サンプル、全称は予想）
- μ₄₉非普遍性: **computed**（m∈{50..59,61,64,70,85,100,125}）
- block-sporadic モデルの全称化（s(m) の pool 所属証明など）: 未解決・次回課題
