---
id: K3645
title: "定理 DT — 2トークン族 X=(a,b) の全域閉形式 (主域3ローカス構造・corner 則・過剰在庫域の (n,z,b) 還元)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [two-token closed form, Theorem DT, corner rule, overstocked (n,z,b) reduction, shift symmetry W(n,z,b)=W(n-2,z-2,b), z=0 two-token case of NO-ALL2]
relations:
- type: related
  target: K3643
  note: 単一トークン閉形式 (定理 ST)。DT の証明は B子 (b=1) の単一トークン値として ST に依存する (2トークン族 ∪ 単一族は子について閉じる)。ST・AO に次ぐ第3の閉形式データ点
- type: related
  target: K3641
  note: all-ones 閉形式 (定理 AO) との対照: AO は s=X トークン数が固定・値 1、DT はトークン数 2・値自由。DT の過剰在庫域は AO の SG 構造の k=min(⌊z/2⌋,⌊(n−1)/2⌋) 簡約と同型のシフト対称性を持つ
- type: related
  target: K3644
  note: 定理 DS との補完: d ≥ s+z−2 の安定域で DT の値は s mod 2 に一致 (数値確認 5,280 セル 0 違反)。DT は 2トークン族の遷移窓 d < s+z−2 の全構造を閉形式で解決
- type: related
  target: K3642
  note: NO-ALL2 の 2トークンケース: z=0 行で偶数 R の値は 2 を取らない (主域は純パリティ (a+b) mod 2、過剰在庫域の値 2 は n 奇数 ∧ b=(n−1)/2 で R 奇)。トークン数 ≤ 2 の族で z=0 行は完全解決
- type: related
  target: K3640
  note: 値 2 の所在 (DT-2) はすべて R 奇であり T2-ALL・BND-OD と整合。EV 法則 (偶 R で S が 0/1 を両方含まない) も 2トークン族で閉形式から直接確認可能
artifacts:
- path: research/experiments/twotoken-closedform-1445z-20261228/PROOF-DT.md
  role: proof
  note: 定理 DT の証明 (補題 R2 子の閉性・補題 O2 過剰在庫 (n,z,b,e-class) 還元・補題 F 主域特徴量還元・proof kernel・被覆・組み立て・系 DT-1..DT-5)
- path: research/experiments/twotoken-closedform-1445z-20261228/ttcheck.py
  role: verifier
  note: 検証スイート (CHECK B kernel / CHECK C 被覆 / CHECK A engine 交差 / CHECK D tamper)。主域 2,436,672 セル恒等式 0 不一致 (特徴量 4,723 種)、過剰在庫 91,184 セル 0 不一致 (870 種)、被覆プローブ 1,059,701 セル新特徴量 0
- path: research/experiments/twotoken-closedform-1445z-20261228/engine.py
  role: code
  note: 生再帰 engine H(R,X,z) (pin 447f639d のミラー)
- path: research/experiments/twotoken-closedform-1445z-20261228/law.py
  role: code
  note: 閉形式ライブラリ (STv / W / V)
- path: research/experiments/twotoken-closedform-1445z-20261228/output/output_ttcheck.txt
  role: output
  note: ALL PASS の実行記録
date: 2026-12-28
---

## 命題 (定理 DT)

残差ゲーム H(R, X, z) (engine pin 447f639d) の 2トークン族 X = (a, b)
(a ≥ b ≥ 1) について、a+b+d ≥ 1, z ≥ 0 の**すべての**セル
(a, b, d, z) := H(a+b+d, (a,b), z) が閉形式で与えられる。
e := a−b、p := e mod 2、s := a+b、t := z−2d とおく。

**主域 d ≥ 1**:

- generic (a ≥ z−d):
  d ≤ z ∧ d ≡ z (mod 2) なら e = z+1 → **2**、e > z+1 → 1 XOR p、他は p。
  d ≡ z+1 (mod 2) なら e = t → **2**、e < t → 1 XOR p、他は p。
  d > z なら常に p。
- corner (a < z−d): s < z → p。s = z → d ≡ z+1 (mod 2) なら **2**、他は p。
  s > z → generic と同一。

**過剰在庫域 d ≤ 0** (n = R ≥ 1。**値は (n, z, b) のみで決まる**):

k := min(⌊z/2⌋, ⌊(n−1)/2⌋)、n2 := n−2k、z2 := z−2k として

- n2 = 1: z2 = 0 → 1、z2 ≥ 1 → **2**
- n2 = 2: z2 = 1 → 1、他 → 0
- n2 奇 (≥3), m := (n2−1)/2: b < m → z2、b = m → **2**、b > m → 1 XOR z2
- n2 偶, m := n2/2: b < m → 1 XOR z2、b ≥ m → z2

## 根拠

- 証明: research/experiments/twotoken-closedform-1445z-20261228/PROOF-DT.md。
  2トークン族 ∪ 単一族 (定理 ST, K3643) は子について閉じ (補題 R2)、
  R 下降帰納で閉形式 = H。主域の mex 恒等式は特徴量 17 組 (d vs z、
  e vs z−4..z+2、e vs t−1..t+2、a/b vs z−d±1、s vs z−1..z+2、
  z vs s、a vs z、パリティ、小値フラグ) のみの関数 (補題 F)、
  過剰在庫域は (n, z, b, e-類別) のみの関数 (補題 O2、d 非依存)。
  proof kernel: 主域 2,436,672 セル (特徴量 4,723 種全被覆)・
  過剰在庫 91,184 セル (870 種) で恒等式 0 不一致、被覆プローブ
  1,059,701 セルで新特徴量 0 件。
- 独立確認: 生 engine と 24,050 セル一致、tamper 検出 (484 + 76 セル)。

## 系

1. **DT-1 (z=0 行)**: 主域は純パリティ (a+b) mod 2 (d 非依存)。
   過剰在庫域の値 2 はちょうど n 奇 ∧ b = (n−1)/2 (R 奇)。
   **z=0 の 2トークン偶数 R は値 2 を取らない** — NO-ALL2 (K3642) の
   2トークンケース。トークン数 ≤ 2 で z=0 行は完全解決。
2. **DT-2 (値 2 の完全特徴付け)**: 主域 3 ローカス (e=z+1 主族、
   e=t 小e族、corner s=z) と過剰在庫 2 ローカス (n2=1∧z2≥1、n2奇∧b=m)。
   すべて R 奇 (T2-ALL, K3640 整合)。
3. **DT-3**: 過剰在庫値は (n, z, b) 還元 + シフト対称性
   W(n,z,b) = W(n−2,z−2,b) (z ≥ 2, n ≥ 3)。
4. **DT-4**: d ≥ s+z−2 で値 = s mod 2 (定理 DS, K3644 の特殊ケース、
   数値確認 0 違反)。DT は遷移窓の全構造を解決。
5. **DT-5**: 主域の値は (a,b) を e、s vs z、a vs z−d のみを通して見る。

## 限界

- 主張は X = (a, b) に限る。3トークン以上への直接拡張はしない
  (子の閉性が壊れるため)。
- 単一トークン子の値は定理 ST (K3643) に依存。
- check.py / build.py は PC 到達不可のため未実行 (前例踏襲)。
- 11×11 には関与しない。verdicts は不消費。WIN/LOSS 判定は chain-owner 専権。
