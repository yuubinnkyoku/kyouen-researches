---
id: K1499
title: "W(3,q) pencil族の軌道別目標 n_i（q=2,3,4,5,7,8）と空軌道定理: ペア{e2,e1}・{e2,e0}のG0軌道は全素数冪qで族に含まれない"
kind: proposition
status: proved
topics: [geometry, search-methods, verification, certificates]
aliases: []
relations:
  - {type: extends, target: K1490, note: "K1490のpencil族のG0ペア軌道ごとの目標 n_i（0含有distinct族集合のうち代表三重組{0,a,b}を含むものの個数）を、q=5の出版表の完全再現に加えq=2,3,4,7,8（GF(4),GF(8)含む）で新規に完全計算。q=7のn_i表はK=55 censusの基準値"}
  - {type: related, target: K1498, note: "K1498のq=5分類censusで枝forced{0,1,6}・{0,1,31}が0解・EXHAUSTEDだったこと（空枝）は、本項の空軌道定理とq=5全最小blocking set=pencil族（K1498）から必然であることが確定"}
  - {type: related, target: K1492, note: "K1492のblocking set検証器群に対し、GF(4)/GF(8)を含む独立実装（w39.js/w39gf.js）による族全件blocking検証bad=0を追加"}
  - {type: extended_by, target: K1500, note: "q=9 (GF(9)) の全目標表（37,638,000インスタンス・X=1,977,669・13軌道・恒等式EXACT）と「空軌道は定理の2つちょうど」のq=9検証、q=3の追加空軌道={e2,e2+e3}の特定がK1500で確定"}
  - {type: extended_by, target: K1502, note: "t.i. 直線交叉補題（1 ≤ |ℓ∩B| ≤ q−1、全称証明）により小q追加空軌道の機構（q−1<3では3点交叉不可能）が証明され、q=3の追加空軌道 {z,z+p} の空性が系として導出。また本項の根拠節のインスタンス数誤記（q=8）が erratum として訂正された"}
  - {type: extended_by, target: K1505, note: "未解決課題「q≥4で空軌道はちょうど2つ」の全称化がパターン分類で解決: 空軌道⊆P1∪P2（直交パターン6分類の禁制パターンP1/P2、全称証明）+ P3–P6全ペアへの明示的witness構成（q≥4全称）+ パターンサイズ閉形式 + q=11,13軌道表の新規実測（空は2個）。残る条件はG0のP1/P2上推移性のみ（q≤13実証、Stab版は全称証明）"}
  - {type: extended_by, target: K1504, note: "X（0含有 distinct 集合総数）に新規閉式 X(q) = (q²+q)(q²+q−1)(2^{q−1}−1−q+q/(q+1))（q≥3）が与えられた。q=2,3,4,5,7,8 は本項/K1500 の列挙値、q=9 は出版値 1,977,669 と完全一致（q=9 の再列挙不要で検証済み）。クラス別計数 b も閉式化され、空軌道 {e2,e1}/{e2,e0} は全クラスで n_i^{(c)}=0（クラスを問わず空）であることが追加検証された。q=11 は X=17,515,355 と予測"}
artifacts:
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/PROOF.md, role: proof, note: "空軌道定理の証明（B=A∪M分解と7パターン場合分け、全ケース矛盾）。全素数冪qに対する全称証明"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/w39.js, role: solver, note: "素体版独立実装: 盤構成（K1489正規化ラベリング）、G0ペア軌道BFS、pencil族全列挙・blocking全件検証"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/w39gf.js, role: solver, note: "GF(4)/GF(8)/GF(9)版（多項式基底）"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/targets.js, role: solver, note: "軌道別目標 n_i 計算（0含有distinct族集合、R0/R1分割対応）"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/constcheck.js, role: verifier, note: "軌道内 n 恒常性スポット検査"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/README.md, role: manifest, note: "再現手順・結果表・sha256"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/targets_w39_q7.txt, role: data, note: "q=7のn_i表（K=55 census基準値）: X=175,175、11軌道、恒等式250,675,425 EXACT"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/targets_w39_q5.txt, role: data, note: "q=5のn_i表、K1490出版値と完全一致"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/targets_w39_q4.txt, role: data, note: "q=4 (GF(4)) 新領域: X=1,444、11軌道、空は(1,5),(1,21)のみ"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/targets_w39_q8.txt, role: data, note: "q=8 (GF(8)) 新領域: X=612,872、19軌道、空は(1,9),(1,73)のみ"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/targets_w39_q2.txt, role: data, note: "q=2: X=2、7軌道"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/targets_w39_q3.txt, role: data, note: "q=3: X=99（K1465/K1489/K1498と一致）、7軌道"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/orbits_w39_q7.txt, role: data, note: "q=7のG0ペア軌道 reps/sizes（K1490出版軌道表と完全一致）"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/orbits_w39_q5.txt, role: data, note: "q=5のG0ペア軌道 reps/sizes（出版と完全一致）"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/orbits_w39_q3.txt, role: data, note: "q=3のG0ペア軌道 reps/sizes（出版と完全一致）"}
  - {path: research/experiments/w39-pencil-orbit-targets-20261201/outputs/constcheck_w39_q7.txt, role: data, note: "軌道内n恒常性: 66件スポット検査0不一致 ALL_CONST（q2..q8同様）"}
---

# W(3,q) pencil族の軌道別目標 n_i と空軌道定理

## 命題

W(3,q)（シンプレクティック形式 ⟨u,w⟩=u0w2+u1w3−u2w0−u3w1、正規化ラベリングで点0=e3、点1=e2）において:

**(1) 定理（全称・PROVED）**: K1490のpencil族のいかなるインスタンス B も三重組 {e3, e2, e1} を含まず、{e3, e2, e0} も含まない。よって族のSp(4,q)不変性とG0（点0固定生成群）の作用から、ペア {e2,e1}・{e2,e0} のG0軌道は族の0含有集合に対して空（n_i=0）。

**(2) 計算（EXHAUSTIVE・独立実装）**: q=2,3,4,5,7,8,9（GF(4),GF(8),GF(9)を含む）での軌道別目標 n_i は:

- q=2: X=2、7軌道（空6、非空は(3,6)のみ n=1）
- q=3: X=99、7軌道、n_i=[0,0,0,3,9,3,15]（出版family_q3.json独立再計算と完全一致）
- q=4 (GF(4)): X=1,444、11軌道、空は{e2,e1}=(1,5)と{e2,e0}=(1,21)のみ
- q=5: X=9,425、9軌道、n_i=(165,0,0,150,615,615,150,454,454)、K1490出版値と完全一致
- q=7: X=175,175、11軌道、n_i=(1,2):3955,(1,8):0,(1,57):0,(1,106):1638,(8,9):8869,(8,10):8869,(8,11):8869,(8,15):1638,(8,16):4058,(8,17):4058,(8,18):4058
- q=8 (GF(8)): X=612,872、19軌道、空は{e2,e1}=(1,9)と{e2,e0}=(1,73)のみ
- q=9 (GF(9)) [K1500]: X=1,977,669、13軌道、空は{e2,e1}=(1,10)と{e2,e0}=(1,91)のみ、恒等式 7,570,516,932=1,977,669·C(88,2)

恒等式 Σ|O_i|·n_i = X·C(K−1,2) が全qでEXACT（q=7: 250,675,425=175,175·C(54,2)、q=8: 1,480,085,880=612,872·C(70,2)、q=9: 7,570,516,932）。

**(3) 経験的法則**: q≥4では空軌道は定理の2つちょうど（q=4,5,7,8,9,11,13で検証、q=9はK1500、q=11,13はK1505。【K1505】空軌道⊆P1∪P2は全称証明、ちょうど2個はG0推移性条件下）。q=2,3では追加の空軌道が現れるが、その機構は K1502 の t.i. 直線交叉補題で証明された（q≤3 では3点交叉が不可能なため q=3 の追加空軌道 {z,z+p}={z,z−p}={e2,e2+e3} の軌道が空になる。q=2 は q−1=1 でさらに多くの軌道が空）。

## 対象範囲

- 族: K1490 pencil構成（root r、平面Π_r=r^⊥、x0∈Π_r\{r}を通りrを避けるk本の互いに異なる射影直線T_i、1≤k≤q−1）の全インスタンス。
- 定理(1)は全素数冪qに対する族の性質の全称証明。分類予想「W(3,q)全最小blocking set=族」を前提としない。q=2,3,5では分類が確定している（K1490/K1498）ため、これらのqでは系は全最小blocking setに対する禁制配置になる。q=4,7,8,9では族レベルの主張。

## 現在の根拠

- PROOF.md: B=A∪M分解（F1-F7。A=Π_r\\∪T_i\\{r}は全点rに直交、m_i=T_i^⊥はrを通る直線でm_i∩Π_r={r}、各点はAかM側のちょうど一方）と3点{p,z,x}のA/M所属7パターンの完全場合分け。すべて矛盾し、{p,z,e1}・{p,z,e0}の族内出現は不可能。
- 計算: 独立JS実装（K1490のfamily_pencil_bm.py/orbits_uf.jsと別経路）。boards q3/q5/q7は出版盤とbyte一致（FNV照合・q5はsha256一致）、orbit表q3/q5/q7はreps/sizesまで出版値と完全一致、q=5/q=3のn_i表は出版値と完全一致。族列挙はblocking全件検証つき（q=7: 1,274,000族・2,822,400インスタンス、q=8: 10,698,480インスタンス、q=9: 37,638,000インスタンス（K1500）、bad=0）。【erratum 2026-12-01 (K1502)】本節のかつての記載「q=8: R0/R1分割2,822,400+10,694,080」は誤記。正しく q=8 は 585 root × 18,288 = 10,698,480（per-root 一様、分割の実態はroot分割のみ）。総インスタンス数の一般式 (q³+q²+q+1)·(q²+q)·(2^q−2)（K1502 §5、q=2..9実測一致）。q=7 の 2,822,400 は正しい。X・n_i 表・恒等式への影響なし。
- 軌道内n恒常性: 代表ペアへの生成元適用でnが不変であることを合計398件スポット検査（0不一致、全q ALL_CONST）。
- 恒等式EXACTは族のG0不変性・nの軌道内恒常性・列挙の完全性の強い相互検証。

## 限界・未検証

- 【K1505で解決済み】「q≥4で空軌道はちょうど2つ」の全称化: 空軌道⊆P1∪P2（直交パターン分類定理A'）が全称証明され、q=11,13の軌道表が新規実測された（空はちょうど2個）。G0のP1/P2上推移性（q≤13で実証、Stab版は補題2で全称証明）が成り立てば全qでちょうど2個が確定する。n_i表の計算は別課題（q=11は約395Mインスタンスで長期レーン規模）。
- 【K1502で解決済み】小q（q=2,3）の追加空軌道の機構: t.i. 直線交叉補題（1 ≤ |ℓ∩B| ≤ q−1）により、q−1 < 3（⟺ q≤3）では3点交叉が不可能で、q=3 の追加空軌道 {z,z+p}={z,z−p} の空性が全称証明された（系B）。残る未解明は q=2 の空軌道の個別特定の一般式化のみ。
- GF(9)の全計算はK1500で実施済み（37,638,000インスタンス・blocking bad=0・X=1,977,669・13軌道）。
- q=7 censusへの適用（枝forced{0,1,8}・{0,1,57}が最安プローブ）は分類予想下の目標値であり、census自体は未実施。

## 接続

- q=7のn_i表はK=55 census（q=7分類）の基準値。空枝{0,1,8}・{0,1,57}はq=5のK1498で{0,1,6}・{0,1,31}が果たしたのと同じ役割（最安プローブ）。
- q=9のn_i表（K1500）は（分類予想が正しければ）K=89 censusの基準値。空枝は {0,1,10}・{0,1,91}。
