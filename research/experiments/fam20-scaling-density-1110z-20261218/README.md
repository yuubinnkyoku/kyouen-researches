# fam20-scaling-density-1110z-20261218 — スケーリング定理・反証・密度 (K2618/K2619/K2620)

高速レーン 1110z セッション (2026-12-18)。1030z セッション (K2617:
サイズ20族 m=p² の完全 failure 条件) の直接の続きで、残っていた
「スケーリング観測の rest·p² 側」と「境界の数論」を解決・反証した。

## 成果 (新規3件・すべてK項目化)

### 1. Lemma S — 不活性・分岐スケーリング定理 (K2618, proposition/proved)

q = 2 または q ≡ 3 (mod 4) 素数に対し X_{q·m} = q·X_m (集合等式、全称)。
初等手証明 (mod 4 平方数、−1 非QR)。帰結: rest が 2^a·∏(q≡3) のとき
failure(rest·p²) ⟺ failure(p²) ⟺ b² ≥ 15a² が**全称定理**に。
0900z センサスの不活性側観測 (41²・61² の rest∈{1,2,3} 倍など) が定理化。
機械検証: 12,000 組の直接 scan 集合等式 + fam20 族 2,321 クラスの
W/D/failure 不変 + m≤600 の 981 組 W/D スケーリング、すべて不一致 0。

### 2. スプリットrestスケーリング予想の反証 + Lemma R (K2619, proposition/refuted)

「m = rest·p² fails ⟺ p² fails」のスプリット側 (ℓ ≡ 1 mod 4) を
大規模実験で反証 (3,357 クラス、1,137 の両方向スケーリング不一致):
- 最小反例 m = 845 = 5·13² (W=D=246、13² は非 failure)。
  0900z センサスの size-60 failure に既に含まれていた。
- 逆方向: 2969² は failure だが 5·2969² = 44,074,805 は非 failure。
- W(X_{ℓp²}) < ℓ·W(X_{p²}) が 3,357/3,357 で厳密成立
  (W はスプリット倍で決して乗法的でない)。
- Lemma R (全称): X_{ℓ^h p²} = (ℓ^h p²)·{unit·e^{i(2(e−2)α_p+2(j−h)α_ℓ)}}。
  failure は位相 (α_ℓ, α_p) ∈ (0°,45°)² のみの関数。
- per-ℓ failure 率: 1/210 (ℓ=5) 〜 38/210 (ℓ=29)。ℓ∈{5,17,29,53} は
  p² failure と 100% 反相関。スワップ非対称 (56 対中 both=2, exactly-one=8)。
- 209 件のスプリットrest failure はすべて witness 窓に上軸点 (0,m)
  (ε=1 予想 K2616 への新支持 209/209)。
- open: F_h ⊂ (0°,45°)² の特徴づけ。

### 3. 密度定理 (K2620, proposition/proved)

p ≡ 1 (mod 4) 素数中の fam20 failure 密度 =
(4/π)·arctan(1/√15) = 0.32172249302066497508…。
K2617 (全称) + Hecke の Gaussian 素数角等分布 (1918/1920、引用) から導出。
failure・非 failure とも無限。機械検証: p ≤ 10⁶ は出版表と完全一致、
p ≤ 10⁸ (2,880,504 素数) まで数値収束 (0.321675)。

## 追加の独立検証 (アンカー)

- 0900z センサス q0=1 failure 全 1,115 件を完全独立コード経路
  (一般M Gaussian assembly + span W/D) で再検証、不一致 0。
- 対照: m ≤ 6324・族シグネチャ {1,2,1,1,1,2,1,3} の非 failure 側
  3,913 クラス、両方向不一致 0。
- 自クラス 58 件がセンサス範囲内で全一致。

## ファイル

```
proof.md                     手証明 (Lemma S・Lemma R・密度導出・反証の定式化)
scripts/lib.js               核心ライブラリ (sieve/Cornacchia/assembly/scan/W・D/witness)
scripts/fam20_recheck.js     211 素数アンカー検証 (出版 W/D/fail と完全一致)
scripts/inert_scaling_check.js  Lemma S 検証 (12,000 組 + fam20 族 + m≤600)
scripts/split_scaling_check.js  スプリット反証実験 (3,357 クラス)
scripts/anchor_check.js      センサス照合・brute 再検証・witness 構造 (A)-(E)
scripts/verify_census_failures.js  センサス 1,115 件の独立再検証 + 対照
scripts/density_bands.js     密度センサス (p ≤ 10⁷/10⁸、アンカー一致)
outputs/out-inert-scaling.json       (ALL ZERO)
outputs/out-split-scaling.json       (3,357 クラス・1,137 不一致・209 failure)
outputs/out-anchor-check.json        (A:58/0 C:420/0 D:700/0 E:209/209)
outputs/out-census-reverify.json     (1,115/0・対照 3,913/0)
outputs/out-density-10000000.json    (332,180 素数・106,838 failure)
outputs/out-density-100000000.json   (2,880,504 素数・926,586 failure)
```

anchor-fam20-pmax3000.json / anchor-fam20-extend-1000000.json /
anchor-q012-census.json は出版済みアンカー (1030z/0900z キット由来、本キット
scripts/ と同じ形式) で scripts/ の入力。repo 内の正本:
research/experiments/fam20-criterion-1030z-20261218/outputs/fam20-pmax3000.json 等。
ローカル実行時は scripts/ に置く。

## 再現

```sh
node fam20_recheck.js            # 211 素数アンカー (数秒)
node inert_scaling_check.js      # Lemma S (約2分)
node split_scaling_check.js      # スプリット反証 (約19秒)
node anchor_check.js             # 照合・brute (数分)
node verify_census_failures.js   # センサス再検証 (約1分)
node density_bands.js 10000000   # 密度 10⁷ (約4秒)
node density_bands.js 100000000  # 密度 10⁸ (約37秒)
```

## 限界・慣例開示

- Lemma S・Lemma R・密度導出は手証明 (proof.md)。機械検証はあくまで
  有限の独立確認であって証明の代替ではない。
- スプリット側の per-ℓ マップ・反相関・ε=1 支持 209/209 は
  有限観測 (標本) であり全称主張ではない。
- 密度定理の等分布部分は Hecke の古典的定理の適用 (引用)。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
- check.py/build.py 未実施 (repo checkout なし・慣例開示)。
  ユーザーPC 到達不可 (scheduled task 実行)。
- own-bug 4件 (expW 簿記・h=E 誤配・アンカーフィールド名・scanCircleClass
  の (±m,0)) は proof.md §6 に開示。最終実行はすべて修正後。

## 追加実験 (addendum・同セッション後半): 反相関の耐圧試験と ℓ-type マップ

K2619 の観測「ℓ ∈ {5,17,29,53} は p² failure と 100% 反相関」を追加試験:

1. **耐圧試験** (anticorr_stress.js): p ≤ 10⁵ の全 4,783 素数で
   反相関違反 0 (both=0・4,782 クラス/ℓ)。ℓ=37 は逆の完全相関
   (300/300 が p² failure 上)。
2. **ℓ-type マップ** (ell_sweep.js): ℓ ≤ 500 の全 44 スプリット素数 ×
   p ≤ 30,000。type A (反相関) は α_ℓ ∈ [14.04°, 32.74°] の 23/23、
   type C (完全相関) は α_ℓ ∈ (8.53°, 9.46°] の 3 素数 (37/173/409) で
   **帯**、それ以外は type M。
3. **α → 45°−α 不変性** (Lemma R からの系・全称・proof.md §7.3):
   F(45°−α_ℓ, α_p) = F(α_ℓ, α_p)。ℓ-type は 22.5° 対称で、
   type C 帯の鏡映 (35.5°, 36.5°) に type C があるはずという
   検証可能な予言を生成 (ℓ ≤ 500 に該当素数なし・次候補で検証待ち)。
4. witness-window 基準 (K2615) は追加 3,220 クラス (372 failure) でも
   W=D 判定と一致 (不一致 0)。

追加ファイル:
```
scripts/anticorr_stress.js   反相関耐圧試験 (ℓ∈{5,17,29,53,37} × p≤10⁵)
scripts/ell_sweep.js         ℓ-type マップ (ℓ≤LMAX × p≤PMAX)
outputs/out-anticorr-100000.json
outputs/out-ell-sweep-30000-150.json
outputs/out-ell-sweep-30000-500.json
```

再現: `node anticorr_stress.js 100000` (約38秒)・
`node ell_sweep.js 30000 150` (約40秒)・`node ell_sweep.js 30000 500` (約113秒)

## 追加実験 2 (addendum-2・同セッション続き): 鏡映C帯の予言実証と連続タイプマップ

1. **鏡映C帯の予言実証 (mirror_band.js)**: α_ℓ ∈ (35.5°, 36.5°) の
   スプリット素数は ℓ ≤ 50,000 に 56 個あり、**すべて type C**
   (lFailOnly=0・p ≤ 3×10⁴ の 1,611 素数とそれぞれ比較)。
   実測 type C 連続区間は [35.301°, 36.939°] (96 素数)。外側の type M は
   境界層構造 (lFailOnly が帯端へ近づくほど下側 8→1 に単調減少・
   上側 1→9 に単調増加) を示す。
2. **境界層の位相構造 (fringe_pairs.js)**: 下側フリンジの違反 α_p は
   すべて p² failure しきい値 θ₀/2 = 7.2388° 直上 (7.24°–7.35°) と
   45° 鏡映 (37.66°–37.69°) に集中。上側フリンジは 20.47°–20.56° と
   鏡映 24.41°–24.54° (22.5° 対称ペア) に集中。
3. **連続拡張 F̂ (boundary_map.js)**: Lemma R の証明は (u,v) の素数性を
   使わないため、assembled 60点集合の W/D/failure は任意の正整数対に
   対しても (α_ℓ, α_p) のみの関数。有理角近似 (u,v ≤ B・角誤差
   < 10⁻⁵°) + BigInt 厳密 W/D で素数格子の外を評価できる。
   検証: 素数対 8,051 クラスで F̂(素数角) と直接判定が 0 不一致。
4. **ℓ-type の完全連続マップ (境界 ±10⁻⁴°)**:
   M (0°, 8.0558°) | C [8.0558°, 9.6984°] | M (9.6984°, 11.6789°) |
   A [11.6789°, 33.3211°] | M (33.3211°, 35.3017°) | C [35.3017°,
   36.9442°] | M (36.9442°, 45°)。
   - C帯下端 35.30165° = family-1 窓の上端 w(α_ℓ) が p² failure
     しきい値 θ₀/2 を上から横切る交点 (ε 外挿で収束)。
   - C帯上端 36.94423° = family-2 窓の cusp で、**曲線
     4α_p = 45° + α_ℓ 上にある** (2独立方法 + 鏡映 8.055773° =
     45° − 36.944227° が完全一致・数値精度 10⁻⁵°)。
   - A帯端 11.67886° = failure 帯窓 (45°−θ₀/2 锚付き) の閉じる cusp
     (11.67886°, 37.98642°)。
   - 帯内部の連続スキャン (0.02°–0.05°) で隠れ窓 0、A帯内部の
     failure 帯細密スキャン (0.01°) でも 0。M 領域 (10.5°, 34.5°) は
     両帯に窓を確認。
5. **有限標本括弧の精密化**: 素数格子の C 括弧 (35.291°, 35.301°) は
   真の交点 35.30165° のわずか下にあり、38917 (35.300999°) は連続的には
   M (窓幅 ~0.0005° が素数標本密度 35.8/度 を下回る)。上側括弧
   (36.939°, 36.948°) は cusp を含み、21433 で観測された単一違反 9437
   (α_p = 20.4879°) は cusp 幾何から定量再現。

追加ファイル:
```
scripts/mirror_band.js      鏡映C帯予言試験 (α_ℓ∈(35,37) の全素数 × p≤PMAX)
scripts/fringe_pairs.js     フリンジM素数の違反 (α_ℓ, α_p) 対抽出
scripts/boundary_map.js     連続拡張 F̂ (有理角近似 + BigInt W/D)
scripts/edge_probe.js       両帯端の窓構造プローブ
scripts/anchor_probe.js     family-1/family-2 窓の錨の精密化
scripts/cusp_verify.js      交点と cusp-on-curve の検証
scripts/aband_probe.js      A帯端の構造 + F̂ 検証 (8,051/0)
scripts/aband_refine.js     A帯 cusp 精密化 + 鏡映 cusp 検証
scripts/final_checks.js     A帯細密スキャン + M領域確認 + A帯端二分
scripts/f1p_check.js        F1' 低側交点 (方向修正) + 帯端近傍スキャン
outputs/out-mirror-band-30000.json
outputs/out-fringe-pairs-30000.json
outputs/out-edge-probe-4000.json
outputs/out-anchor-probe-4000.json
outputs/out-cusp-verify-4000.json
outputs/out-aband-4000.json
outputs/out-aband-refine-4000.json
outputs/out-final-checks-2500.json
outputs/out-f1p-4000.json
```

再現: `node mirror_band.js 30000` (約5分)・`node fringe_pairs.js`
(約1分)・`node edge_probe.js 4000` / `anchor_probe.js 4000` /
`cusp_verify.js 4000` / `aband_probe.js 4000` / `aband_refine.js 4000` /
`final_checks.js 2500` / `f1p_check.js 4000` (各1〜4分)。
boundary_map.js はライブラリ (node から require して使用)。