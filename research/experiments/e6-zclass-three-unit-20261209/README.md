# E6: 補題A'（ℓ=3単位）と95分岐全scooped台帳（K1996/K1997）

第22セッション（高速レーン）。K1994のスコープ外だった ℓ=3 単位と
pq偶数の2単位を決定する**補題A'**（K1996で証明）を実装に組み込み、
95候補分岐を**すべてscooped**にして全クラス台帳を更新した。
e5キット（K1995）の完全上位互換で、e5の分類をtypeE5として完全再現する。

- 正本の数学的内容（補題A'・系D'/E'・DEAD実現不能性、証明つき）:
  `research/knowledge/items/K1996-zclass-three-unit-lemma-proved.md`
- 計算結果台帳: `research/knowledge/items/K1997-e6-95-branch-scooped-ledger.md`

## 補題A'（ℓ=3単位、3^k ‖ C、k ≥ 1、3 ∤ pq）

任意の分岐上の点で a + b = 2k（a = v₃(s⁺)、b = v₃(s⁻)）ちょうど、
3 | r かつ 3 | g（j = v₃(g) ≥ 1）常に。よって:

- **j = 0 のz類は実現不能（DEAD）**: 3 ∤ g の点は存在しない。
- k = 1: (a, b) = (1, 1) で常にneutral。
- k ≥ 2: neutral ⟺ j ≥ k。非neutral ⟺ a ≠ b で j = min(a, b) ∈ [1, k−1]、
  ブロック側の付値は j ちょうど、被覆側は 2k − j ちょうど。
- **dichotomy（補題Aと同一の判定式）**: σ = +1 ⟺ z ≡ +3pq (mod 3^{2k−2j})。
  列挙の段階で v₃(g) ∈ [1, k−1] のz類は v₃(z) = 1 ちょうどとなり
  Z = z/3 が Z² ≡ p²q² (mod 3^{2k−2j}) ⟹ Z ≡ ±pq なので
  **dichotomy失敗クラスは存在しない**（K1996 (vi)）。
- 3単位は非neutralなら常にhard（w² ≡ −1 (mod 3) は不可解、softなし）。
- **pq偶数の2単位はvacuous**: gcd(C, pq) = 1 ⟹ 2 | pq なら 2 ∤ C。

## 主結果（K1997）

1. **scooped 95/95**（e5は20/95）。unscooped分岐は0。
2. **全クラス再分類**: 117,170類（bound照合95/95、countPP照合19,721件）のうち
   **DEAD 37,974類**（v₃(g) = 0、実現不能）、**MIXED 44,254類**、
   boundLive = 79,196。dichotomy 0失敗。
3. **e5完全再現**: typeE5計数・bound・canonicalKnown がe5.log S9と95/95一致。
   e5-MIXED 42,832類 = kept 28,960 + lostToDead 13,872、
   newFromThree 15,294（e5-OPEN からのMIXED確定）。
   e5-scooped 20分岐はe6型と完全一致（DEAD 0）20/20。
4. **neither軌道上界の更新（系D'、全95分岐）**:
   neg(17305348,12046613) 18144→4788、pos(301729,60817) 14688→6180、
   pos(2026009,53353) 7344→3586、pos(577,145) 6732→1728、
   pos(89,17) 208→36、neg(2137,1220) 144→18 ほか。
   **MIXED = 0 の分岐は0個**（構造的閉包の新規なし。
   e4 threshold PASS 9分岐は独立ルートのまま）。
5. **hard-neither類**: pos(121138,35369) 6/6、pos(1465,2) 36/36、
   pos(8875105,825266) 36/36、neg(3809,3137)/neg(949,493) 2/22。

## 実験構成（scripts/e6_zclass_three_unit.js）

e5スクリプト（sha256ピン cf6e7e5a…）をprovenanceスクリプト
（make_e6.py、23+個のexact-matchパッチ）で相対生成。
e5からの差分:

- S2: 単位スコープに補題A'を統合（奇単位は常にscoped、2単位はpq奇数時のみ、
  pq偶数2単位はbadで検出）。前提検査 v₃(aL) ≥ 2・k ≥ 2 で = 2。
- classSigma: ℓ=3単位で j = v₃(g) により 'N'（j ≥ k）/ 'D'（j = 0、DEAD）/
  '+1'/'−1'（j ∈ [1, k−1]、判定式は補題Aと同一）を返す。
- classType: 'D' を含む類はDEAD。全単位scopedなので 'U' は残らない。
- typeE5/classTypeE5: e5の元分類（ℓ=3単位のsigを'U'、scooped = !has3）を
  再現し、S9でe5.log S9と照合。
- verifyPoint: 補題A'の点レベル検査（3|r・付値和 = 2k・k=1 で (1,1)）と
  ℓ=3単位の被覆深さ 2k−j・ブロック側 j が**ちょうど**であることの検査。
- S9: e5完全再現・e5-MIXED分解（kept/lostToDead/newFromThree）・
  e5-scooped 20分岐の型完全一致を機械検証。

セクション構成はe5と同一（S0ピン→S1分岐表→S2スコープ→S3センサス→
S4全クラス→S5-S7補題検証→S8目標台帳→S9サマリ）。

決定論的（Date・乱数不使用、BigInt全面、ソート順固定）。
2回実行byte-identical確認済み（run1 == run2、sha256同一）。

## 実行方法

```
node scripts/e6_zclass_three_unit.js        # output/run1/e6.log
node scripts/e6_zclass_three_unit.js        # output/run2/e6.log
```

依存: e3キット（../e3-neither-patterns-20261209/）・e4キット
（../e4-global-neither-threshold-20261209/）・e5キット
（../e5-zclass-pattern-20261209/）が相対位置にあること
（S0ピン検証で検出）。実行時間約4秒。

## エピステミック状態

- 11×11空盤の大域neither自由性はUNKNOWNのまま（本キットは95候補分岐の
  上界精密化・補題A'の機械検証が成果。verdicts不消費）。
- 全95分岐で #neither軌道 ≤ #MIXED が成立。MIXED類の実現判定
  （形式類群・主性判定、ε'巨大）は長期レーン。
