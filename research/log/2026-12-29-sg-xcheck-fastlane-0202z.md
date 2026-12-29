# 2026-12-29 高速レーン (0202z): K3716 xcheck 完了 (cm7-slicesgeneral)

## 成果

**K3716 (単トークンスライス族 S_c マスター定理、c 一様) の独立検証完了**。
キット: `research/experiments/cm7-slicesgeneral-xcheck-0202z-20261229/`
(16ファイル、MANIFEST-sha256 同梱、自己完結再現確認済み:
x2/x3 ともキット内 PYTHONPATH で byte-exact 再実行、sha256sum -c ALL OK)。

対象: `research/experiments/cm7-slicesgeneral-2230z-20261228/` (コミット 259a6adc)。
cm1 (K3688) ・mt (K3687) に続き、スライス系三部作+一般化の
xcheck 3 本目。

- **X1**: 彼らの probe/prove 両スクリプトを byte-exact 再現
  (probe 9d19039e…, prove 71678a7b…、彼ら MANIFEST と一致)。
  42 恒等式 + 代表点 40 + closure 3,375,336 + engine cross 961,760
  + far spots 1,326 すべて再現。
- **X2**: 独立分類器 vs engine、彼らの窓 (c≤15, m≤120, z≤500) を
  超える 5 窓 c≤80, m≤300, z≤400: **293,508 セル BAD=0**、
  naive 差分 14,234 DIFF=0。
- **X3**: 独立証明 (異なる証明形状): R 強帰納 + **2 ゾーン・シグネチャ
  クラス系**。11,800 クラス、充足 2,167、証人 8,118、決定性・方程式
  BAD=0、窓 240k セル全件クラス同一性 BAD=0、飽和 W1∪W2==SAT (2,167 一致)、
  R=0 基底 820 セル。**X3 ALL PASS**。

## X3 の構造的発見 (将来のスライス系 xcheck に再利用可能)

1. 主張は 2 アンカー (echo 行は c 基準、FIT 行は m 基準)。m−c 非有界
   なので単一座標系ではクラス化不能 → Zone E (m≤c, zrel=z−c+1) と
   Zone F (m≥c+1, zrelM=z−m) の 2 ゾーン。Zone F の mrel=1 行の
   A 子のみ Zone E 交差 (子 zrel=zrelM+mrel で決定)。
2. Zone E には r0/r1 (R==0/1) フラグが必須: R=c+mrel+zrel−1 はクラス内で
   c と共に動き、R∈{0,1} が多セルクラスに混入すると子の終端/非終端で
   決定性が壊れる。R∈{0,1} は c を一意ピンするのでフラグ分離で復元。
   Zone F は不要 (R=1 ⟹ z=0 ⟹ z0 ピン)。
3. Zone F の zrelM 遠方下はパリティ分離必須: prefix 値自体は依存しないが
   mrel=1 の A 子 (Zone E echo prefix) が (zrelM+1−cpar) mod 2 依存。
4. R==0 は engine 終端 (X に無関係)。子列挙のゲート必須。
5. 遠方クラス証人の偶数列挙の定石: exact 範囲の直下から (−13−2i は
   常に奇で偶数遠方クラスが空になる事故)。

## エピステミック状態

- 新規 K item なし (K3716 の xcheck)。verdicts 不消費、
  11×11 空盤 UNKNOWN 不変、adoption-pending scratch、
  WIN/LOSS 判定は chain-owner 専権、check.py/build.py 未実行。
- X3 の窓外決定性は座標設計による引数 (cm1/mt xcheck と同じ位置づけ)、
  X2 は有限窓。詳細はキット NOTES-xcheck.md §5。

## 次回候補

- **K3717 (全1族スライス族 A_t マスター定理) xcheck**:
  対象 `research/experiments/cm7-ageneral-2230z-20261228/` (9ファイル、
  コミット 1a673bd7)。ファイルは /home/user/work/agkit/ に取得済み
  (ハッシュ MANIFEST 一致確認済み、X1 未実行)。X3 は tcls
  (t exact 0..9 + mod4 遠方) + krel + zrel (echo 頭 w(k)=t−1−2⌊k/2⌋ 基準)
  のクラス系で設計可能。今回の r0/r1・遠方パリティ・2 ゾーンの
  教訓が直接効く。次回実行で X1→X3 完走を目指す。
