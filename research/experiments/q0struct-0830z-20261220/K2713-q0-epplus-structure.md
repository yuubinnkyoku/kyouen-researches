# K2713: q0count(ep+) = 2 の構造説明と ep−/ep+ ブリッジ (Q0-EPPLUS-STRUCT)

日付: 2026-12-20 (0830z s11 高速レーン、task 5)
前身: K2694 (s=8 ep+ anchor, q0count=2)、K2709/K2710 (k-ladder 6点で q0count(ep+) = 2 は窓内定数)、K2712 (ep− 側 q0-STRUCT)
このメモは q0struct-0830z-20261220 kit への追記 (task 5)。

## 主結果

### R1 [COMPUTED] ep+ q0-subset の完全特定 (剛構造)
ep+ 窓 t ∈ (cot(π/(4K−5)), cot(π/(4K−4))) (s = 2K−2、box_q0 = +f_{2K}+g_{2K} = 2Im(z^{2K})) において、
5点部分集合の全数列挙 C(4K+2,5) を k=6..10 の各2 in-window spot (計10 spot) で実行した結果:

- q0count(ep+) = 2 (10/10)
- 2つの q0-subset はつねに同一の剛構造:
  - **S+ = {P+, r1q0, r1q2, rKq1, rKq3}** (index {0, 2, 4, 4K−1, 4K+1})
  - **S− = {P−, r1q1, r1q3, rKq0, rKq2}** (index {1, 3, 5, 4K−2, 4K})
- 記述子: 極1つ + rung-1 の H符号が極と一致するペア (S+ なら q0,q2 = +H) + rung-K の H符号が極と逆のペア (S+ なら q1,q3 = −H)。S− = S+ の y 反射 (共役)。index タプルは spot 間で完全同一 (k=6..10 の全窓内 spot)。

### R2 [PROVED] branch theorem: box5(S±) の完全決定 (K ≥ 4)
t = cot θ とおくと、box5(S±)(t) は区分的多項式でなく区分的「原子式」であり、次が成り立つ:

| θ の範囲 | t の範囲 | box5(S±) | 意味 |
|---|---|---|---|
| θ ∈ (0, π/(4K−4)) | t > cot(π/(4K−4)) | **g_2 + g_{2K}** | ep− の box_q0 と同一 |
| θ ∈ [π/(4K−4), π/(2K+2)] | cot(π/(2K+2)) ≤ t ≤ cot(π/(4K−4)) | **f_{2K} + g_{2K}** | ep+ の box_q0 と同一 |
| θ が π/(2K+2) 直上 | t が cot(π/(2K+2)) 直下 | f_2 + g_2 | (さらに深い branch が存在: K=9,10 t=5 で rung-K ペア逆転を観測) |

ep+ 窓 (cot(π/(4K−5)), cot(π/(4K−4))) は恒等領域 [cot(π/(2K+2)), cot(π/(4K−4))] に含まれる (K ≥ 4)。

### R3 [COMPUTED] 境界の数値ピン (分解能 1e-3)
- 上端 = cot(π/(4K−4)): K=6 ZERO@6.313 / POS@6.314 (cot(π/20)=6.31375)、K=8 ZERO@8.875 / POS@8.876 (cot(π/28)=8.875245)、K=10 ZERO@11.430 / POS@11.431 (cot(π/36)=11.43005)
- 下端 = cot(π/(2K+2)): K=6 POS@4.381 / ZERO@4.382 (cot(π/14)=4.38129)、K=10 POS@6.951 / ZERO@6.961 (cot(π/22)≈6.9564)
- 粗い一貫性: K=7 下端 cot(π/16)=5.027 (POS@5, ZERO@7)、K=8 下端 cot(π/18)=5.671 (POS@5, ZERO@8.6+)、K=9 下端 cot(π/20)=6.314 (POS@5, ZERO@9.5)

### R4 [COMPUTED] ep−/ep+ ブリッジ
ep− 窓 5 spot (K=6..10: t = 13/2, 77/10, 9/1, 51/5, 23/2) で:
- box5(S±) = g_2 + g_{2K} が厳密成立 (5/5) — ep− の box_q0 そのもの
- S± は ep− q0-subset ファミリーのメンバー (5/5)
- ep− count = 4·C(K−1,3)+2 = 42/82/142/226/338 を新規5 spot で再確認 (K2712 の別 spot と独立)
- K=8 t=9 の全142個の分類で、S± は rung multiset {1,1,K,K} を持つ唯一の2個。K2712 の P±族 = 2·C(K−2,2)+1 の「+1」端点メンバーが S± に相当 (残り30 = multiset {1,1,a,K} 10個 + {1,a,b,K} 20個、a,b ∈ 2..K−1)。

### 解釈
ep−/ep+ の窓境界 cot(π/(4K−4)) は **f_{2K} = g_2** (rung-K 左列 U値 −f_{2K} と rung-1 右列 U値 −g_2 の交差、すなわち U(rKq1) = U(r1q0)) の点であり、K2685 の box_q0 pin 切替 (+g_2+g_{2K} → +f_{2K}+g_{2K}) と同じ交差点である。S± はこの切替をまたいで box 値を pin に追従させる「ブリッジ」subset である: ep− 窓ではファミリー (4·C(K−1,3)+2 個) の一員、ep+ 窓では pin が下がった値 f_{2K}+g_{2K} を達成する唯一の2個 (q0count(ep+) = 2) となる。ep− 側の他の 4·C(K−1,3) 個は U-min の担い手が r1q0 (−g_2) のままであるため pin 切替後に取り残される。

## 証明 (R2、K ≥ 4)

### Step 1: 座標-原子辞書
model_points より rung r の点は (±x_r, ±H_r) で、rung_coords の積 w1·w2 = N^{k−r}·conj(z)^{2r} および xr = 積の虚部・Hr = 積の実部であることから、
x_r = −N^{k−r}Im(z^{2r}), H_r = N^{k−r}Re(z^{2r})。
U = x−y, V = x+y として (f_{2r} = N^{k−r}(Im−Re)(z^{2r}), g_{2r} = N^{k−r}(Im+Re)(z^{2r}), 1 = N^k):
- U(q0) = −g_{2r}, U(q1) = −f_{2r}, U(q2) = +f_{2r}, U(q3) = +g_{2r}
- V(q0) = −f_{2r}, V(q1) = −g_{2r}, V(q2) = +g_{2r}, V(q3) = +f_{2r}
- U(P±) = ∓N^k, V(P±) = ±N^k
数値検証: K=6 t=6 で U(rKq3) = g_{12} = 1327023361、U(rKq1) = −f_{12} = −3377116079、U(r1q2) = f_2、U(r1q0) = −g_2、いずれも原子値と厳密一致。

### Step 2: S± の U 集合と対称性
U(S+) = {−N^k, −g_2, f_2, −f_{2K}, g_{2K}} (N^k 単位で {−1, −g_2, f_2, −f_{2K}, g_{2K}})、U(S−) = −U(S+) (多重集合として)。
S+ は x → −x で不変 (P+ は x=0、q0↔q2、q1↔q3) であり、U(−x,y) = −V(x,y) なので U(S+) = −V(S+)、よって uspan = vspan、box5(S+) = uspan(S+)。box5(S−) = box5(S+) (U 集合の符号反転で span 不変)。

### Step 3: trig 帰着
z = |z|e^{iθ}, t = cot θ。z^{2r} = N^r e^{2irθ} より
f_{2r} = N^{k−r}·N^r·(sin−cos)(2rθ) = N^k√2 sin(2rθ−π/4)、g_{2r} = N^k√2 sin(2rθ+π/4)。
N^k 単位で f_{2r} = √2 sin(2rθ−π/4), g_{2r} = √2 sin(2rθ+π/4), 1 = 1。

### Step 4: 恒等領域
box5(S+) = f_{2K}+g_{2K} ⟺ U-max = g_{2K} かつ U-min = −f_{2K} ⟺ 以下の6条件:
(1) g_{2K} ≥ f_2、(2) g_{2K} ≥ −1、(3) g_{2K} ≥ −g_2、(4) f_{2K} ≥ 1、(5) f_{2K}+f_2 ≥ 0、(6) f_{2K} ≥ g_2。
積和公式で:
(1) ⟺ 2cos((K+1)θ)sin((K−1)θ+π/4) ≥ 0、(3) ⟺ 2sin((K+1)θ+π/4)cos((K−1)θ) ≥ 0、
(5) ⟺ 2sin((K+1)θ−π/4)cos((K−1)θ) ≥ 0、(6) ⟺ 2cos((K+1)θ)sin((K−1)θ−π/4) ≥ 0、
(2) ⟺ sin(2Kθ+π/4) ≥ −1/√2、(4) ⟺ sin(2Kθ−π/4) ≥ 1/√2。

I = (π/(4K−4), π/(2K+2)) 上で:
- (K+1)θ ∈ ((K+1)π/(4K−4), π/2) ⊂ (0, π/2) ⟹ cos > 0
- (K−1)θ−π/4 ∈ (0, π(K−3)/(4(K+1))) ⊂ (0, π/2) ⟹ sin > 0 … (6) ✓
- (K−1)θ+π/4 ∈ (π/2, π(3K−1)/(4(K+1))) ⊂ (π/2, π) ⟹ sin > 0 … (1) ✓
- (K−1)θ ∈ (π/4, π(K−1)/(2(K+1))) ⊂ (π/4, π/2) ⟹ cos > 0 … (3)(5) ✓
- (K+1)θ+π/4 ∈ (πK/(2(K−1)), 3π/4) ⊂ (π/2, 3π/4) ⟹ sin > 0 … (3) ✓
- (K+1)θ−π/4 ∈ (π/(2(K−1)), π/4) ⊂ (0, π/4) ⟹ sin > 0 … (5) ✓
- 2Kθ+π/4 ∈ (π(3K−1)/(4(K−1)), π(5K+1)/(4(K+1))) ⊂ (π/4, 5π/4) ⟹ (2) ✓
- 2Kθ−π/4 ∈ (π(K+1)/(4(K−1)), π(3K−1)/(4(K+1))) ⊂ [π/4, 3π/4] ⟹ (4) ✓
よって I で box5(S±) = f_{2K}+g_{2K}。端点では tie (θ_u で f_{2K} = g_2、θ_l で g_{2K} = f_2 かつ f_{2K} = g_2) だが span は不変なので閉区間で成立。

### Step 5: 領域の外
- θ < π/(4K−4): cos((K+1)θ) > 0、sin((K−1)θ−π/4) < 0 ⟹ (6) 反転 (f_{2K} < g_2)。一方 (1) は (K+1)θ < π/2、(K−1)θ+π/4 ∈ (π/4, π/2) より成立、(2) は 2Kθ+π/4 ∈ (π/4, π(3K−1)/(4(K−1))) ⊂ (π/4, 5π/4) より成立、f_{2K}+g_{2K} = 2N^k sin(2Kθ) > 0 (2Kθ < π·K/(2(K−1)) < π)、g_2 = √2 sin(2θ+π/4) ≥ 1 (2θ+π/4 ∈ (π/4, π(K+1)/(4(K−1))) ⊂ (π/4, 3π/4))、f_2+g_2 = 2N^k sin(2θ) > 0。よって U-max = g_{2K}、U-min = −g_2、box5(S±) = g_2+g_{2K} (θ ∈ (0, π/(4K−4)) 全域)。
- θ が π/(2K+2) 直上: cos((K+1)θ) < 0 ⟹ (1)(6) 同時反転。直近では f_2 ≥ −1 (2θ−π/4 > −π/4)、f_2+f_{2K} = 2N^k√2 sin((K+1)θ−π/4)cos((K−1)θ) > 0、g_2 ≥ 1、f_2+g_2 > 0 より U-max = f_2、U-min = −g_2、box5(S±) = f_2+g_2。より深い θ では追加の branch 切替が存在 (K=9,10 t=5 で U-max = −f_{2K}, U-min = −g_{2K} の逆転ペアを観測)。

### Step 6: 境界の同定
上端 θ_u = π/(4K−4) は (6) の等号 f_{2K} = g_2 (2Kθ−π/4 = 2θ+π/4 の m=0 解)。下端 θ_l = π/(2K+2) は (1) の等号 g_{2K} = f_2 かつ (6) の等号 f_{2K} = g_2 (2Kθ+π/4 = π−(2θ−π/4) および 2Kθ−π/4 = π−(2θ+π/4) の m=0 解、π−x 対称で同時)。数値ピン (R3) と一致。

## エピステミック規約
- R2 (Step 1–6) は手証明 [PROVED] (K ≥ 4)。model/atoms の定義は K2685/K2701 の既確定事実に依存。
- R1/R3/R4 は有限計算 [COMPUTED] (k=6..10、計 41+ spot、BigInt 完全一致、決定性 2 回実行 byte 比較)。q0count(ep+) = 2 の k ≥ 11 への全称主張は行わない (branch theorem の box5(S±) 部分は全称)。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## ファイル (この kit への追記)
- q0struct-epplus.js — ep+ 窓 q0-subset 全数列挙 (k=6..10 × 3 spot、窓内 10 + 窓外対照 5)
- epplus-extra.js — 窓内外 14 spot で box5(S±) と f_{2K}+g_{2K} の厳密比較
- epplus-spans.js — uspan/vspan 分離 (uspan = vspan を 20/20 で確認)
- epplus-argmm.js — branch ごとの U-argmax/argmin (17 spot)
- epplus-boundary.js — 恒等領域の境界探索 (41 spot、ZERO/POS 符号)
- epplus-bridge.js — ep− 窓 5 spot でのブリッジ検証 + ep− count 再確認 + 境界ピン 8 spot
- epplus-infamily.js — K=8 t=9 の全142個分類 ({1,1,K,K} の一意性)
- outputs/q0struct-epplus.json, epplus-extra.json, epplus-spans.json, epplus-argmm.json, epplus-boundary.json, epplus-bridge.json, epplus-infamily.json, determinism-epplus.txt
