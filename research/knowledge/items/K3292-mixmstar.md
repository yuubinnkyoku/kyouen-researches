---
id: K3292-mixmstar
kind: theorem-package
status: proved
topics: product-code, minimum-weight, closed-form, arithmetic-optimization, parity-case-analysis, hadamard-degeneracy, weight-distribution, general-k, complete-classification
aliases: [MIXMSTAR, THM-MIXMSTAR all-parity general k>=2 closed form M* = max(A, B1, B2, B3) A = N(D-4)/D zero-negative family (one gentle step on largest dim, D>=4, D=4 gives 0) B1 = N(R-4)/R two even dims at bottom (alpha = -d, |factor| = 1) + gentle step on largest remaining R (k>=3, >=2 evens, product = N case exactly excluded as zero word) B2 = N(O-2)/O one even at bottom (factor 1) + largest odd at bottom B3 = N(O1-2)(O2-2)/(O1 O2) two largest odds at bottom (= K3291 F2) proof: positive products have 0 negatives (->A) or even count (even-bottom |factor| <= 1, odd-bottom <= (d-2)/d, rest <= 1; 2-negative max = B1/B2/B3; 4+ negatives and negative+gentle combos below existing families), unifies K3288 E1/E2/E3 and K3289 LEM-E4MIN min values and K3291 all-odd closed form, COR-HAD M* = 0 iff all dims = 4 then min = N/2 and all nonzero words except x = 1 have wt exactly N/2 (x -> x+1 in-code involution, wt(x)+wt(x+1) = N, both >= min) weight distribution {0: 1, N/2: 2^dim - 2, N: 1} explains and generalizes K3289 OBS-E4-HAD (4,4,4,4) 510 words wt 128 with 511th nonzero word x = 1 wt 256, mixcfopt 511 mixed tuples k=2..6 agreement with K3290 optimization, all4 k=2..5 weight distributions exact]
relations:
  - type: resolves-open
    target: K3291
    note: "open_questions「偶数因子を含む次元での M* 閉形式 (α = 0 因子・|α| = d の −1 因子・積 = N の除外 rep が絡む)」を THM-MIXMSTAR で解決。全奇は B3 (+A) の特例に帰着し K3291 と完全整合。"
  - type: resolves-open
    target: K3290
    note: "open_questions の偶数因子込み側の min 値閉形式を解決 (センサス側は別 open として残る)。THM-GENMIN の最適化が全パリティで閉形式に落ちる。"
  - type: depends_on
    target: K3290
    note: "THM-GENMIN (min = (N−M*)/2・最適化 characterization) を基盤に使用。mixcfopt 511 タプルで閉形式 vs 最適化の完全一致を機械検証。"
  - type: depends_on
    target: K3291
    note: "全奇閉形式 (THM-ODD-MSTAR) は本項目の B3+A 特例。因子単調性の証明戦略を継承・偶数次元の |因子| = 1 (α = −d) と α = 0 を含むように拡張。"
  - type: related
    target: K3289
    note: "OBS-E4-HAD ((4,4,4,4) 510 語 wt 128) を COR-HAD で完全説明 (M* = 0 ⟺ 全次元 4・残る 1 非ゼロ語は x = 1・wt 256)。LEM-E4MIN の min 値は THM-MIXMSTAR の算術特例。"
  - type: related
    target: K3288
    note: "LEM-E3MIN の E1/E2/E3 min 公式が THM-MIXMSTAR で算術に帰着することを mixcfopt・enumspot で機械整合。"
artifacts:
  - research/experiments/mixmstar-2145z-20261225/README.md
  - research/experiments/mixmstar-2145z-20261225/scripts/verify_mixmstar.py
  - research/experiments/mixmstar-2145z-20261225/outputs/verify_mixmstar.json
  - research/experiments/mixmstar-2145z-20261225/outputs/verify_mixmstar.log
open_questions: "偶数因子込みでの min 語センサス (語 ↔ rep 全単射の喪失・カーネル軌道の重複計数・B1/B2/B3 のタプル重複) は未着手。min 語の Aut 作用への接続 (K3235/K3288 の min-slice recovery がどの族レジームでどう変わるか・特に D=C 全奇レジームと全 4 レジーム) は未着手。族間 tie の構造 (A = B2 等の同値条件の陽な特徴付け) は未整理。"
date: 2026-12-25
session: 2026-12-25 2145z fastlane
---

# MIXMSTAR: 積符号最小重量の完全閉形式と全 4 退化（K3292）

Π_{i=1..k} E_{d_i} (E_d = 偶数重量符号) の最小重量を
**任意の次元パリティ・任意の k ≥ 2** で閉形式で与える。
K3290 (最適化 characterization) → K3291 (全奇閉形式) の
流れの完結編であり、K3288/K3289 の min 値公式をすべて
一つの算術式に統一する。さらに全次元 4 の H 型退化
(K3289 OBS-E4-HAD) を完全に特徴付けする。

## THM-MIXMSTAR (全称証明)

**主張**: M* = max(A, B1, B2, B3)・min(ΠE_{d_i}) = (N−M*)/2。

- **A** = N(D−4)/D (D = max d_i・D ≥ 4): 負因子 0 個の族。
  各因子 α_i ≤ d_i・積 < N なら少なくとも 1 因子が低下し、
  低下因子は (d−4t)/d ≤ (d−4)/d (1−4/d は d の増加関数)。
  よって最大は「最大次元を 1 段だけ下げる」。D = 4 では
  α = 0 (d ≡ 0 mod 4) で A = 0。
- **B1** = N(R−4)/R (偶数次元 ≥ 2 個・k ≥ 3): 偶数 2 軸を
  最下段 α = −d に落とす (|因子| = 1)。「偶数 2 つ最下段 +
  残り天頂」は積 = N (ゼロ語の rep) でちょうど除外される
  ため、残りの最大次元 R の 1 段低下が必須。
- **B2** = N(O−2)/O (偶数 ≥ 1・奇数 ≥ 1・O = 最大奇数):
  偶数 1 つ最下段 (因子 1) + 最大奇数最下段 (因子
  (O−2)/O < 1) で積 < N。
- **B3** = N(O_1−2)(O_2−2)/(O_1O_2) (奇数 ≥ 2): 最大 2 つの
  奇数を最下段に落とす (K3291 F2)。

**証明**: 正の積 < N を持つタプルの負因子は 0 個 (→ A) か
偶数個。偶数個の場合: 偶数次元の最下段は |α|/d = 1・
それ以外の負因子は |α|/d ≤ (d−2)/d < 1・非負因子は ≤ 1。
2 負因子の積の最大は B1 (両方偶数最下段 + 残り低下) /
B2 (偶数最下段 + 奇数最下段) / B3 (奇数 2 つ最下段) の
いずれか。4 個以上の負因子・「負 2 個 + 緩やかな低下」は
既存の族に (1 未満の因子を追加で掛ける) ので厳密に下回る。
∎

**帰着**: 全奇次元では B1/B2 が消え A + B3 = K3291
THM-ODD-MSTAR に一致。K3288 E1/E2/E3 の min 公式・
K3289 LEM-E4MIN の min 値はすべてこの式の特例。

## COR-HAD (全 4 退化の完全特徴付け)

**主張**: M* = 0 ⟺ 全次元 = 4。(奇数次元があれば
B2/B3 > 0・次数 ≥ 5 があれば A > 0。全 4 では A_4 =
{4, 0, −4} で正の積は N (= ゼロ語) のみ。)
このとき min = N/2 であり、さらに **非ゼロ語は x = 1
(wt = N) を除き全て wt = N/2 ちょうど**:
x ↦ x+1 は 1 ∈ 符号 (1_4 を 1 軸に載せる) ゆえ符号内の
対合で wt(x) + wt(x+1) = N・x ∉ {0,1} なら x+1 も
非ゼロ非 1 なので両方 ≥ min = N/2 ⟹ 両方 = N/2。
重量分布は {0: 1, N/2: 2^dim − 2, N: 1}。

K3289 OBS-E4-HAD ((4,4,4,4) の 510 語が全て wt 128) を
完全に説明する: 511 個の非ゼロ語のうち 510 個が wt 128 =
N/2・残る 1 個は x = 1 (wt 256)。k = 2..5 の全 4 符号で
重量分布を直接検証済み (all4 チェック)。

## 機械検証 (mixmstar-2145z-20261225)

verify_mixmstar.py (stdlib のみ・決定的) 4 チェック:
- mixcfopt: 511 混合パリティタプル (k=2..6・次元 3..12) で
  閉形式が K3290 の有限最適化と完全一致。
- all4: (4,4), (4,4,4), (4,4,4,4), (4,4,4,4,4) の全語列挙で
  重量分布 {0: 1, N/2: 2^dim−2, N: 1} が完全一致
  ((4,4,4,4): {0: 1, 128: 510, 256: 1})。
- enumspot: 14 混合案例 265,106 語の全語列挙で min が
  閉形式と完全一致 (達成族ラベル A/B1/B2/B3 付き)。
- obsreg3: (4,4,4,4) の M* = 0・min = 128 を導出。
ALL PASS・決定性 (別 cwd 再実行・log byte-identical・1.1s)。

## エピステミックな位置づけ

- THM-MIXMSTAR / COR-HAD は**全称証明**。検証器は独立検証
  (最適化一致 511・列挙一致 26.5 万語・全 4 分布 4 案例)。
- 偶数因子込みの min 語**センサス** (カーネル軌道の重複
  計数) と min 語の Aut 接続は open として分離。
