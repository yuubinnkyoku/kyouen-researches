# e2-span111-branch-orbits-20261209

K1945の実験キット: span-111分岐 neg(52,29)（225w²−754r²=6561）の軌道解明・T6/T7一般補題・E2(m≤500,001)厳密化。

## 背景

K1944で全212クラスが平方比分岐p²:q²の一般化Pellに乗ることが確立した。本キットは最多メンバー（span 111, 117307, 148939）を持つ分岐 neg(52,29) の軌道構造を解明し、K1944未解決②「第4メンバーの予言・検証」に答える。

## ファイル

- `scripts/e2_span111_orbits.js` — 連分数による基本単元計算（u²−169650v²=1 → u=836977699, v=2032062）・自己同型作用 (w,r)→(uw+754vr, 225vw+ur) による軌道歩行（12符号シード×±ε^k, k≤6）・K1944再構成（disc平方→d2積分→BigInt D=0・除外線）・companion交差検査・軌道分類。実行: `node scripts/e2_span111_orbits.js`
- `scripts/e2_span111_verify.js` — 独立検証スタック（V1幾何共円: (0,0),(1,d1),(2,d2),(3,r) の円方程式による検査。D=共円行列式と導出が独立・V2分岐Pell・V3 disc平方・V4 companion閉包・V5センサス補題 |w|≤2span, |r|≤span と span≤500000 完全リスト出力）。実行: `node scripts/e2_span111_verify.js output/e2_span111_orbits.log`（要 output/e2_w_census_1m.log は K1944 実験ディレクトリ）
- `scripts/e2_span111_t6.js` — T6（s=2(w²+1)|p²−q²|/(pq)・disc=s²自動平方・k=4c/(pq)積分・M:N比）を420センサス点+rフリップ軌道24点で検証。実行: `node scripts/e2_span111_t6.js`（要 output/e2_branch_table_1m.log, output/e2_w_census_1m.log）
- `scripts/e2_span111_t7.js` — T7（d2積分 ⟺ (r−3w)|s(w) ∧ (r−3w+s/(r−3w))偶、±同時）を420点+軌道16/16+rフリップ16/16で検証。実行: `node scripts/e2_span111_t7.js`
- `output/e2_span111_orbits.log` — 軌道解析全出力（4解空間軌道・204点行・96新点）
- `output/e2_span111_verify.log` — V1〜V5 ALL PASS・span≤500000完全リスト
- `output/e2_span111_t6.log` — T6 ALL PASS（420+24点）
- `output/e2_span111_t7.log` — T7 ALL PASS（420点+16/16+16/16）

## 主結果

1. **T6（全称）**: 平方比分岐(p,q)上で s=2(w²+1)|p²−q²|/(pq)、disc=s² が自動成立。点存在条件はd2積分性のみ。
2. **T7（全称）**: d2積分 ⟺ (r−3w)|s(w) ∧ parity。±両符号同時。rフリップダイコトミーの正体。
3. **T8**: 基本単位 ε=836977699+2032062√169650。既知3メンバーは2軌道（O₁=orbit(99,−54): span 111 / O₂=orbit(91889,50196): span 117307, 148939 はε隣接）。分岐は最低2つの無限点列。
4. **第4メンバー（K1944未解決②解決）**: O₁次点 (w,r)=(123355809,67385304) → span **157,478,043**（点 (157478043,34122234,67385304) + companion）。以降24新span・96新点（最大~3.28×10⁷⁸）まで全検証。
5. **T9（全称）**: |w|≤2·span, |r|≤span 補題により W=10⁶,R=2×10⁶ センサスは span≤500,000 で完全 → **E2(m≤500,001)厳密**（8.3倍拡張・追加計算不要）。60000<span≤500000の25ブレークポイント確定。

## 注意

- 分岐が「ちょうど2軌道」は非主張（|w|>10⁶最小代表の追加軌道は未解決）。
- rフリップ側全滅はT7判定式で16/16再現するが、軌道ごとに片側のみが可除性を満たすことの一般証明は未解決。
- check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。
