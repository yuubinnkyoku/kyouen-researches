# 2026-12-20 0705z fast lane s11 (task 7): 一般 k 座標-原子同一性 GEN-K-ATOMID [PROVED] (K2701)

claim: 2026-12-20-0705z-general-k-atomid-claim (OPEN → CLOSED、stake commit
791e9b16)。0630z セッションの第 7 task。K2700 (S10-CERTIFY) の
第 (1) 段を一般 k に一般化。
kit (general-k-atomid-0705z-20261220)・K2701 として反映。

## やったこと

1. **一般 k 座標-原子同一性の代数導出**: rung r の複素座標
   x_r + iH_r = z̄^{k+r} z^{k−r} = N^{k−r} z̄^{2r} (z̄z = N)。
   共役性より x_r = −N^{k−r} Im(z^{2r})、H_r = N^{k−r} Re(z^{2r})。
   4 符号選択で u/v とも {±f_{2r}, ±g_{2r}}、rung 0 は ±N^k
   ⟹ 4k+2 点の u/v 座標 multiset = 2k+1 原子の符号付き
   2(2k+1) 個 (各 1 回)。**全称証明 (A,B ∈ ℤ 任意)**。
2. **機械検証** (atomid-general.js): k=1..9 × 10 spot
   (縮退 B=0, A=B, (1,1) 含む) の 90 BigInt multiset 突合、
   allOK true・失敗 0。k=6 は K2700 の各窓 4 spot 検証と
   独立に再確認。決定性 2 回 byte 一致 (timestamp 除く)。
3. **系 (有限形式宇宙)**: box5 値は常に σa_i − σ′a_j
   (support≤2・係数 {0,±1,±2}) ⟹ **s = 2k−2 任意の
   formscan/certify パイプラインの達成側前提が全称成立**。
   原子は (A,B) 次数 2k の同次式なので t = B/A パラメータ化で
   形式値比較は多項式問題に帰着。
4. **s 対応表**: k=5 (s=8, K2694 R12-UNIV)、k=6 (s=10,
   K2697-K2700)、k=7 (s=12, 未開拓・次の certify レーン候補)。

## 構造的な発見メモ

- K2700 の s=10 導出は B^{2K}(1+t²)^{K−r}(t−i)^{2r} 表記だったが、
  一般 k では N^{k−r} z̄^{2r} 表記のほうが本質 (t パラメータ化は
  窓解析の段階で導入すればよい)。
- 縮退 spot (B=0, A=B) でも multiset 恒等性は成立 (代数導出は
  (A,B) に条件なし、(0,0) のみ除外)。機械検証で確認。
- u multiset と v multiset が**同一**になるのは 4 符号選択の
  対称性によるもので、これが box5 = max(us, vs) の両腕を
  同一の有限形式宇宙に落とす。

## 限界

- 順序不変性・flip 解析・below 分類は s ごとに別途実施が必要
  (本補題は達成側前提のみ)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 次回レジューム候補

1. **s=12 (k=7) certify レーン**: 本補題を達成側前提として、
   15 原子・30 点の formscan (形式宇宙 ≤ 4·15² = 900、正規化で
   半減見込み) → 窓定義 (cot(π/24), cot(π/25)) 側の box_q0 QG pin
   確認 (K2685 の一般化) → order scan (C(30,2) = 435 ペア) →
   certify。s=10 の 4 段階 (prescan → formscan → achieve → certify)
   を縮小版で再現できるか。
2. **s=8 ep− 側**: K2694 は ep+ のみ。ep− (窓 (cot(π/16),
   cot(π/17)) 側) の rank 公式が未開拓。
3. **窓の拡張 (s=10)**: φ < π/21 側の窓。box_q0 の QG pin 変化要確認。
