# K1434 宣言: NC_t^hyp の一般t閉形式 + q=8 t=7,8,9 全数検証 (2026-11-29)

高速レーン (AG(2,q) 有限幾何 bookkeeping・11×11 verdict 不消費)。HEAD pin `b9e1543e26500656d2e310ded8bd664baa027833` (K1433 kit + addendum 完了直後)。

## 事前登録

1. **[CONDITIONAL 一般偶数q, 6≤t≤q+1]** NC_t^hyp(q) = q³(q−1)²/2·C(q+1, t−1) + q³(q²−1)/2·C(q−1, t−1)。
   条件は K1433 §7 と同一 (全hyperoval正則・hyperoval内conic一意・包含一意)。導出は Bézout (2 conic の交点 ≤ 4):
   t-set S={n}∪S', |S'|=t−1≥5 が conic C' 上なら |C∩C'|≥5>4 ⟹ C'=C ⟹ n∈C で矛盾。n∈ℓ∞ (k=q) の class はアフィンt-setなしで全tで寄与0。
2. **[EXHAUSTIVE q=8, t=6,7,8,9]** 出版済みcensus (`out/hyperovals.txt`, 32,704行, sha 5079a533…) から各hyperovalのnucleusを独立再特定 (5点conic適合・残4点検証) し、
   nucleus型t-set を全列挙・global多重度検証 (multiplicity全数1)・conic型t-set (Σ_k N_k·C(k,t)) との非交を機械検証。
   予測値: t=6: 1,919,232 / t=7: 1,166,592 / t=8: 467,712 / t=9: 112,896。
   conic型対照: t=6: 1,279,488 / t=7: 499,968 / t=8: 483,840 / t=9: 12,544 (= 12,544·C(9,t) 類の和)。
3. **[EXHAUSTIVE q=4 対照, 全t]** 表現多重度6が全tで再現し、項の和/6 が集合数に一致することの確認 (q=4では一意性不成立の再確認)。
4. **t=6 の較正**: 本実験の独立再計数が K1433/K1421/K1429 出版値 1,919,232 に一致すること。
5. **主張しないこと**: AG(2,8) の全 t-cap 総数 (t≥7) は本itemでは列挙しない (NC_t^hyp は hyperoval包含集合のみの計数)。
   中間層ゼロの一般偶数q化には触れない。q≥16 への適用は K1433 §7 と同様に主張しない。
6. 実装: pure Python (GF(8) 表から構築・K1433 src/common.hpp とは独立)。入力は出版census byteのみ。fail-close。
7. 出力: `out/nc_t_census.json` + stdout。決定的 (計時行なし)。
8. kit: research/experiments/ag2q-nc-t-general-t-census-20261129/。
9. 11×11: 直接の関係なし・bookkeepingのみ。標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費。
10. 実行前にこの宣言を main に出版する (publish-then-execute)。

## 備考

- 2 conic の交点 ≤ 4 (Bézout・非退化conicは既約) は既知の一般事実で、K1433 §3 で t=6 に使用済み。本itemはこれを t−1≥5 に拡張適用するだけの構造的帰結であり、新規の重い探索は含まない。
- 予測値は宣言時に固定する。実行結果が予測と異なった場合は反例として記録する (fail-close)。
