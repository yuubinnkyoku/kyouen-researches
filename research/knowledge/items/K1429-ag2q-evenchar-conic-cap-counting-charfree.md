---
id: K1429
title: "AG(2,q) 円錐pencil cap計数の偶数q拡張・標数自由化 (定理A: N_0=q^3(q-1)^2/2, N_1=q^2(q^2-1), N_2=q^3(q^2-1)/2 が全素数冪で成立・N_1正規形X^2+dXZ+eYZ+fZ^2は非退化⟺e≠0, N_2正規形XY+dXZ+eYZ+fZ^2は非退化⟺f≠de / 定理B: K1428 L1-L3+T1/T2が全素数冪q≥3へ、K1428開放問題を肯定的解決 / q=4,8: cap census・多重度一様性 m=9/2/1・49/6/1 全数 / q=8 6-cap全数4,158,336三分岐: conic 1,279,488+hyperoval 1,919,232+中間0+完全PG 6-arc 959,616全AG-maximal / q=16 円錐census N=[460800,65280,522240])"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- Theorem A (char-free, all prime powers q>=3): N_0=q^3(q-1)^2/2, N_1=q^2(q^2-1), N_2=q^3(q^2-1)/2, sum q^5-q^2; normal-form proofs N_1: nonsingular iff e!=0, N_2: nonsingular iff f!=de (machine-checked all (d,e,f) at q=4,8,16)
- Theorem B: K1428 L1/L2/L3 (m_3=(q-1)^2, m_4=q-2, 5-cap unique conic) and T1/T2 (#3/#4/#5-caps closed forms, NC_t=0 for t<=5) hold for ALL prime powers q>=3; K1428 open problem (even q) resolved affirmatively
- [EXHAUSTIVE q=4]: cap census [1,16,120,480,840,288,48]; PG(2,4) hyperovals 168 (classical); all 48 6-caps hyperoval-contained, NC_6(4)=48
- [EXHAUSTIVE q=8]: cap census sizes 0..10 matches published K1421 per_k in every cell; multiplicities m=49/6/1 uniform over all 37,632/404,544/2,145,024 caps of size 3/4/5
- [EXHAUSTIVE q=8 6-cap trichotomy]: all 4,158,336 6-caps split into conic-contained 1,279,488 (=conic(6)), hyperoval-contained non-conic 1,919,232, intermediate (extends to 7..9 but not 10) exactly 0, complete PG 6-arcs 959,616 (all AG-maximal, matches K1421 AG max 6-cap count); no-gap three-layer structure
- witnesses (q=8, id=y*8+x, GF(8)=GF(2)[t]/(t^3+t+1) mod 0xB): [6,9,10,34,35,46],[11,32,48,53,59,62],[22,29,31,37,55,60],[16,29,33,43,58,61],[9,37,47,50,58,62] - complete PG 6-arcs in no conic and no hyperoval
- [HEURISTIC]: non-conic 6-cap sample (seed 42, n=10000) max PG-arc extension size binary {6:3341, 10:6659}, no intermediate (rigorously confirmed by the exhaustive trichotomy)
- q=16 conic census N=[460800,65280,522240] (=q^5-q^2=1,048,320); cap census out of fast-lane scope
- open: general even q for the zero intermediate layer; closed form for NC_6(q) (q=8: 2,878,848); theoretical derivation of complete 6-arc count 959,616 = 2,878,848 - 1,919,232
relations:
- type: extends
  target: K1428
  note: L1-L3/T1/T2 の奇数q限定を全素数冪へ解除し、開放問題「偶数qでどこまで生きるか」に完全回答 (すべて生きる)。
- type: related
  target: K1421
  note: q=8 cap census (0..10) が K1421 出版 per_k と全セル一致。完全PG 6-arc 959,616 が K1421 の AG 最大6-cap 計数と集合として一致。
- type: depends_on
  target: K1422
  note: N_i の記号・conic(t) 定義・perT 較正を継承。定理A は K1422/K1428 の奇数q N_i を標数自由化。
- type: related
  target: K1423
  note: 円錐アフィン類型別個数の統一枠を偶数qへ拡張。
artifacts:
- path: research/experiments/ag2q-evenchar-conic-cap-counting-charfree-20261129/PROOF.md
  role: proof
  note: 定理A/B 証明方針・正規形機械検査・三分岐・witness・バグ開示5件・開放問題
- path: research/experiments/ag2q-evenchar-conic-cap-counting-charfree-20261129/out/summary.json
  role: data
  note: 事前登録値との全照合 28 checks PASS
- path: research/experiments/ag2q-evenchar-conic-cap-counting-charfree-20261129/out/classify6_q8.json
  role: data
  note: q=8 6-cap 全数三分岐 + witness 5件の検証結果
- path: research/experiments/ag2q-evenchar-conic-cap-counting-charfree-20261129/out/verify_k1429.json
  role: data
  note: Python 独立検証器 V1..V5 (桁ごとGF・零点数q+1+二重直線排除・DFSなし直接計数)
- path: research/experiments/ag2q-evenchar-conic-cap-counting-charfree-20261129/kit/fresh_run.sh
  role: source
  note: 再現スクリプト (約90秒・byte再現性検証済み)
---

## 概要

K1428 の開放問題「偶数qでは Segre の q-arc⊂conic が成り立たないため、円錐pencil機構
L1-L3/T1/T2 のどこまでが生き残るか」に対し、**すべて生きる**という肯定的完全回答を与えた。

- **定理A [標数自由・全素数冪 q≥3]**: N_0 = q³(q−1)²/2、N_1 = q²(q²−1)、N_2 = q³(q²−1)/2。
  証明は正規形ごとの勾配計算で、偶標数でもそのまま動く: N_1 正規形 X²+dXZ+eYZ+fZ² は
  e≠0 のときちょうど非退化 (e=0 なら接点 (0:1:0) が特異点、または二重直線)、
  N_2 正規形 XY+dXZ+eYZ+fZ² は f≠de のときちょうど非退化 (f=de なら (e:d:1) が特異点)。
  全 (d,e,f) を q=4,8,16 で機械検査。
- **定理B**: L1/L2/L3 は純線形代数ゆえ標数自由、T1/T2 は L3 の一意性経由で標数自由。
  偶数qでは Segre の q-arc⊂conic (t≥q) は偽 (hyperoval) だが、t≤5 の cap 計数は無傷。
- **偶数qの新しい構造 [EXHAUSTIVE q=4,8]**: 6-cap が「conic ⊂ hyperoval ⊃ 完全6-arc」の
  3層に**隙間なく**分かれ、中間層 (7..9-arc 拡張可能・hyperoval 不可) は q=8 全数で
  ちょうど0。完全6-arc 層は全数 AG-maximal で K1421 の AG 最大6-cap 計数と一致。
- 開放問題: 中間層ゼロの一般偶数q化、NC_6(q) 閉形式、完全6-arc 計数の理論化。
  11×11 系は全時点 UNKNOWN・verdict 不消費 (有限幾何 bookkeeping のみ)。
