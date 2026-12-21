# q0struct (ep−/ep+ q0-subset 構造分解) — q0count(ep−) = 4·C(s/2,3)+2・q0count(ep+) = 2 の構造説明

fast lane s11, 2026-12-20 0830z task 4 (ep− 側・K2712) + task 5 (ep+ 側・K2713)。
K2709/K2710 で発見された q0count(ep−) = 4·C(s/2,3)+2 則 (6 点) の
**構造説明** (task 4) と、q0count(ep+) = 2 の構造説明と ep−/ep+ ブリッジ
(task 5)。q0-subset (box = box_q0 を与える 5 点部分集合) を
k=6..10 (s=10..18) の各有理 spot で全列挙し、index 構造を分類した。

## task 4 (K2712): ep− 側の構造 (窓内 11 spot すべてで剛・index タプルは spot 間で完全同一)

点配置: P± = (0, ±R0) (極 2 点)、rung r の 4 点
(±x_r, ±H_r)。q0-subset は次の 3 族に**完全分解**される:

1. **両極を含む subset は存在しない** (poleBoth = 0)。
2. **P± 族** (各極 2·C(K−2,2)+1 個): 極 + rung-1 の H 符号対応ペア
   {(x1,±H1), (−x1,±H1)} + 以下のいずれか:
   - 中間 1 点 (rung a ∈ 2..K−2、極と逆 H 側) + rung-K の 1 点
     (x 符号一致): 2(K−3) 個
   - rung-K の両点 (逆 H 側): 1 個
   - 中間 2 点 (rungs a<b、x 符号そろって極と逆 H 側) + rung-K の 1 点
     (x 符号一致): 2·C(K−3,2) 個
   計 2(K−3) + 1 + 2·C(K−3,2) = **2·C(K−2,2)+1**。
3. **無極族** (4·C(K−2,3) 個): rung multiset は
   {1,1,a,b,K} (a<b ∈ 2..K−2) または {1,a,b,c,K} (a<b<c ∈ 2..K−2)。
   各 group は**ちょうど 4 個** = (rung-1 をペアで取るか 1 点で取るか) ×
   (H 向き 2) × (x 符号 2) の剛な符号パターン。
   group 数 = C(K−3,2) + C(K−3,3) = C(K−2,3)。

### 計数恒等式 (Pascal 2 段)

```
q0count(ep−) = 2·(2·C(K−2,2)+1) + 4·C(K−2,3)
             = 4·C(K−2,2) + 4·C(K−2,3) + 2
             = 4·(C(K−2,2)+C(K−2,3)) + 2
             = 4·C(K−1,3) + 2            (Pascal)
             = 4·C(s/2,3) + 2             (s = 2K−2)
```

K=6..10 で 42/82/142/226/338 を再導出 (K2709/K2710 の観測値と完全一致)。
**則の「4·C(s/2,3)」の 4 は各 group の符号パターン数、「+2」は
両極の type-C (rung-1 ペア + rung-K 両点) の 2 個**に対応する。

### 予想 (q0-STRUCT、全称・未証明)

この 3 族分解は全偶数 s ≥ 10 の ep− 窓で成立する:
(i) 各族の member の box は窓内で恒等的に g2+g_{2K}
(単調性機構で証明可能な見込み・K2711 の T1–T7 手法と同型)、
(ii) 他の 5-subset は box = g2+g_{2K} を取らない。
(i)+(ii) が証明できれば q0count(ep−) = 4·C(s/2,3)+2 は全称定理になる。

### 窓外の観測 (task 4・副次的)

- 窓の下側 (t < cot(π/(2s))) では構造は**切断**される
  (K=10, t=11 で 338→224、type F group と poleOne type A/B/C が欠落)。
- K=8, t=9.25 (窓上端 9.1948 の直上) では**全構造が存続** (142)。
  構造の上側境界は窓上端より上にある。

## task 5 (K2713): ep+ 側の構造と ep−/ep+ ブリッジ

ep+ 窓 t ∈ (cot(π/(4K−5)), cot(π/(4K−4))) (box_q0 = +f_{2K}+g_{2K}) で
q0-subset を全列挙 (k=6..10 × 窓内 2 spot、計 10 spot)。

### R1 [COMPUTED] ep+ q0-subset の完全特定 (剛構造)

- q0count(ep+) = 2 (10/10)。2 つの q0-subset はつねに:
  - **S+ = {P+, r1q0, r1q2, rKq1, rKq3}** (index {0, 2, 4, 4K−1, 4K+1})
  - **S− = {P−, r1q1, r1q3, rKq0, rKq2}** (index {1, 3, 5, 4K−2, 4K})
- 記述子: 極 1 つ + rung-1 の H 符号が極と一致するペア + rung-K の
  H 符号が極と逆のペア。S− = S+ の y 反射。index タプルは全 spot で同一。

### R2 [PROVED] branch theorem: box5(S±) の完全決定 (K ≥ 4・手証明)

U/V 座標-原子辞書 (U(q0) = −g_{2r}, U(q1) = −f_{2r}, U(q2) = +f_{2r},
U(q3) = +g_{2r}, U(P±) = ∓N^k) と trig 帰着
(f_{2r} = N^k√2 sin(2rθ−π/4), g_{2r} = N^k√2 sin(2rθ+π/4), t = cot θ)
により、6 つの符号条件 (U-max = g_{2K} ∧ U-min = −f_{2K}) を
積和公式で因数分解すると:

| θ の範囲 | t の範囲 | box5(S±) | 意味 |
|---|---|---|---|
| θ ∈ (0, π/(4K−4)) | t > cot(π/(4K−4)) | **g_2 + g_{2K}** | ep− の box_q0 と同一 |
| θ ∈ [π/(4K−4), π/(2K+2)] | cot(π/(2K+2)) ≤ t ≤ cot(π/(4K−4)) | **f_{2K} + g_{2K}** | ep+ の box_q0 と同一 |
| θ が π/(2K+2) 直上 | t が cot(π/(2K+2)) 直下 | f_2 + g_2 | さらに深い branch が存在 |

ep+ 窓は恒等領域に含まれる (K ≥ 4)。証明は `K2713-q0-epplus-structure.md`。

### R3 [COMPUTED] 境界の数値ピン (分解能 1e-3)

上端 = cot(π/(4K−4)) (K=6: (6.313, 6.314)・K=8: (8.875, 8.876)・
K=10: (11.430, 11.431))、下端 = cot(π/(2K+2)) (K=6: (4.381, 4.382)・
K=10: (6.951, 6.961))。手証明の境界予測と一致。

### R4 [COMPUTED] ep−/ep+ ブリッジ

ep− 窓 5 spot (K=6..10) で box5(S±) = g_2+g_{2K} が厳密成立し、
S± は ep− q0-subset ファミリーのメンバー (5/5)。
ep− count = 4·C(K−1,3)+2 = 42/82/142/226/338 を新規 5 spot で再確認。
K=8 t=9 の全 142 個の分類で S± は rung multiset {1,1,K,K} を持つ
**唯一の 2 個** = task 4 の P± 族 (2·C(K−2,2)+1) の「+1」端点メンバー。

### 解釈

ep−/ep+ の窓境界 cot(π/(4K−4)) は **f_{2K} = g_2** の交差
(U(rKq1) = U(r1q0)) であり、K2685 の box_q0 pin 切替と同じ点。
S± は pin 切替をまたいで box 値を pin に追従させる「ブリッジ」subset:
ep− 窓ではファミリー (4·C(K−1,3)+2 個) の一員、ep+ 窓では pin が
下がった値 f_{2K}+g_{2K} を達成する唯一の 2 個 (q0count(ep+) = 2)。

## 実行方法

```sh
node q0struct.js    # task 4: 5 k × 1 spot の初回構造分解 (q0struct1.json)
node q0struct2.js   # task 4: 5 k × 3 spot の分解検証 + 符号シグネチャ (q0struct2.json)
node xcheck-struct.js  # task 4: 独立実装による K=10 spot 23/2 の再計算
node q0struct-epplus.js # task 5: ep+ 窓 q0-subset 全列挙 (15 spot)
node epplus-extra.js    # task 5: 窓内外 14 spot で box5(S±) と fg の厳密比較
node epplus-spans.js     # task 5: uspan/vspan 分離 (uspan = vspan 20/20)
node epplus-argmm.js     # task 5: branch ごとの U-argmax/argmin (17 spot)
node epplus-boundary.js  # task 5: 恒等領域境界探索 (41 spot)
node epplus-bridge.js    # task 5: ep− 窓ブリッジ検証 + ep− count 再確認
node epplus-infamily.js  # task 5: K=8 t=9 全 142 個分類 ({1,1,K,K} 一意)
```

## 検証

- task 4: xcheck-struct.js (独立実装・再帰組合列挙 + model.js box5):
  K=10 spot 23/2 で total 338・poleOne 114・poleNone 224・per pole 57・
  group 56・全 group size 4・poleOne の index タプル完全一致・allOK true。
  決定性: q0struct2.js 2 回実行 byte 一致 (sha256 9cacca3b…)。
- task 5: 全 7 script で決定性 2 回実行 byte 一致
  (outputs/determinism-epplus.txt)。境界ピンは手証明予測
  (cot(π/(4K−4))・cot(π/(2K+2))) と 1e-3 分解能で一致。
  ep− count の新規 5 spot 再確認は K2712 の別 spot と独立。

## ファイル

- task 4: `q0struct.js`、`q0struct2.js`、`xcheck-struct.js`、
  `outputs/q0struct1.json`、`outputs/q0struct2.json`、
  `outputs/xcheck-struct.json`、`outputs/determinism.txt`
- task 5: `q0struct-epplus.js`、`epplus-extra.js`、`epplus-spans.js`、
  `epplus-argmm.js`、`epplus-boundary.js`、`epplus-bridge.js`、
  `epplus-infamily.js`、`K2713-q0-epplus-structure.md` (証明メモ)、
  `outputs/q0struct-epplus.json`、`outputs/epplus-*.json` (6 件)、
  `outputs/determinism-epplus.txt`
- 共通: `model.js` (s12〜s18 kit と同一 sha256)、`MANIFEST-sha256.txt`

## エピステミック状態

- task 4 [COMPUTED] (k=6..10 の有限 spot・完全列挙)。
  q0-STRUCT 予想は [CONJECTURED] (全称・未証明)。
  k-ladder 則 4·C(s/2,3)+2 は [OBSERVED-EXPLAINED]。
- task 5: branch theorem (box5(S±) の領域決定) は **[PROVED]**
  (手証明・K ≥ 4)。q0count(ep+) = 2・剛性・ブリッジメンバーシップ・
  境界ピンは [COMPUTED] (k=6..10、計 41+ spot)。
  q0count(ep+) = 2 の k ≥ 11 への全称主張は行わない。
- 11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
  check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
