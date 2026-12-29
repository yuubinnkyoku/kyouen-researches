---
id: K3757
title: 参照行塔 (n,1^{j+1}) の安定化の全称定理 — 全 j≥−1 で境界 w≥n+2j+2・安定値 [n≡j (mod 2)] が R 帰納 (j 一様) で証明済み。パイルマップ階梯 (K3734..K3753) の系1・系2 を全 j に昇格し j≥16 を初めて確定。シャープネスの行経験則 (w=n+2j+1 は n≤2j+1 で既に安定) をセンサスで記録
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - line-family-reference-rows
  - unified-exception-family-law
  - stabilization
  - grundy
aliases:
  - universal tower stabilization
  - tower stable value all j
  - n+2j+2 boundary theorem
relations:
  - type: extends
    target: K3752
    note: 系1 (安定化境界 n+2j+2) と系2 (安定値 [n≡j(2)]) を j≤15 から全 j≥−1 へ昇格
  - type: extends
    target: K3750
    note: j=14 の安定化系の全称化
  - type: extends
    target: K3749
    note: 統一例外族則の generic 句の安定化部分が j に依らず成立することの証明
  - type: extends
    target: K3734
    note: 定理D の w≥n 枝 (単一パイル) と定理E の n≤w−2 枝 ((n,1)) が j=−1/j=0 インスタンスとして飽和なしの独立第二証明で再証明される
  - type: supports
    target: K3732
    note: 参照行塔の構造の安定化部分の全称的定量的裏付け
  - type: related
    target: K3753
    note: j=15 検証の安定化系は本項の特殊例になる
  - type: related
    target: K3754
    note: 例外数列 count(j) の予測とは独立 (本項は例外表に触れない)
  - type: related
    target: K3733
    note: 反対角線転写経由のライン族参照行への帰結は転写の該当 j での成立に条件付き
artifacts:
  - research/experiments/cm7-tower-stab-universal-0520z-20261229/engine.py
  - research/experiments/cm7-tower-stab-universal-0520z-20261229/indep_engine.py
  - research/experiments/cm7-tower-stab-universal-0520z-20261229/verify_stab_universal.py
  - research/experiments/cm7-tower-stab-universal-0520z-20261229/NOTES.md
  - research/experiments/cm7-tower-stab-universal-0520z-20261229/output/verify_stab_universal.txt
  - research/experiments/cm7-tower-stab-universal-0520z-20261229/MANIFEST-sha256
experiment: research/experiments/cm7-tower-stab-universal-0520z-20261229/
---

# K3757: 参照行塔の安定化の全称定理

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。量化は **全 j≥−1** (j に有限上界なし)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定理 (塔の安定化・全称)

対角座標 w=R−z, y=z で T_j(n,w,y) := H(y+w, (n,1^{j+1}), y) とおく
(j=−1 は単一パイル (n), j=0 は (n,1), j=15 は K3752 の17パイル族)。
このとき**全 j≥−1, n≥1, y≥0, w≥n+2j+2** に対し

  T_j(n,w,y) = [n≡j (mod 2)]

(安定値は n と j のパリティ一致で 1)。境界 n+2j+2 は j=−1 で n、j=0 で n+2、
j=15 で n+32 であり、出版済み全マップの安定化系と一致する。

## 証明 (R 強帰納・j に一様・飽和不要)

各パイルマップ (K3735..K3753) は閉形式の決定木を j ごとに飽和有限ケース検証
で証明しており、この手法は j を横断できない。安定化スライスのみは次の構造で
**j に一様な** R=y+w に関する強帰納が閉じる:

1. **塔状態での移動集合は j 一様** (engine の移動ループは X の distinct な
   パイル値のみを見る。X=(n,1^{j+1}) では distinct 値は常に {n,1} の部分集合):
   石除去子 (n−1,1^{j+1})@(w−1,y) [n≥2]・1パイル除去子 (n,1^j)@(w−2,y+1) [j≥0]
   (n=1 ではこの2つが同一視され子は (1^{j+1}) = T_{j−1}(1))・空局面子 () [X=(1) のみ]・
   z子 1^T_j(n,w,y−1) [y≥1]。層 X2 で j=−1..16 の 21,151 セルについて
   engine と恒等式一致 BAD=0。
2. **安定点の子はすべて安定点** (純算術): w≥n+2j+2 ⟹
   w−1 ≥ (n−1)+2j+2 (石子) かつ w−2 ≥ n+2(j−1)+2 (1パイル子)。z子は w 不変。
3. **安定点の全子の値は 1−s** (s=[n≡j(2)]): 石子は [n−1≡j(2)]=1−s、
   1パイル子は [n≡j−1(2)]=1−s、z子は 1^s=1−s (すべて R−1 なので帰納法仮定)、
   空局面子は 0 (空局面補題 H(R,(),z)=0。空子は (n)=(1) でのみ生じ s=1 なので
   0=1−s)。R≥2 の安定点は必ず子を1つ以上持つ。ゆえに値 = mex{1−s} = s。
4. **基底**: 安定点は R≥1 を満たし、R=1 の安定点は (j,n,w,y)=(−1,1,1,0) のみ。
   その値は mex{H(0,(),1)} = mex{0} = 1 = [1≡−1(2)]。空局面補題自体は R に
   関する一行の補帰納 (z=0: 選択肢なし→0, z≥1: mex{1^0}=0) で証明され、
   層 X1 で engine 検証済み。

帰納の各層が純算術・j 一様な恒等式・帰納法仮定のみなので、この帰納は
**全 j≥−1 を同時に**証明する。証明自体は j の有限窓を消費せず、下の窓は
全て照合アンカーである (K3734..K3753 の飽和証明とはこの点で構造が異なる)。

## 検証 (kit output/verify_stab_universal.txt、全 BAD=0)

| 層 | 内容 | 規模 | 結果 |
|---|---|---|---|
| X0 | engine バイト pin (sha256・git blob) | − | PASS (447f639d) |
| X1 | 空局面補題 H(R,(),z)=0 | R≤40, z≤16 | BAD=0 |
| X2 | 塔再帰恒等式 vs engine | 21,151 セル, j=−1..16 | BAD=0 |
| X3 | 帰納段の代数 (mex{1−s}=s) + 境界算術 | 両パリティ, j<40, n<40, e<12 | 違反 0 |
| X4 | 基底点 H(1,(1,),0)=1 | − | PASS |
| X5 | 安定帯の engine 直接照合 | 125,356 セル, j=−1..20, n≤14, w∈[n+2j+2,+10], y≤36 | BAD=0 |
| X6 | 深部 j 帯 (全出版マップの先) | 13,020 セル, j=21..26, n≤10 | BAD=0 |
| X7a | 独立実装 (反復・明示メモ・別コード経路) vs engine・塔 | 18,417 セル, j=−1..8 | BAD=0 |
| X7b | 独立実装 vs engine・全組成 s≤10, R≤12, z≤8 | 14,904 セル | BAD=0 |
| X8 | シャープネス・センサス w=n+2j+1 (経験) | j=0..12, n≤2j+6, y≤60 | 経験則成立 |

## 系

1. K3752 系1・系2 (「安定化境界 n+2j+2・安定値 [n≡j(2)] が j≤15 で確認」) は
   本項により j≥16 を含む全 j で**定理**に昇格。各 j の直接検証は特殊例になる。
   j=16 (18パイル・2026-12-29 05:27Z 出版マップの安定化系 w≥n+34・X5 窓に含まれ
   BAD=0 で照合済み) も特殊例。
2. K3734 定理D の w≥n 枝と定理E の n≤w−2 枝が j=−1/j=0 インスタンスとして
   飽和なしに独立再証明され、これら2枝の第二証明書を得る。
3. 反対角線転写 (K3733) が成立する j では、ライン族 (m,b,1^j) の参照行
   (k−1,1^{j+1}) の安定化が従う (j≥16 では転写の該当性に条件付き)。
4. パイルマップ階梯の残る per-j 固有の内容は例外表 (FAM/CROW/SATB/STEP0) と
   プラトー/階段帯のみ。K3754 の例外数予測 (count(16)=112 等) は本項の管轄外。

## 経験則 (X8・未証明)

一つ下の行 w=n+2j+1 は **n≤2j+1 のとき既に点別安定** (全走査 y で値=s) であり、
n≥2j+2 では証人が存在、常に n=2j+2, y=0 で反例がある (j=0..12 で確認)。
すなわち一様境界 n+2j+2 は全走査 j でシャープだが、点別境界は小 n ではるかに低い。
これは per-j マップの階段帯 (w=n+2j+1 節は Zeros/Ones(k=n−2j−2) でその定数末尾が
n≤2j+1 を覆う) と整合する。行経験則の証明には全称階段 (統一完全マップ) が必要で、
本項では経験則としてセンサス表つきで記録する。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) 塔状態での移動集合の j 一様性 (engine ソースの構造 +
X2 の 21,151 セル照合)、(b) 境界算術と mex{1−s}=s の代数 (X3)、
(c) 空局面補題と基底点 (X1/X4)、に依存し、j の有限飽和を必要としない。
X5/X6 の直接照合 (138,376 セル, j≤26) は照合アンカーであり証明の基盤ではない。
X8 は経験則 (未証明) として明確に区別する。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
