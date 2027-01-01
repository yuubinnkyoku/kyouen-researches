# circle-cross-difference-energy-xcheck-20270102 (K8480 third-party xcheck)

K8480「同一真円上の二集合の非零平行移動交差数と加法エネルギー」
（キット circle-cross-difference-energy-20270102、commit bb90ebc4）
の third-party xcheck。高速レーン 2027-01-01（2030z セッション、
第3成果物）。

## 検証内容（2層・ともにPASS）

1. **出版検証器の独立再実行**: check.py を新環境でそのまま実行
   （決定論的・seed固定）→ exit 0・出力が出版 output.txt と
   **行完全一致**（4円の部分集合対131,392件・完全シェル712個・
   seed乱択交差2,848件・全assert成立・~2.2秒）。
2. **窓外独立再実装（本xcheckの新規要素）**: proof.md の公式
   （H₂=C(k,2)−m・H₁=|A||B|−t−2H₂・E=|A||B|+t(t−1)+2H₂・
   重複位置集合 {x+z−2c}）を出版check.pyと異なるコード構造で
   再実装し、**出版検証器のパラメータ窓の外**（q∈{4,6,7,9}・
   u,v mod q・N∈{50,125,200,325,400}・固定マスク部分集合対・
   大半径円 x²+y²=1105）で711ケース検証 → 全assert成立
   （scripts/independent_formula_check.py・~0.3秒）。

## 限界（正直な記録）

- 証明（proof.md）の数学的内容の査読は本xcheckの範囲外。
  機械検証は公式の有限ケース成立の確認であり、証明の正しさの
  証明ではない（キット自身の表明と同じ立場）。
- 出版check.pyの網羅領域（4円の全部分集合対・q≤5の完全シェル）
  の再列挙はしていない（再実行で同一出力を確認済み）。
  窓外711ケースが独立追加カバレッジ。

## 再現手順

```sh
python3 <published>/check.py                # 出版output.txtと行一致
python3 scripts/independent_formula_check.py  # 窓外711ケース・exit 0
```
