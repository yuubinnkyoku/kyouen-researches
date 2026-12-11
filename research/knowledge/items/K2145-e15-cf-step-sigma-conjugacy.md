---
id: K2145
title: "e15 CFステップ写像 τ の σ 共役: σ(P,Q)=(P,(D−P²)/Q) は領域条件 0≤s−P<(D−P²)/Q（reduced 状態で自動成立）のもとで τ を τ⁻¹ に共役する (τστσ=id)。判定歩行 census の完全一致 λ 重複は σ-共役軌道対であり偶然ではない"
kind: proposition
status: proved
topics: [geometry, verification, algebra]
aliases: [e15-cf-step-conjugacy]
relations:
  - {type: extends, target: K2039, note: e15 判定機の歩行周期構造に初めて代数的説明を与える。wave-6 判定歩行 census で観測された完全一致 λ 重複（w6g 32 記録 λ 中 7 組・w6j 18 周期中 4 組）が σ-共役軌道対であることを定理が予言し、σ-像目撃検証 (V2) が連続重複対 #8↔#9（両 family）で直接確認。あわせて w6g main census の #29「29th distinct lambda」・#34「NEW distinct」が誤記（それぞれ #15・#16 と完全一致）であることを erratum として訂正}
  - {type: depends_on, target: K2038, note: ステップ写像 τ と reduced 状態の定義は pinned e15_block_flat.js / e17_main_resume.js (e15WalkCycleMatch) の実装定義を前提。branch key からの D 導出は published e11 の式 (P=pq, C=p∓q, aL=9P±2C², D=aL·P) を前提}
  - {type: supports, target: K2039, note: census λ 統計の解釈を強化: 重複 λ は帯域偶然でなく構造的（Galois 対称性の歩行へのピン留め）。σ-自己共役軌道は重複を作らないため distinct λ 計数の読み方が確定。応用上の未解決（本 item では主張しない）: 共役周期対の判定カテゴリ (catMain/catFlip) 対応による判定費用半減の可能性}
artifacts:
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/README.md, role: experiment-doc, note: 定理・2 行の代数証明・reduced 条件からの領域条件導出・観測（in-flight census・provenance 注意書きつき）・V0-V4・エピステミック状態}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/scripts/conjugacy_verify.js, role: verifier, note: 依存なし BigInt のみ。V0: D 導出+整除監査 / V1: 583/583 entry state で τστσ=id / V2: σ-像目撃表 / V3: 境界反証 / V4: 小 D 完全周期 census。E15_CONJUGACY_BAD=0・exit 0}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/output/conjugacy_verify.log, role: data, note: 全検証実行ログ}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/output/conjugacy_verify.json, role: data, note: 検証結果の機械可読出力}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-S7.txt, role: data, note: w6g 周期 #7 entry state 集合（ckpt backup 差分から抽出・σ-目撃検証の入力）}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-S8.txt, role: data, note: w6g 周期 #8 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-S9.txt, role: data, note: w6g 周期 #9 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-S10.txt, role: data, note: w6g 周期 #10 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-S7.txt, role: data, note: w6j 周期 #7 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-S8.txt, role: data, note: w6j 周期 #8 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-S9.txt, role: data, note: w6j 周期 #9 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-S10.txt, role: data, note: w6j 周期 #10 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/MANIFEST.md, role: manifest, note: 全 12 成果物の sha256 ピン}
date: 2026-12-11
---

# e15 CFステップ写像の σ 共役（2026-12-11）

## 主張

e15 判定歩行（pinned `e15_block_flat.js` / `e17_main_resume.js` の
`e15WalkCycleMatch`）は、非平方 D・s = isqrt(D) に対し状態 (P,Q)（Q | D−P²）を

```
a = (Q>0) ? floor((P+s)/Q) : -floor((P+s)/(-Q))-1
tau(P,Q) = (aQ-P, (D-(aQ-P)^2)/Q)
```

で進める。1 周期 = reduced entry state の τ-軌道全体、長さが λ。

**定理（σ 共役）**。σ(P,Q) := (P, (D−P²)/Q) は involution であり、
領域条件 `0 <= s-P < (D-P^2)/Q` を満たす状態（特に reduced 状態、すなわち
歩行周期上の全状態）で **τστσ = id**、すなわち σ は τ を τ⁻¹ に共役する。

*代数証明*（2 行）: σ(x)=(P,Q̄)（Q·Q̄ = D−P²）とおくと
τ(σ(x)) の P 成分は aQ̄−P（a = floor((P+s)/Q̄)）、σ(τσ(x)) = (P', Q̄) に戻り、
τ(σ(τσ(x))) の a'' = a + floor((s−P)/Q̄) なので a''=a ⟺ floor((s−P)/Q̄)=0
⟺ 0 ≤ s−P < Q̄。Q 成分は (D−P²)/Q̄ = Q。∎

reduced 条件（Galois の純周期判定: √D−P < Q < √D+P）は領域条件を含意する
（Q < √D+P ⟹ Q̄ = (√D−P)(√D+P)/Q > √D−P ≥ s−P）。

**系**: σ は τ-軌道を同周期の τ-軌道へ写す（向き反転）。よって判定歩行
census の完全一致 λ 重複は共役軌道対であり偶然ではなく、σ-自己共役
（ambiguous）軌道は重複を作らない。連分数の回文対称性 (Galois symmetry)
の e15 歩行へのピン留めである。

## 検証（conjugacy_verify.js、依存なし・BigInt のみ、E15_CONJUGACY_BAD=0）

- **V0**: 4 branch key からの D 導出（published e11 式）と抽出 583 entry
  state の整除監査 → ALL OK。
- **V1**: τστσ = id を 583/583 entry state（w6g 333 + w6j 250）で検証、
  領域条件も 583/583 で成立。
- **V2**: σ-像目撃表。連続重複対 #8↔#9（両 family）のみ σ-像ヒット非零
  （w6j 6+6、w6g 1+1）、非重複ベースライン対はすべて 0。連続重複周期対が
  σ-共役軌道であることの直接目撃。
- **V3**: 境界反証。w6g の D で領域外の妥当状態 (s−600)/4367343789900
  （Q̄=347 < s−P=600）を構成し τστσ ≠ id を確認（領域条件の必要性を機械確認）。
- **V4**: 小 D 完全周期 census（D = 2026, 5035, 12345, 104729）。全 cycle
  state（52+100+216+700）を τ-軌道分割（14+4+4+2 軌道）: σ は全 cycle state
  を cycle state に写し、周期不一致 0。σ-自己共役軌道も存在（2/4/4/2）。

## 観測と erratum（in-flight census、provenance に注意）

2026-12-11 の判定歩行 census（w6g = neg(1338397,1020548)、w6j =
neg(2992580,1533781)、w6h = pos(8875105,825266)、w6k = neg(17305348,12046613)）で:

- w6g: 34 周期中 32 記録済み λ のうち 7 組の完全一致対（25 distinct）:
  (6,14), (8,9), (10,31), (11,33), (12,32), (15,29), (16,34)。
- w6j（e18 measure 完結 18 周期）: 4 対（14 distinct）: (8,9), (10,13),
  (11,15), (12,14)。52/52 regime の #10..#15 はちょうど {A,B,C,A,C,B}。
- w6h（完結 8 周期）・w6k（3 周期）: 重複なし。

**erratum**: w6g main census の #29「29th distinct lambda」は誤り（#15 の
1,107,253,972 と完全一致）、#34「NEW distinct」も誤り（#16 の
1,107,263,642 と完全一致）。監査表が権威。

λ 値そのものは各歩行レーンの出版物（census・W 行）に属する。本 item は
定理と系を出版し、観測は動機付けに留める。周期 #7..#10 の entry state 集合
（data/）のみ σ-目撃検証の入力として抽出した（決定論的鎖・byte-pair 検証済み。
周期の完全帰属は歩行完了後の census 出版で独立に再現可能）。

## エピステミック状態

- 定理は全称（領域条件つき・代数証明は実験 README 内 2 行・V1/V3 で機械確認）。
  系は σ の軌道間全単射性から従う（V4 で有限全称確認）。
- **verdicts 不消費・WIN/LOSS は chain owner 専限・11×11 空盤は UNKNOWN のまま**。
- 応用上の未解決（本 item では主張しない）: 共役周期対の判定カテゴリ
  （catMain/catFlip）対応による判定費用半減の可能性。要個別検証。
