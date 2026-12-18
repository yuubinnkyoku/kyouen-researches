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