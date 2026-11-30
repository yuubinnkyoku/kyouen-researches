---
id: K1440
title: "regular hyperoval × secant chart の max_u(t) 閉形式: max_u(t) = q+2−2^⌈log₂ t⌉ [PROVEN C1]・u(S)=q+2−|T+T| 還元 [PROVEN T1]・F₂^h 最小 sumset = 2^⌈log₂ t⌉ [PROVEN T2]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称 T1] PG(2,q) (q 偶数) の regular hyperoval (conic ∪ nucleus) を正規形 H = {(t²,t,1)} ∪ {(1,0,0),(0,1,0)}、チャート ℓ∞ = {z=0} (secant, hinf=2) で取るとき、S ⊆ H∖ℓ∞ (|S|=t) はパラメータ集合 T ⊆ GF(q) と 1:1 で、u(S) = q+2 − |T+T| (GF(q) の加法 = F₂^h)。"
- "[PROVEN・全称 T2] min{|T+T| : T ⊆ F₂^h, |T|=t} = 2^⌈log₂ t⌉ (1 ≤ t ≤ 2^h)。下界は Kneser の定理の次元帰納法、上界は構成 T = A ∪ (x+B) (A は 2^k 次元部分空間、B ⊆ A、x ∉ A)。文献新規性は主張しない (古典的・folklore の可能性)。"
- "[PROVEN・全称 C1] regular × secant chart で max_u(t) = q+2 − 2^⌈log₂ t⌉ (1 ≤ t ≤ q)。系 C2: u(S) > hinf=2 が可能 ⟺ t ≤ q/2 (K1439 T6 の hinf=2 側を max レベルで回収)。系 C3: t₀=q/2 での max_u = q/2+2 (q=16 で 10 — K1439 witness は t₀ での最大値)。",
- "[EXHAUSTIVE] q=4,8,16 secant 全部分集合 (15/255/65,535)、q=32 secant t ≤ 7 (C(32,7)=3,365,856)、T1 還元は全非空部分集合で 0 不一致、T2 は h=2,3,4 全列挙 + h=5 t ≤ 8。外部バッテリ: external chart・monomial σ=8・Lunelli-Sce の max_u 表。LS secant は t=7,8 で 6 (regular は 10) → 閉形式は hyperoval 依存。"
relations:
- type: extends
  target: K1439
  note: 残務「t ≤ t₀ での max_u(t) の一般式」の regular × secant chart 場合を閉鎖。C2/C3 は T6/T7 (hinf=2) を max レベルで精密化。
- type: related
  target: K1437
  note: T2 (u=|H∩ℓ∞| 補題) の hinf=2 secant 設定を同じ正規形で使用。T1 の還元は K1437 T2 の幾何的前提と同じ secant 分割構造に基づく。
- type: related
  target: K1438
  note: C3 は K1438 T5 (hinf=0 側シャープネス) の secant 側対応で、t₀ での最大値 q/2+2 を与える。
- type: related
  target: K1441
  note: 残務 (a′) external chart (hinf=0) の一般式を K1441 が一部前進させる (平行四辺形構造 L1・予想 B/D)。K1440 の外部バッテリ (external・monomial8・LS の表) は K1441 kit の較正入力。
artifacts:
- path: research/experiments/ag2q-regular-secant-maxu-closed-form-20261130/PROOF.md
  role: proof
  note: T1/T2/C1 証明・帰結 C2〜C4・限界・開発バグ開示
- path: research/experiments/ag2q-regular-secant-maxu-closed-form-20261130/probe_k1440.js
  role: probe
  note: 決定的・乱数不使用。全列挙・パラメータ機械逆写像・還元検査・sumset 探索
- path: research/experiments/ag2q-regular-secant-maxu-closed-form-20261130/verify_k1440.py
  role: verifier
  note: 独立実装 (桁ごと多項式環 GF・別ジオメトリ)・36 checks ALL_OK
- path: research/experiments/ag2q-regular-secant-maxu-closed-form-20261130/out/probe_k1440.json
  role: data
  note: 公式出力・2 走 byte 一致 (sha256 6a694ca3…)
- path: research/experiments/ag2q-regular-secant-maxu-closed-form-20261130/MANIFEST.md
  role: manifest
  note: 全 7 ファイルの sha256 表
- path: research/experiments/ag2q-regular-secant-maxu-closed-form-20261130/fresh_run.sh
  role: reproduce
  note: FRESH-RUN OK・約 17 秒で probe+verifier+決定性双対を全再現
scope: C1 は regular (conic ∪ nucleus) × secant chart (hinf=2) に限る。external chart (hinf=0) は K1441 で一部前進 (t=4 の全称特徴づけ L1・2t−3 則の予想 B・h 奇偶の予想 D) するが一般式は未解決。非正則 hyperoval への拡張は未解決 (LS secant は t=7,8 で 6 < 10 で閉形式が偽、LS external は t=4 で 14 vs regular 12)。q=32 secant は t ≤ 7 のみ全列挙 (t ≥ 8 は C1 の全称証明が担保)。T2 の等号達成集合の分類は未実施。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
evidence: 宣言 ffe84fa9 (HEAD pin 0e4b4a41・事前登録表・事前実行の開示つき) → kit b9f384378 (8 file fetch-back byte-exact) → 完了log + 本 item。probe 2 走 byte 一致・verifier 2 走 byte 一致・独立 verifier 36/36 ALL_OK・K1439 出版 8 パート max_u 表の較正完全一致・宣言の事前登録表と実測の偏差ゼロ。
---

# K1440: regular secant chart の max_u(t) 閉形式

## 主張

1. **T1 [PROVEN・全称]**: u(S) = q+2 − |T+T|。正規形 (t²,t,1) で 2 点
   (a²,a),(b²,b) の secant 方向は 1/(a+b) (char 2 で a²+b²=(a+b)²) であり、
   s ↦ 1/s は GF(q)* の置換なので決定方向数 = |(T+T)∖{0}| = |T+T|−1。
2. **T2 [PROVEN・全称]**: F₂^h で min|T+T| = 2^⌈log₂ t⌉。
   下界: Kneser 帰納法 (U=T+T が全空間 / Stab 自明なら 2t−1 ≥ f(t) /
   Stab 非自明なら商群で再帰、|T̄|=1 のとき T は単一 coset に含まれ
   帰納法が直接適用)。上界: 構成 T = A ∪ (x+B)。
3. **C1 [PROVEN・全称]**: **max_u(t) = q+2 − 2^⌈log₂ t⌉**。
   実測: q=4: 5,4,2,2 / q=8: 9,8,6,6,2,2,2,2 /
   q=16: 17,16,14,14,10,10,10,10,2…,2 / q=32 (t≤7): 33,32,30,30,26,26,26。
4. **C2**: u(S) > 2 可能 ⟺ t ≤ q/2。t ≥ q/2+1 では全 S が u=2
   (K1439 T6 hinf=2 側の max レベル回収)。
5. **C3**: t₀ = q/2 で max_u = q/2+2。q=16 の 10 は K1439 witness の値。

## 有限検証 [EXHAUSTIVE]

- T1: q=4/8/16 の全非空部分集合 15/255/65,535 で幾何 native u(S) と
  q+2−|T+T| が 0 不一致。q=32 は t ≤ 7 の最大 witness で確認。
- C1: q=4,8,16 全列挙・q=32 t ≤ 7 全組合せ。全セル一致。
- T2: h=2,3,4 全列挙 (0 ∈ T 正規化, h=4 で 32,768 集合)、h=5 t ≤ 8。
  構成は F₂^4/F₂^5 の全 t で達成。
- 較正: K1439 出版 probe (1a644a7d…) の 8 パート max_u 表を完全再現。
- 独立 verifier 36 checks ALL_OK (別 GF 実装・別ジオメトリ実装)。

## 新規観察 (有限)

- LS secant: t=7,8 で 6 (regular/monomial8 は 10) → **閉形式は hyperoval 依存**、
  max_u 表は (hyperoval, chart) の同値不変量。
- monomial σ=8: regular と両チャート全表一致 (projective 同値と整合)。
- external chart: q=16 regular は t ≥ 3 で min(q+1,2(t₀+1−t))、q=4/8 は
  異なるパターン (t=4: 6/12, t₀+1 で u=0)。一般式は未解決。
- external chart では t = t₀+1 で u=0 (全方向決定) が達成されうる
  (q=4 t=4, q=8 t=6, q=16 t=10)。

## 残務

- external chart (hinf=0) の一般式: K1441 が t=4 を L1 で全称特徴づけし、
  平行四辺形自由則 2t−3 (予想 B) と h 奇偶 (予想 D) を予想化。
  残る一般証明は K1441 参照。
- 非正則 hyperoval (LS・Subiacco・Adelaide) の secant chart 一般式
  (LS は t=7,8 で 6: universal 上界 q+2−t (t 偶) との差の理論化)。
- T2 の等号達成集合の分類。
- max_u 表の (hyperoval, chart) 分類不変量としての体系的利用
  (K1441 の LS external line 多軌道観察を含む)。
