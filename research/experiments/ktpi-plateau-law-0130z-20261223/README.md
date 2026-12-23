# ktpi プラトー終端法則 0130z（高速レーン）

Session 0130z (2026-12-23T01:30Z 開始、2330z セッションの直接継続)。
K2855 の [CONJECTURE] b_n → 1/5 を条件付きで証明し、n=6 で antecedent を検証した。
K item: K2856。extends K2855 / K2675。

## 結果

1. **C=16 カットオフの発見 [COMPUTED/DOCUMENTED]**: 公刊キットの候補族
   C=16 は n ≥ 6 の dip 窓（rung k/2−3n）と +1 シフト窓（k/2−3n−1）を
   含まない。n=6 (j=1356..1418) を C=16 で掃くと勝者が m=5 窓に
   誤同定される（verdict は保守側で全 NOFAIL のまま）。
   n ≤ 5 (j ≤ 1300) の公刊結果は 3n+1 ≤ 16 で無影響。
2. **m 窓恒等式の一般化 [PROVED + 検証]**: D_m = {2m, k/2−n−2m,
   k/2−n+2m, k−2n−2m, k−2n+2m} の xspan = 2N^k·cos(4mφ)·sin(4s*φ)、
   ratio = cos(4mφ)（m ≤ ⌊s⌋、s* < 1/4）。K2675 の dip 恒等式は
   m = n、K2855 のプラトー ratio = cos(4⌊s⌋φ) は m = ⌊s⌋ のケース。
   **m < ⌊s⌋ でも成立**（初の非対角ケース検証: m=5, n=6、
   j=1356..1400 の 45 メンバーで |diff| = 0.00e+00）。
3. **シフト窓恒等式 [PROVED + 検証]**:
   S⁺_n = {2n+1, k/2−3n−1, k/2+n+1, k−4n−1, k} の
   ratio = cos((4n+1+3s*)φ)·sin((1−s*)φ)/sin(4s*φ)、
   S⁻_m の ratio = cos((4m+1−3s*)φ)·sin((1−s*)φ)/sin(4s*φ)。
   S⁺ は j=724/950/1175（公刊）+ j=1401..1412（新 C=20）で ~1e-12、
   S⁻ は j=1401..1412（C=16 勝者）で ~1e-12。
4. **プラトー終端の厳密判定式 [PROVED]**: D_n vs S⁺_n の交点方程式
   cos(4nφ)sin(4s*φ) = cos((4n+1+3s*)φ)sin((1−s*)φ) の解が b_n。
   φ → 0 で **b_n → 1/5**、より精密には
   b_n = 1/5 − (128/625)(5n+1)φ² + O(φ⁴) < 1/5（単調増加）。
   数値: b_n(φ_break) は n=3,4,5,6 全てで実測ブラケット内、
   1 次係数 0.20480039/41/43 vs 128/625（n=3/6/20）。
5. **n=6 の全構造 [COMPUTED]**（C=20 スイープ j=1356..1412）:
   - dip j=1356: ratio = cos(24φ) 15 桁一致、勝者 = D_6
     {12, k/2−18, k/2+6, k−24, k}（整数 dip 法則 n=6 で成立）
   - プラトー j=1356..1400（45 メンバー）: ratio = cos(24φ) float 厳密
   - break j=1401（s_frac = 0.200370 = 1/5 超えの最初の j）:
     勝者 = S⁺_6 {13, k/2−19, k/2+7, k−25, k}、公式一致 ~1e-12
   - b_6 ∈ (0.195944, 0.200370) は 1/5 を含む
   - 全 57 メンバー NOFAIL（C=16 63 メンバーも全 NOFAIL）

## エピステミック状態

- 恒等式（補題 A/B、minTT、交点方程式）: [PROVED]（notes/plateau-law-proof.md）
- 「終端の競合は D_n と S⁺_n のみ」: [COMPUTED] n=3..6
- b_n → 1/5: n ≥ 3 で条件付き成立（K2855 予想の格上げ）
- n=1 は対角クラスタが b_1 = √2/8 で先に下回る（K2675 一次理論と整合）、
  n=2 は移行期（対角侵入 j=493,494 + 再侵入 j=495,496）。
  n=2 の最終 break j=497 (frac 0.199429) は S⁺ 式の交点 0.1999998 より
  早い点で未説明が残る（対角クラスタとの 3 体競合。open）。

## 再現

```sh
python3 scripts/ktpi_sweep_c20.py 1356 1412 outputs/plateau-n6-c20.jsonl   # ~4.2s/j
python3 ../ktpi-sweep-extension-2330z-20261222/scripts/ktpi_sweep_hi.py 1356 1418 outputs/plateau-n6.jsonl  # C=16 run
python3 scripts/plateau_law_analysis.py outputs
```

ktpi_sweep_c20.py は ktpi_sweep_hi.py（=公刊 ktpi_sweep.py + 桁上限
600000）の C=16→C=20 一行改変。slim jsonl は sha256+桁数置換
（生値は決定的に再現可能）。j=601..1300 の slim は公刊
ktpi-sweep-extension-2330z-20261222 のものを解析入力として同梱。

## ファイル

- scripts/ktpi_sweep_c20.py — C=20 スイープ（n=6 構造用）
- scripts/plateau_law_analysis.py — 検証ドライバ（A/B/B'/C/D/E）
- outputs/plateau-n6-c16-slim.jsonl — C=16 run j=1356..1418（63、全 NOFAIL）
- outputs/plateau-n6-c20-slim.jsonl — C=20 run j=1356..1412（57、全 NOFAIL）
- outputs/plateau-law-verification.txt — 全検証出力
- outputs/sweep-601-1300 slim 4 本 — 公刊データ（解析入力、コピー）
- notes/plateau-law-proof.md — 証明メモ
