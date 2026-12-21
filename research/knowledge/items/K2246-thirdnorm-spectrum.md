---
id: K2246
title: "第3最小ノルム定理（全 d≥2・完全証明）: 零和 2d 点相異整数集合の Σt² スペクトルは 1番目 min=d(d+1)(2d+1)/3（witness {±1,…,±d} のみ・K2244）→ 2番目 min+2d（witness A,B の2組・K2245）→ 3番目 μ₃ = d=2: min+4d+2（witness C のみ）・d=3: min+4d（鏡像2組）・d≥4: min+4d−4（鏡像2組・witness は A∖{−(d−1),−2}∪{−d,−1} と鏡像）で、min+2d と μ₃ の間に達成可能値はなく各値の witness 数も確定。証明 = pred(A) の完全特徴づけ（有効対はちょうど P1=(−(d+1),−2)・P2=(−(d−1),−2)・P3=(−(d−1),d)・P4=(−(d+1),d) の4種・各1 witness・ノルム {min+4d, min+4d−4, min+6d, min+6d+4}）+ 正準交換チェーン論法（K2244 終端分析 + K2245 pred(minset)={A,B,C}）。エラッタ（0800z amend）: 第5push 本文の pred(A) 第4ノルム「min+6d+2」は誤記で正しくは min+6d+4（出版ログ thirdnorm_check.log は最初から正しく d=4: 88 = min+6d+4 を記録）。機械検証 W1–W4+W2x（d=2..12・ALL PASS・0800z キット）。ゲームデータ整合: G₃(0,40)（K2241）と G₄(0,72)（K2243）の禁止集合が第3最小 witness 2組と一致"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0735z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, stabilization-length]
aliases:
- third minimal norm theorem (fully proved for all d>=2): the norm spectrum of zero-sum 2d-point sets starts min, min+2d, then mu_3 with no gaps in between; d=2 gives min+4d+2 with the unique witness C; d=3 gives min+4d; d>=4 gives min+4d-4, each with exactly two mirror witnesses
- complete characterization of pred(A) for all d>=2 (paper lemma L1): the valid exchange pairs are exactly P1=(-(d+1),-2) [d>=3, norm min+4d], P2=(-(d-1),-2) [d>=4, norm min+4d-4], P3=(-(d-1),d) [d>=3, norm min+6d], P4=(-(d+1),d) [all d>=2, norm min+6d+4]; one witness each; pred(B) is the mirror
- chain lemma L2: any norm-mu_3 set has canonical-exchange chain of length at most 2, hence is C (d=2) or the P1/P2 witness and its mirror (d>=3)
- erratum (0800z): the fifth-push text stated pred(A)'s fourth norm as min+6d+2; the correct value is min+6d+4 (the published log thirdnorm_check.log was always correct)
- game-data consistency: G3(0,40) (K2241, D_inf=2) and G4(0,72) (K2243, D_inf=2, 2 forbidden sets) match the third-minimum witnesses
relations:
- type: extends
  target: K2245
  note: "第2最小ノルム定理（min と min+2d のギャップ・pred(minset)={A,B,C}）を土台に、pred(A)/pred(B) の完全特徴づけとチェーン論法で第3値を全 d≥2 で確定"
- type: extends
  target: K2244
  note: "最小ノルム定理の正準交換（ブロック分解+両端交換+終端分析: 交換不能な零和集合は minset のみ）がチェーン論法の基盤"
- type: related
  target: K2241
  note: "d=3 の G₃(0,40)（非剛性・D∞=2）の禁止集合が第3最小 witness 2組と一致"
- type: related
  target: K2243
  note: "d=4 の G₄(0,72)（非剛性・D∞=2・禁止2組）が第3最小 witness 2組と一致"
- type: related
  target: K2247
  note: "第2最小ノルムゲーム G_d(0,min+2d) の完全解（禁止=ちょうど A,B）とスペクトルの最初の3値が接続"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/thirdnorm_analysis.py
  role: verifier
  note: "V6a: pred(minset)/pred(A)/pred(B) の完全列挙と μ₃ の確認（d=2..9・第5push）"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/thirdnorm_check.log
  role: data
  note: "V6a ログ（ALL PASS・pred(A) のノルムリストつき・min+6d+4 が正しく記録されている）"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/thirdnorm_scan.log
  role: data
  note: "d=2..7 全走査でスペクトル最初の3値・witness 数を独立確認（全 PASS・第5push）"
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/scripts/thirdnorm_theorem_check.py
  role: verifier
  note: "W1–W4+W2x: pred(A)/pred(B) 特徴づけ d=2..12・独立全数列挙 d=2..7（naive 交叉 d=2..5）・チェーン d=2..8・μ₃ 公式 d=2..12（0800z amend）"
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/output/thirdnorm_theorem_check.log
  role: data
  note: "W1–W4+W2x ログ（ALL PASS・0800z amend）"
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/output/thirdnorm_theorem_check.json
  role: data
  note: "機械検証の全結果データ（0800z amend）"
---

## 対象範囲

2d 個の相異なる整数で Σt=0 の Σt² スペクトル（達成可能ノルム値の集合）の
最初の3値と witness。第5push（0735z）では d=2..7 枝刈り完全列挙 + d=2..9
正準先行者解析で機械確定だった。0800z amend で pred(A) の完全特徴づけ
（補題 L1）とチェーン論法（補題 L2）により**全 d≥2 の完全証明**に昇格。

## 結果

| d | 1番目 | 2番目 | 3番目 | 第3最小 witness |
|---|-------|-------|-------|----------------|
| 2 | 10 | 14 (2組) | 20 (1組) | C={±1,±3} |
| 3 | 28 | 34 (2組) | 40 (2組) | {−5,−1,0,1,2,3} と鏡像 |
| 4 | 60 | 68 (2組) | 72 (2組) | {−5,−4,−1,0,1,2,3,4} と鏡像 |
| 5 | 110 | 120 (2組) | 126 (2組) | {−6,−5,−3,−1,0,1,2,3,4,5} と鏡像 |
| 6 | 182 | 194 (2組) | 202 (2組) | {−7,−6,−4,−3,−1,0,…,6} と鏡像 |
| 7 | 280 | 294 (2組) | 304 (2組) | {−8,−7,−5,−4,−3,−1,0,…,7} と鏡像 |

**定理（全 d≥2）**: 第3最小は **d=2: min+4d+2（witness C のみ）・
d=3: min+4d・d≥4: min+4d−4**（d≥3 は鏡像2組）。min+2d と μ₃ の間に
達成可能ノルムは存在しない。d≥4 の witness は
A∖{−(d−1),−2}∪{−d,−1} とその鏡像 B∖{2,d−1}∪{1,d}。

## エラッタ（0800z amend）

第5push の本文（K2246 旧版・0735z README §10.7）は pred(A) の第4ノルムを
「min+6d+2」と記載していたが、**正しくは min+6d+4**（d=4: 88 = 60+28）。
出版済みログ thirdnorm_check.log は最初から正しい値を記録しており、
K item 本文の転写誤り（ログ側は無修正で正しい）。旧版の「d=3 は
{min+4d, min+4d+... 40/46/50} の3組・d=2 は {min+4d+4? 26} の1組」という
乱れた記述も正しくは「d=3 は {min+4d, min+6d, min+6d+4} = {40,46,50} の
3組・d=2 は {min+6d+4} = {26} の1組」。

## 証明（全 d≥2・0800z）

記号: min = d(d+1)(2d+1)/3、minset = {±1,…,±d}、
A = {−(d+1)} ∪ [−(d−1),−2] ∪ {0,…,d}、B = 鏡像、
C = minset∖{±d}∪{±(d+1)}（norm min+4d+2）。
正準交換 CE: 零和 2d 集合 T の極大連続ブロック分解の first block top u・
last block bottom v に対し (u,v)→(u+1,v−1)（v−u≥3 のとき有効・
norm を 2(v−u−1)≥4 だけ厳密減少）。K2244 の終端分析: CE 不能な
零和 2d 集合は minset のみ。K2245: pred(minset) = {A,B,C}
（norms {min+2d, min+2d, min+4d+2}）。

### 補題 L1（pred(A) の完全特徴づけ・全 d≥2）

CE(T) = A となる T は T = A∖{x,y}∪{x−1,y+1}（x<y・x,y∈A）の形で、
x−1 が T の first block top・y+1 が last block bottom であるものに限る。

**相異性**: T が 2d 点相異であるには x−1, y+1 ∉ A が必要
（x−1∈A∖{x,y} なら重複が生じる。x−1=x 不可・x−1=y は y<x で不可。
y+1 側も同様）。x∈A ⊆ [−(d+1),d] と x−1∉A から
x−1 ∈ {−(d+2), −d, −1}、すなわち **x ∈ {−(d+1), −(d−1), 0}**。
同様に **y ∈ {−(d+1), −2, d}**。

**ブロック構造による除外**:
(i) x=0: T は −(d+1) を含み（x,y≠−(d+1)）、−d∉T（−d∉A・追加点は
x−1=−1 と y+1∈{−1,d+1} のみ）なので first block は {−(d+1)} 単独で
top = −(d+1) ≠ −1 = x−1。不成立。
(ii) y=−(d+1): y>x≥−(d+1) と矛盾。不成立。

残る候補は x∈{−(d+1),−(d−1)}・y∈{−2,d} の高々4対。各対の
成立条件とブロック検証（norm(T) = norm(A) + 2(y−x) + 2 = min+2d+2(y−x+1)）:

| 対 | 条件 | first block | last block | norm |
|----|------|-------------|------------|------|
| P1=(−(d+1),−2) | d≥3（−2∈A） | {−(d+2)} = {x−1} | [−1,d]（bottom=y+1） | min+4d |
| P2=(−(d−1),−2) | d≥4（d=3 は x=y） | [−(d+1),−d]（top=x−1） | [−1,d] | min+4d−4 |
| P3=(−(d−1),d) | d≥3（d=2 は −1∉A） | [−(d+1),−d] | {d+1} = {y+1} | min+6d |
| P4=(−(d+1),d) | 全 d≥2 | {−(d+2)} | {d+1} | min+6d+4 |

ブロック検証の詳細: x=−(d+1) なら −(d+2)=x−1 が T の最小元で
−(d+2)+1=−(d+1)=x∉T より first block={−(d+2)}（top=x−1 ✓）。
x=−(d−1) なら −(d+1)∈T（除去されず）と −d=x−1∈T が連結して
first block=[−(d+1),−d]（top=−d=x−1 ✓・−d+1=−(d−1)=x∉T）。
y=d なら d+1=y+1 が T の最大元で d+1−1=d=y∉T より
last block={d+1}（bottom=y+1 ✓）。y=−2 なら [0,d]⊆T（x,y∉[0,d]）に
−1=y+1 が連結して last block=[−1,d]（bottom=−1=y+1 ✓・−2=y∉T）。

各対は互いに異なる T を与え（T の first block top と last block bottom
から (x,y)=(u+1,v−1) が復元される）、各ノルムの witness は1組。
pred(B) は鏡像 t↦−t で pred(A) と同型（CE は鏡像と可換・A↔B）。

### 補題 L2（チェーン論法）

任意の零和 2d 集合 T から CE を繰り返すと norm は厳密減少しながら
有限ステップで minset に到達する（K2244 終端分析）。

**(a) min+2d < norm(T) < μ₃ なる T は存在しない**: チェーンの
最終前 X∈pred(minset) は norm(X) < norm(T) < μ₃ ≤ min+4d+2 より
X≠C、ゆえ X∈{A,B}（norm=min+2d）。その前の X′∈pred(A)∪pred(B) は
norm(X′) < norm(T) < μ₃ だが、pred(A) の min+2d 超過最小ノルムは
d≥4: min+4d−4 = μ₃・d=3: min+4d = μ₃・d=2: min+6d+4 > μ₃ で
いずれも μ₃ 以上となり矛盾。チェーン長 1（T∈pred(minset)）なら
norm(T)∈{min+2d, min+4d+2} で (min+2d, μ₃) の間に入らず矛盾。

**(b) norm(T)=μ₃ なら witness は確定**: チェーン長 1 なら
T∈pred(minset) で norm=μ₃ となるのは d=2 の C（μ₃=min+4d+2）のみ。
チェーン長 ≥2 なら最終前 X∈{A,B}（norm(X)=min+2d<μ₃ で C は除外）・
その前 X′∈pred(A)∪pred(B) は min+2d < norm(X′) ≤ μ₃ より
norm(X′)=μ₃ で X′ は P1 witness（d=3）または P2 witness（d≥4）か
その鏡像。さらに手前があると norm が μ₃ と μ₃ の間の厳密減少を
強制され矛盾するので T=X′（チェーン長ちょうど2）。
ゆえ witness は d=2: C のみ（1組）・d≥3: P1/P2 witness と鏡像（2組）。

## 機械検証（0800z・scripts/thirdnorm_theorem_check.py・ALL PASS）

- **W1**（d=2..12）: pred(A)/pred(B) のブルートフォース列挙（全対
  (x,y) に CE(T)==A を直接判定）が L1 の予言（4対の有効範囲・ノルム
  公式・witness が予言集合と厳密一致・各ノルム1組・pred(B)=鏡像）と
  全 d で一致。
- **W2**（d=2..7）: 独立実装の枝刈り全数列挙（|t|≤⌊√μ₃⌋・零和・
  norm≤μ₃）でスペクトル [min,μ₃] がちょうど {min, min+2d, μ₃}・
  witness 数 {1,2,w₃}・witness が minset/{A,B}/P1orP2+鏡像（d=2 は C）
  と厳密一致（0735z thirdnorm_scan の独立交叉）。列挙総数は各 d
  ちょうど 5 組（d=2 は 4 組）で、[min,μ₃] の全集合の完全リスト。
- **W2x**（d=2..5）: 枝刈り DFS が naive 全数列挙
  （itertools.combinations）と完全一致。
- **W3**（d=2..8・各40 random）: 正準交換チェーンの minset 到達・
  厳密減少が全試行で成立。
- **W4**（d=2..12）: pred(minset)={A,B,C}・
  μ₃ = min{norm(T): T∈pred(minset)∪pred(A)∪pred(B), norm>min+2d} が
  公式と一致・norm=μ₃ の witness 数と同一性が (b) と一致。

## 限界

- 第4最小以降（d=4: 76, 78, 80…・witness 数 2,1,...）は未解析。
  pred の多段化（pred²(A) など）で拡張可能な見込み（L1 により
  pred(A) の各 witness の pred も機械列挙可能）。
- μ₃ を超える側のスペクトル（min+4d と min+4d+2 の順序など d=3,4 で
  異なる）は本項では確定していない。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
