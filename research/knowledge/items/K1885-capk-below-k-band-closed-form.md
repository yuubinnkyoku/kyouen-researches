---
id: K1885
title: cap−k 計数の b < k 帯閉形式（K1884 の残件を解決）— 帯内では W = H(e−1) − A − B0 + Ov・A はクリーンな積公式 max(0,2δ−⌈C/2⌉)·max(0,2δ−⌊C/2⌋)（A > 0 ⟺ C ≤ 4δ−2）・B0 は K-line 単独違反の floor-sum（B0 > 0 ⟺ r ≥ 1 or (r=0 ∧ 3|K′)）・Ov はコーナー A∩B0 で Ov > 0 ⟺ C ≤ 4δ−2b−5（帯内では δ ≥ 2b+6 と同値・場合分け不要の p-区間解析で証明）・これにより (b,m,k) グリッド全セルの計数が閉形式で完結・独立機械検証 10800 セル + 93150 スポット 0 不一致
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, row-profile, sum2, necessary-conditions, lattice-point-count, double-constraint-band, quasi-polynomial, floor-sum, corner-overlap]
aliases: [below-k band closed form, W partition identity, D-cap product formula, K-line floor sum, corner overlap sliver]
relations:
- type: depends_on
  target: K1874
  note: cap−k プロファイル完全パラメトライゼーション。本項目の W の (p,w) 標準化はこの feasible 集合の座標変換
- type: depends_on
  target: K1877
  note: 線形側境界簡約 A(k,f)/B(k,e)・H(C) = ⌊(C²+6C+12)/12⌋。本項目は H を部品として使い b < k 帯の W を閉形式化
- type: depends_on
  target: K1884
  note: マスター恒等式 N = A(k,f) − W と b ≥ k 帯の W = H(e−1)。本項目は K1884 が明示的に残した「b < k では W = H(e−1) に崩壊しない（sharpness 479 反例）」域を閉形式で埋める
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_capk_belowk_band.py
  role: code
  note: 独立機械検証器。閉形式 W vs 出版済み W_count（(p,q) パラメトライゼーション・別導出）全帯内セル照合・master identity vs brute (i)–(iv)・Ov 閉形式 sum vs 二重ループ・正値性閾値の同値性を検査（V1–V4・overall PASS）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_capk_belowk_band.json
  role: verifier
  note: 検証結果（overall PASS・V1: 10800 セル (b≤20,k≤30) + 93150 スポット (k≤60) 0 不一致・V2: 1274 セル master identity vs brute 0 不一致・V3: 10800 セル Ov 閉形式 vs brute 0 不一致・V4: 正値性閾値 A/B0/Ov 全セルで同値）
- path: research/log/2026-12-08-dimcirc-round33-capk-belowk-band-closed-form.md
  role: log
  note: 発見経緯（分割の発見・A 積公式の導出・Ov スリバーの p-区間解析・(2,7,18) addable scan 陰性の記録）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における cap−k プロファイル
  空間（K1874）の計数の完全決定の完結編。K1884 はマスター恒等式
  N = A(k,f) − W と b ≥ k 帯の W = H(e−1) を証明したが、b < k 帯
  （二重拘束が本当に同時に効く域・sharpness 479 反例で W = H 崩壊が
  失敗する域）を閉形式なしに残していた。本項目は帯内の W を
  H・A・B0・Ov の4部品に分割し、各部品の閉形式と正値性閾値を与え、
  (b,m,k) グリッドの全セルが差分閉形式で即値評価可能になったことを
  確立する。必要条件プロファイル空間の代数的性質であり、witness の
  存在には言及しない。小セル探索の打ち切り設計・プロファイル空間の
  大きさの即値評価に使用できる。
---

## 命題（b < k 帯の W 閉形式と分割恒等式）

K1884 の設定を引き継ぐ。線形側 feasible 計数は
N(b,m,k) = A(k,f) − W(k,b,e)（全セル・K1884 マスター恒等式）、
f = b+2+k−m・e = m−3b+3k。W は (p,q) 座標で
W = #{(p,q) ∈ ℤ²≥0: 3p+q ≤ 2k+1, 2p+q ≥ f, 3p+2q ≥ 4k+3−e}。

### 座標標準化（K1884 の q′ 変換の再利用）

w := q′ = 2k+1−3p−q（Sum2 slack）とおくと q ≥ 0 ⟺ 3p+w ≤ 2k+1 であり、

**W = #{(p,w) ∈ ℤ²≥0: 3p+2w ≤ C, p+w ≤ D, 3p+w ≤ K}**、

C := e−1・D := 2k+1−f = C−2δ・K := 2k+1・δ := k−b。
b ≥ k（δ ≤ 0）では D ≥ C かつ K-制約が不活性で W = H(C)（K1884 回復）。
**b < k 帯（δ ≥ 1）では D < C であり両 cap が効く**。帯内（m ≥ 2）では
C = m+3δ−1 ≥ 3δ+1 が常に成り立つ（これが以下の全ての場合分けを消す）。

### 分割恒等式（帯内 b < k・全セル）

三角形 H(C) = #{(p,w) ≥ 0: 3p+2w ≤ C} を D-cap 違反（p+w ≥ D+1）と
K-line 違反（3p+w ≥ K′ := K+1 = 2k+2）で分割すると

**W = H(C) − A − B0 + Ov**

（A: D-cap 違反数・B0: K-line 違反数（D-cap なし）・Ov = A∩B0: 両違反の
コーナー・B = B0 − Ov が D-cap 内 K-line 違反数）。各部品：

1. **A（積公式・帯内で厳密）**:
   **A = max(0, 2δ−⌈C/2⌉)·max(0, 2δ−⌊C/2⌋)**。
   導出: u = p+w で数えると帯内では D+1 > C/3 が常に成り立つため
   各 u の寄与は C−2u+1 で、初項 4δ−C−1・末項 C+1−2⌊C/2⌋・項数
   2δ−⌈C/2⌉ の等差級数になる。**A > 0 ⟺ C ≤ 4δ−2**。
2. **B0（floor-sum・一般に厳密）**:
   r := C−K′ として **C < K′ なら B0 = 0**、そうでなければ
   **B0 = Σ_{s=0}^{r} (⌊(K′+s)/3⌋ − ⌊(2K′+2s−C+2)/3⌋ + 1)**。
   導出: s := 3p+w−K′（K-line slack）でパラメトライズすると
   3p+2w ≤ C ⟺ p ≥ (2K′+2s−C)/3・w ≥ 0 ⟺ p ≤ (K′+s)/3 で
   各 s の p-区間は [⌈(2K′+2s−C)/3⌉, ⌊(K′+s)/3⌋]。s > r では
   3p+2w ≥ K′+s > C により区間が空、s ≤ r では各区間非空
   （項はすべて ≥ 0）。**B0 > 0 ⟺ r ≥ 1 or (r = 0 ∧ 3|K′)**。
   ψ 関数（Σ⌊j/3⌋ の周期 3 準多項式）と恒等式
   σ(α) = ⌊α/3⌋+⌊(α+2)/3⌋+⌊(α+4)/3⌋ = α+1 により周期 3 の
   二次準多項式に展開可能。
3. **Ov（コーナー・スリバー内のみ非零）**:
   **Ov > 0 ⟺ C ≤ 4δ−2b−5**（必要十分）。帯内ではこれは
   δ ≥ 2b+6 と同値（C ≥ 3δ+1 と C ≤ 4δ−2b−5 の合わせ技で自動従属）。
   証明（場合分け不要の p-区間解析）: Ov 点の p は
   K-line 側から p ≥ ⌈(2K′−C)/3⌉、D-cap 側から p ≤ 4δ−2−C
   （w ≥ D+1−p を 3p+2w ≤ C に代入）に拘束され、この区間内では
   2 つの w 下界のうち大きい方が ⌊(C−3p)/2⌋ 以下になることが
   各々の区間端と同値になる。よって Ov > 0 ⟺ 区間非空 ⟺
   (2K′−C)/3 ≤ 4δ−2−C ⟺ C ≤ 4δ−2b−5。非零のときは
   **Ov = Σ_{p=⌈(2K′−C)/3⌉}^{4δ−2−C} (⌊(C−3p)/2⌋ − max(K′−3p, C−2δ+1−p) + 1)**
   （項数 ≤ δ−2b−5・スリバー幅は帯内 m 方向に δ−2b−5 セル）。
   帯内では w の D-cap 下界は常に正（≥ 2C−6δ+3 ≥ 5）なので
   w ≥ 0 の max は不要。

### 帰結

1. **全グリッド閉形式評価の完結**: b ≥ k 帯・A-region・B-regionは
   K1877/K1884 のとおり。b < k 帯内では
   **N = A(k,f) − H(C) + A + B0 − Ov**。すべての部品が閉形式
   （H は K1877 の ⌊(C²+6C+12)/12⌋）なので、(b,m,k) グリッドの
   任意のセルが O(1) で評価できる。cap−k プロファイル計数理論は
   これで代数的に完結した。
2. **sharpness 479 反例の解剖**: K1884 の反例セルは Ov > 0 の
   スリバー内にある。W = H 崩壊の失敗は「A と B0 の重なり」が
   帯の深部（δ ≥ 2b+6 かつ C が帯内最小域）でのみ起こる現象だと
   特定された。A 単独・B0 単独の違反は W = H − A − B0 に
   修正を入れるだけだが、コーナーで二重計上を Ov で戻す必要がある。
3. **帯の構造の読み**: b < k 帯で W < H(C) になる（= N が
   A(k,f) − H(C) より大きくなる）のは A > 0 または B0 > 0 の
   セル。A > 0 は帯の m 小さい端（C ≤ 4δ−2）、B0 > 0 は
   r = C−2k−2 ≥ 1 すなわち m ≥ 2k+3b+3−... の帯の m 大きい端。
   両端でのみ補正が効き、帯の中央では W = H(C) のまま
   （b < k でも崩壊するセルが大半）。

## 検証

独立検証器 `verify_capk_belowk_band.py`（V1–V4・overall PASS）:

- **V1**: 閉形式 W vs 出版済み W_count（K1884 検証器・(p,q) 座標の
  別導出）を帯内 b < k 全セル（b ≤ 20・k ≤ 30・10800 セル）と
  k ≤ 60 スポット（93150 セル）で照合・0 不一致。
- **V2**: master identity N = A(k,f) − W（閉形式 W 使用）vs
  brute-force（必要条件 (i)–(iv) 直接列挙・K1884 検証器）を
  k ≤ 14 帯内全セル（1274 セル）で照合・0 不一致。
- **V3**: Ov の閉形式 sum vs 二重ループ素朴計数を 10800 セルで
  照合・0 不一致。
- **V4**: 正値性閾値 A > 0 ⟺ C ≤ 4δ−2・B0 > 0 ⟺ (r ≥ 1 or
  (r = 0 ∧ 3|K′))・Ov > 0 ⟺ C ≤ 4δ−2b−5 を 10800 セル全てで
  同値確認。

## エピステミック状態

- 本項目は K1874/K1877/K1884 前提の純代数系・必要条件空間のみ
  （witness の存在には言及しない）。11×11 空盤・19 roots は全時点
  UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- **round33 addendum**: B0 の完全準多項式展開を実施・検証済み。
  ψ(n) := Σ_{j=0}^{n}⌊j/3⌋ の閉形式 ψ(3t+j) = 3t(t−1)/2+(j+1)t
  （j ∈ {0,1,2}・ψ(−1) = 0）と σ(α) = α+1 恒等式により
  B0 = ψ(K′+r) − ψ(K′−1) − S2 + (r+1)・
  S2 = 3q(q−1) + q(α+1) + 2qρ + (ρα+ρ(ρ−1)−R)/3
  （r+1 = 3q+ρ・α = 2K′−C+2・R(ρ, α mod 3) は 3×3 定数表
  ρ=0: 0 / ρ=1: a / ρ=2: {0:2, 1:1, 2:3}）。検証 V5:
  (C,K′) ∈ [0,300)×[0,200) の 60000 セルで floor-sum と 0 不一致。
  これにより N は Ov スリバー外の全グリッドで純粋な準多項式の差。
  Ov の スリバー内 per-cell 準多項式は残課題（スリバーは薄く
  sum 形式で十分に閉形式・優先度低）。
