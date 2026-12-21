# e2-split-flip-20261209

E2分岐の s± 因数分解定理族（T1〜T5）・neither-side分類・flip特徴付け（Prop F）の機械検証キット。
s11高速レーン 2026-12-09 第18セッション。K1975 / K1976 / K1977 の正本は `research/knowledge/items/`。

## 定理（紙証明つき、本キットが機械検証）

記号: 原始分岐 M:N = p²:q²（gcd(p,q)=1）、C = |p−q| [pos] / p+q [neg]、
ラベル形分岐方程式 aL·w² − bL·r² = cL:
pos: aL = 9pq+2C², bL = pq, cL = −2C² / neg: aL = 9pq−2C², bL = pq, cL = +2C²。
s± := r±3w（main判定は C|s+、flip判定は C|s−、K1974統一判定）。

- **T1（精確因数分解）**: 分岐上の全整数点で pq·(r²−9w²) = σ·2C²·(w²+1)
  （σ = +1 pos / −1 neg）。つまり (r+3w)(r−3w) = σ·2C²(w²+1)/(pq) が整数。
  導出は分岐方程式の一行変形（pq·r² = aL·w² − cL に代入）。
- **T2（奇素数冪被覆）**: C の各奇素数冪 ℓ^k は s+ か s− のどちらかを完全に割る
  （v_ℓ(s+s−) = 2k + v_ℓ(w²+1) ≥ 2k、gcd(ℓ,pq)=1）。系: C が奇素数冪なら neither 不可能。
- **T3（2部）**: v₂(s+s−) = 1 + 2t + v₂(w²+1) − v₂(pq) が精確（2^t‖C）。
  8∤pq なら 2^t も片側を被覆する。
- **T4（neither構造障害）**: neither ⟺ C の被覆単位（素因数ごと）が両側に分割、
  または 8|pq。C=1 なら全点 both、C 奇素数冪 / C=2^t (8∤pq) なら neither 不可能。
  110分岐中8分岐が理論上不可能（neg(1,1), neg(5,4), neg(52,29), neg(436,293),
  pos(2,1), pos(25,2), pos(257,34), pos(16690,593)）、102分岐が原理可能。
- **T5（対角性・軌道不変性）**: ラベル作用 w' = u·w + bL·v·r, r' = aL·v·w + u·r
  （u² − aL·bL·v² = 1）に対し s±' = λ±·s± + σ·2C²·v·w、λ± = u±3pqv、
  λ+·λ− = 1+σ·2pqC²v² ≡ 1 (mod C)（単元）。よって mod C で s±' ≡ λ±·s±、
  main/flip/both/neither の validity class と ℓ 進被覆パターンは軌道不変
  （K1946のUNIFORM観察の説明。neg分岐は点を持つ限り aL = 9pq−2(p+q)² > 0
  （p/q ∈ (1/2,2)）が自動成立、全49 neg分岐で確認、T5は110分岐すべてに適用可）。
- **Prop F（flip特徴付け）**: main有効点の flip 有効 ⟺ C|6w ⟺ C₀|w、
  C₀ = ∏_{ℓ^k‖C} ℓ^{max(k−v_ℓ(6),0)}。Q = {C₀|w ∧ C₀|r} は作用の整数線形性で
  軌道閉包 ⟹ quartet/family 軌道は永久 both 有効。

## 主な機械結果（run1/run2 共通、15396 assertions、TOTAL_BAD=0）

1. **T1〜T3**: census 668行すべてで精確恒等式・奇素数冪被覆（1192件）・2部付値が厳密成立。
2. **Prop F**: 668行すべてで flip ⟺ C|6w ⟺ C₀|w（flip有効行 228）。
3. **ダイコトミー再確認**: 全有効19 / 全無効89 / 混合2（neg(5,4) 36/76, pos(37,1) 8/12）。
   19分岐すべてで全census点が C₀|w ∧ C₀|r（gcd表つき、τ/Pell(10) 対応はK1976）。
4. **T5**: K1946掃引19分岐の census点+ゴースト種122軌道を ±6步ウォーク（1586点検査）、
   validity 軌道定数・対角合同 s± ≡ λ±^k·s±₀ (mod C) 厳密。
5. **ゴースト軌道**: 6ゴースト軌道（neg(52,29)×2, neg(277,145), pos(25,2), pos(409,13), neg(5,4)）
   はすべて flip-only（T2予測どおり、neither なし）。完全掃引6分岐の窓内に neither 0。
6. **【発見】pos(89,17) の neither 点**: (±55,±219) の4点。C = 72 = 2³·3² の分割被覆
   （8|s+ = 384, 9|s− = 54 および鏡映向き 8|s−, 9|s+）。両向きの分割が実現。
   軌道は neither 定数（±6步、対角合同厳密）。w=55 は classes mod 1513 [55,123,1390,1458]
   の最小類。census 4点（both）と合わせ in-box 8点。K1974次課題「一般分岐での
   neither-side点の存在」に肯定的に解答（初の実例、T4機構の直接的実現）。
7. **census独立再導出**: 二次合同類（Tonelli-Shanks+Hensel+2進+CRT）による
   box内全列挙を110/110分岐で実行（スキップ0。pos(2,1)/neg(5,4) はunitウォーク、
   neg(1,1) は約数対、他107分岐は類法）。main有効点集合がK1947 censusと
   110分岐すべてで集合一致（完全に独立な方法によるcensus完全性の再確認）。
   flip-only 集合 = census main-only 行の flip。in-box 総計: main-only 220,
   flip-only 220, both 116, neither 4（560点）。

## 実行方法

```sh
node scripts/e2_split_flip.js            # stdout に結果
node scripts/e2_split_flip.js --write run1.log   # output/ に書き出し
```

決定論的（Date/乱数なし、MR底・探索順固定、BigIntのみ）。2回実行 byte-identical。

## ファイル

- `scripts/e2_split_flip.js`: 検証器（S0-S11 + S10b）
- `scripts/branches_110.txt`: K1947 110分岐表（sha256 e9935149…、repo正本と同一）
- `scripts/e2_w_census_span16m.log`: K1947 census 668行（sha256 ef6249ba…、正本と同一）
- `scripts/sweep_branches.log`: K1946 orbit掃引ログ19分岐（sha256 60fd1601…）
- `output/run1.log`, `output/run2.log`: 検証ログ（byte-identical）

## エピステミック状態

- T1〜T5・Prop F は紙証明つき全称命題。機械検証（15396 assertions）は補強。
- pos(89,17) neither 4点は box内有限列挙による発見（computed）。全 neither 分岐の
  分類（他101原理可能分岐に box内 neither があるか）は未解決の有限問題。
- census完全性の独立再導入は「box内で census = main有効点集合」の再確認であり、
  box外（|w| > W ∨ |r| > R）は対象外。
- check.py/build.py 未実行（repo checkout なし・パソコン到達不可・慣例開示）。
