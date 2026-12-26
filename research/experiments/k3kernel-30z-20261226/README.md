# k3kernel-30z-20261226: B3/B4 (3,0) カーネルの全称閉包 (K3-KERNEL)

K3320 の残課題「B3/B4 の (3,0) 形の FACT 族 grind」を完了させた実験キット。
結論: **奇数帯 k=3 type d 類に bad config B3/B4 の (D_x, D_y) = (3,0) 形は
全称的に存在しない** (K3-KERNEL)。よって (3,0) 形では z ∉ {−2,−4}、
L-PAR (z 偶数) と合わせて z ≤ −6 または z ≥ 0、いずれも
D = 2·max(D_y, D_x+z) − z ≥ 6 が自動成立する。

## 定理と証明チェーン (K3321 に全文)

1. **分割還元** (手証明): D_x = (x_max−x_p)+(x_q−x_min) = 3 の分割は
   (0,3),(1,2),(2,1),(3,0)。(1,2)/(2,1) は
   - p = q 形: D_y = 0 が 2y_p = Y₁+Y₂ ⟹ 2 点が y を共有 ⟺ 2c ∈ Z
     (c = w0x/q0 既約・q0 奇 ⟹ 不可能)
   - p ≠ q 形: 3 点の x が連続整数 ⟹ 弦の差 y₁²−y₃² = 4(x₂−c) ∈ Z
     ⟹ q0 | 4 (既約性) ⟹ 奇 q0 ≥ 3 で矛盾
   で全滅。残る (3,0)/(0,3) は **x 距離 3 ペア (R-gap 9) を強制**。
2. **Q3-C** (K3320): x 距離 3 ⟹ q0 | 6、奇 q0 ⟹ q0 = 3・c ∈ {1/3, 2/3}。
3. **AO** (K3320): k=3 ⟺ P(M) = 3 ⟺ M ∈ {p²q, p⁵}。
4. **型補題** (手証明、本キットで厳密化):
   - (i) M = p²q の 3 ペア z₁,z₂,z₃ の成分はすべて (Re ≡ a, Im ≡ b) (mod 2)
     (a ≢ b、q 奇素数の表現)。R の偶奇は「R が Re 系か Im 系か」
     (どちらの成分が ≡ 0 mod 3 で S に回るか) だけで決まる。
     **R-gap が奇数 ⟺ 2 点の R が異系 (混合型)**。
   - (ii) p ≡ 2 (mod 3) ⟺ α² ≡ β² (mod 3) ⟺ π_p² が Im 系 ⟹
     z₁,z₃ (π_p² を含む) と z₂ (含まない) が逆系 ⟹ 混合型可能。
     p ≡ 1 (mod 3) なら π_p² は Re 系で全ペア同系 ⟹ 全 R-gap 偶数。
   - (iii) M = p⁵ では 3 ペアは π^5, π³p, πp² (すべて π^奇·p^偶) で
     π と同系に統一 ⟹ 全 R-gap 偶数 ⟹ gap-9 不可能
     (k3p5check.js で M = p⁵ ≤ 1e9 の全 3 クラス p ∈ {13,37,61} を数値確認)。
   - よって **gap-9 を持つ k=3 クラスは M = p²q・p ≡ 2 (mod 3)・
     q ≡ 1 (mod 3) (p ≠ q) に限る**。
5. **gap pair (z₁,z₃) 不可能** (手証明): T1/T2 とも偶 = 奇の矛盾。
6. **8 つの因数分解 gap 方程式** (手証明): いずれも
   (α∓β)·(a,b の線形) = ±9 ⟹ α−β ∈ {1,3,9} または α+β ∈ {3,9}。
7. **鏡映被覆** (手証明): P-c ↔ P-a・P-d ↔ P-b (A0 → 3−A0, R → −R,
   z 不変) ⟹ P-a/P-b 解析と全 σ 列挙で全パターンを被覆。
8. **機械 grind** (本キット、完了・**0 サバイバー**):
   - **bounded 7680 サブケース**: k3bound.js で次数解析
     (dangerous 0 件・dependent 1536 件・bounded 7680 件)、
     k3range.js で正確な Cauchy bound を計算 (最大 **1,195,691**)、
     k3grind.js を d = 1 (109s)・d = 3 (218s)・d = 9 (60s + 154s) に分けて
     全範囲走査。**SURVIVORS: 0**。積分候補はすべて (α,β) = (2,1)・T2・
     gap(1,2) の 4 組 (うち q = 169 非素数 1 組、残り 3 組は shape 条件で
     排斥。M = 925 は z = −4 が実在するが (0,3) 形で D = 10、bad ではない)。
   - **dependent 1536 サブケース**: k3dep.js で λ(β) ∈ {±2/3, ±4/3} は
     整数 β ∈ {1,2,3} のみ 288 件。うち 160 は (α,β) 無効、残る
     **128 直線すべて空** (k3line2.js: 正準特殊解 a₀ ∈ [0, |da|) で
     |a₀| ≤ 270・|b₀| ≤ 279・閾値 ≤ 1e5 保証、t ∈ ±150,000 走査。
     旧 k3line.js (±20,000 走査) は特殊解の取り方で閾値が ~27 万に
     なり得るバグがあったため修正版で再確認済み)。
   - **E-KER クロスチェック解明**: K3320 の E-KER 104 件 vs 本 grind の
     前回 90 件の差分は、旧 k3kernel.js / 初期 k3check.js の **qList が
     未ソート**で `q > qcap` の早期 break が b ≥ 3 の q をスキップしていた
     ため。(3,0) クラス 7 件 (M ≤ 2e6) はすべて b ≥ 3 なのでちょうど
     それらが欠けていた (90 + 14 = 104)。ソート修正後 **104 = 104・
     双方向差分ゼロ**。
   - **(3,0) 検出 (4 パターン P-a..P-d 拡張)**: M ≤ 2e6 で 14 イスタンス
     (7 クラス × 2 A0)、すべて z ≤ −50・badCfg = 0。
     **M ≤ 1e8 で 584 gap-9 インスタンス (292 M)・うち (3,0) 94 クラス
     (47 M × 2 A0)・badCfg = 0・minZ = −2534**。
     既知 7 クラス: M = 45373 (z=−50), 61393 (−70), 80053 (−58),
     97393 (−70), 461533 (−138), 953989 (−198), 1161421 (−276)。

## スクリプト

| ファイル | 役割 |
|---|---|
| `scripts/k3sym.js` | 32 個の distinct 3z 多項式の記号列挙 (サブケース導出) |
| `scripts/k3grind.js` | 普遍 grind 本体 (DFILT/BELO CLI、bounded 全範囲走査) |
| `scripts/k3grind-diag.js` | 積分候補の診断ダンプ |
| `scripts/k3bound.js` | サブケースごとの det/num 次数解析 (bounded/dependent/dangerous 分類) |
| `scripts/k3range.js` | bounded サブケースの正確な Cauchy bound 計算 |
| `scripts/k3dep.js` | dependent サブケースの λ(β) 実行可能性 (288 件・β ∈ {1,2,3}) |
| `scripts/k3line2.js` | 修正版直線解析 (128 直線すべて空・t ∈ ±150,000) |
| `scripts/k3check.js` | 4 パターン (3,0) 検出 + E-KER クロスチェック (qList ソート修正済み) |
| `scripts/k3p5check.js` | p⁵ クラス (p ∈ {13,37,61}) の統一型・gap-9 なし数値確認 |

## 出力

| ファイル | 内容 |
|---|---|
| `outputs/gaplist.json` | M ≤ 1e8 の全 gap-9 インスタンス (584 件・M,p,q,A0,z,Dx,Dy,D) |
| `outputs/shape30-4pat.json` | M ≤ 1e8 の (3,0) 4 パターン検出 94 件 (z ≤ −2534・badCfg 0) |
| `outputs/ek-list-2m.json` | K3320 E-KER 104 インスタンスリスト (クロスチェック参照用) |

## 再現

```sh
node scripts/k3sym.js            # 32 distinct sub-case polynomials
node scripts/k3bound.js          # dangerous 0 / dependent 1536 / bounded 7680
node scripts/k3range.js          # max Cauchy bound 1,195,691
node scripts/k3dep.js            # 288 feasible beta, 128 lines
node scripts/k3line2.js           # 128 lines all empty
node scripts/k3grind.js D=1       # bounded family d=1: SURVIVORS 0 (~110s)
node scripts/k3grind.js D=3       # d=3: SURVIVORS 0 (~220s)
node scripts/k3grind.js D=9 A=1   # d=9 lower half: SURVIVORS 0
node scripts/k3grind.js D=9 A=2   # d=9 upper half: SURVIVORS 0
MMAX=2000000 node scripts/k3check.js   # 2e6: 104/104 E-KER match, badCfg 0
MMAX=100000000 node scripts/k3check.js # 1e8: 584 inst / 94 (3,0) / badCfg 0
node scripts/k3p5check.js         # p^5 classes: unified type, no gap-9
```

## エピステミック状態

K3-KERNEL は全称定理: 証明チェーン 1–7 は手証明 (初等代数・弦方程式・
ℤ[i] の mod 2/mod 3 算術)、ステップ 8 は有限閉包 grind (サブケース分割は
記号処理で網羅、各サブケースは Cauchy bound による有限確認で全称)。数値
検出 (k3check.js) は独立実装による確認で証明の代替ではない。

**スコープ**: 本定理は奇数帯 (q0 奇数) の k=3 type d 類に限る。偶数帯
(Q3-C は q0 ∈ {2,6} を許すが L-PAR/L-CONS の偶奇導出と AO は奇数帯用)
は対象外 (K3320 で minD 10 観測・別扱い)。B1/B2 (z > 0 形) と B3/B4 の
非 (3,0) 形 ((0,0),(1,0),(2,0),(4,0),(0,1),(1,1),(2,1),(3,1)) は未解決の
まま (幾何レーン)。**K3-RED 不等式自体はまだ未証明**。M = 625 = 5⁴ の
P(M) 境界 (ゼロ成分ペアの扱い) は未確認だが、grind は a > b ≥ 1・
α > β ≥ 1 のスーパーセットをカバーしているため定理への影響はない。

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
(checkout なし)。
