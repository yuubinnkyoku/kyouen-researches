# cmax-reduction kit (K2756) — 2026-12-21 0140z

K2753 次課題4「c_max(j) 最大曲線の機構」の実質解決。PHASE-EXACT 条件式
（member (j,k,r) が ep-conditional ⟺ cos(2ru−π/4) < T_lo ∧ cos(rw−π/4) > T_hi）を
実数解析に落とし、条件付き位置集合を **WINDOW-HOLE 分解** で完全に記述し、
出生 k_birth と両側最大値 c_max・s_max を閾値交点 K_hi・K_lo′ に還元した。

## 主要結果

1. **WINDOW-HOLE 分解** [PROVED・全称]: 条件付き位置 = W_hi \ H。
   - W_hi = {r: |rw−π/4| < ε_hi}（h_hi > 0 位置、単一区間、中心は鏡映中心 (k−1)/2）
   - H = {r: |2ru−π/4| ≤ ε_lo}（h_lo ≥ 0 位置 = 「hole」）
   - ε_lo = arccos T_lo、ε_hi = arccos T_hi。位相 2ru−π/4 ∈ (−π/4, π/4+3u/2) ⊂ (−π/2, π/2) で単一交叉。
2. **中心跨ぎ** [PROVED・全称]: holeL < k/2 < holeR が常に成立（π/4±ε_lo vs ku = π/4+3u/4）。hole は鏡映中心を跨ぐため、左帯 (r < k/2) と右帯 (r > k/2) は厳密分離。
3. **DEAD-BELOW / HOLE-EMPTY** [PROVED・全称]: T_hi ≥ 1 ⟹ 条件付きゼロ（window が整数を含まない）。T_lo > 1 ⟹ 全位置で h_lo < 0（hole 空）。
4. **単調性** [PROVED・全称]: T_lo・T_hi は k について厳密減少 ⟹ ε_lo・ε_hi 非減少。
5. **BIRTH** [COMPUTED j=0..60 + 機構 PROVED]: k_birth(j) = K_hi(j) := min{k ≥ 2j+5: T_hi < 1} が 60/60 完全一致。生存側は T_lo(K_hi) > 1（margin min 8.7e-4、D/dropHi ≈ 1.70 安定）+ W_hi が有効整数を含むことで説明。
6. **CROSSING-REDUCTION** [主定理・半PROVED+大域COMPUTED]:
   K_lo′(j) := max{k: T_lo(j,k) > 1} に対し
   **c_max(j) = ⌈K_lo′/2⌉−1（j ≥ 1）・s_max(j) = ⌊K_lo′/2⌋−j（j ≥ 0）**
   - k ≤ K_lo′ 側: PROVED（window-cover 条件は mode 4 で全 j 正マージン）
   - k > K_lo′ 側: 上界 PROVED（c_max(k) ≤ ⌈k−1−holeR(k)⌉・s_max(k) ≤ ⌈holeL(k)⌉−1−j）+ 大域等値 COMPUTED（mode 3: j=0..60・k≤700 全一致、mode 5: j=20,25,30,35 全生存窓で GLOBAL-OK）
   - j=0 は c 側のみ例外（妥当性 c ≥ j+3 = 3 > 2 で不成立、s 側は成立 s_max(0)=3）
7. **CENSUS 閉形式の反例** [COMPUTED]: 旧 census 式 c_max(j) = 2j+3+⌊(j−1)/5⌋ は j=1..30 で正確だが **j=31,36,41,46,51,56,57 で反例**（実際は1小さい）。s_max(j) = j+3+round(j/5) は j=18,23,28（round タイ）で不一致。正しい生成則は K_lo′ 交点: K_lo′(j) = 4j+7+2⌊(j−1)/5⌋+e(j)、e ∈ {−1,0,1}、e=−1 の初出 j=31。漸近 K_lo′ ≈ 4.4j+O(1)。
8. **K2755 (b)-CLOSE との接続**: 家族の生涯窓 [K_hi, k_death] の小 k 端が K_hi ≈ 4.4j+5.6（出生）。LIFE-REDUCTION の k > k_off(j,2) 前提と整合し、出生帯メンバーが k < k_off(j,2) 領域の条件付きの正体。

## ファイル

- `cmax.js` — 検証器（mode 0: census再現 / 1: 出生構造 / 2: 帯縁診断 / 3: 還元検証 / 4: 出生マージン / 5: 全生存窓大域検証）
- `outputs/cmax-results.txt` — 全出力（決定性検証済み: 2回実行で byte-identical、md5 67c5daca97ae4828235a9836baf1e32f）
- `PROOF.md` — 補題構成と証明・エピステミック状態
- `MANIFEST-sha256.txt` — sha256

## 再現

```sh
node cmax.js 0
node cmax.js 1
node cmax.js 2 30 133 142
node cmax.js 2 5 26 34
node cmax.js 3 60 700
node cmax.js 4 60
node cmax.js 5 20,25,30,35
```

## エピステミック状態

- WINDOW-HOLE・中心跨ぎ・DEAD-BELOW・HOLE-EMPTY・単調性: PROVED（手証明、PROOF.md）
- BIRTH: 死側 PROVED・生側 COMPUTED（j≤60）+ 機構
- CROSSING-REDUCTION: 下界側 PROVED・上界側上界 PROVED・大域等値 COMPUTED（j≤60, k≤700 + 4j の全生存窓）
- census 修正: COMPUTED（反例は有限検証で確定、j≤60）
- Lean 形式化未実施・check.py/build.py 未実施（repo checkout なし・慣例開示）
