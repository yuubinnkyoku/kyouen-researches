---
id: K1507
title: "W(3,q) pencil族G0ペア軌道の完全分類と軌道数公式 q+4/2q+3: P1/P2単一軌道の全称証明により空軌道=2が全称定理化、軌道サイズ閉形式、q=16,17,19の軌道表を新規実測"
kind: theorem
status: proved
topics: [geometry, search-methods, verification, certificates]
aliases: []
relations:
  - {type: extends, target: K1505, note: "K1505の次候補(d)「軌道数の一般式」を解決。(i) 軌道数公式 #orbits = q+4（奇数q）/2q+3（偶数q）を発見し、既刊9値+新規実測q=16(35)/q=17(21)/q=19(23)の全12値で一致。(ii) 分類構造: ペア軌道は(pattern、P6ではt-class {t,−t} (t=γ/(αβ))、collinear flag (p0∈line(a,b))) で完全分類されることを全12値の全ペア走査で検証（各key ちょうど1軌道・impure=0・size-mismatch=0）。(iii) **K1505の主系の残条件「G0のP1/P2上推移性」を全称証明**（補題1: Nの点軌道3個の厳密ベクトル2段構成、補題2: G_K=⟨τ_u: u∈⟨e2,p0⟩⟩の平方和による推移性）→ 空軌道はちょうど2個（P1/P2軌道）が全素数冪q≥4で定理化（q=2,3は既刊の全ペア走査どおり）。(iv) 軌道サイズ閉形式（新規）: P6 collinear軌道 q³（奇数）/q³/2（偶数）、P6 non-collinear軌道 q³(q²−1)（奇数）/q³(q²−1)/2（偶数）、P3=q(q²−1)/2・P4=q³(q²−1)・P5=q³(q²−1)/2は単一軌道（全12値で実測一致、総和は定理Cの|P6|=q⁵(q−1)/2と厳密一致）。P3–P6のkey内推移性は全称証明未了（12値の有限機械検証として区別）。"}
  - {type: extends, target: K1504, note: "K1504 §5の恒等式 Σ|O_i|n_i^(c) = b_c·C(K−1,2) に本項の軌道サイズ閉形式|O_i|を代入可能。n_i表の行数は軌道数=q+4/2q+3で確定。q=11,13のn_i計算自体は長期レーン。"}
  - {type: extends, target: K1499, note: "空軌道{(1,q+1),(1,q²+q+1)}={e2,e1},{e2,e0}のrepと、K1499/K1500/w39出版の軌道数・n_i=0軌道と全て一致。定理3の系によりK1499由来の『空軌道=2』は全素数冪q≥4で厳密に成立"}
  - {type: extended_by, target: K1511, note: "群G0自体を特定: G0 = P0 = {g∈Sp(4,q): g·p0 = p0（ベクトル厳密）}、|G0| = q⁴(q²−1)（奇素数冪q全称証明・K1511定理D''）。perm核は自明（非自明スカラーはp0をベクトル固定しない）。次候補(b)「q=23,25,27の軌道表」をkeycensusで消費（全ペアcensus、q=27は2.1億ペア、全閉形式厳密一致・全key impure=0、P1/P2もorbits=1/1）。次候補(a)「P3–P6 key内推移性」に向け stabデータ（点軌道 e2系=q(q+1)・e1=q³、|Stab(e2)|=q³(q−1)）を供給。さらに keycensus を q=29（25,260点・3.19億ペア全census・33 key=q+4・全閉形式厳密一致・impure=0・P2/P3/P6-collinear keyはフルBFSで単一軌道）、q=31（30,784点・4.74億ペア・35 key=q+4・impure=0）、q=37（52,060点・13.55億ペア・41 key=q+4・impure=0・P3とP6全18 t-class collはフルBFS単一軌道）、q=41（70,644点・24.95億ペア・45 key=q+4・impure=0・P3とP6全20 t-class collはフルBFS単一軌道）に拡張し、分類定理の有限機械検証を拡大。"}
  - {type: extended_by, target: K1530, note: "ペア分類の次ランク（三点集合 {a,b,c} への G0 作用）を開拓。(A) p0 を含む三点は {p0,x,y}↦{x,y} の G0 同変全単射でペア軌道と一対一（軌道サイズ閉形式・偶標数半分則がそのまま三点側で成立することを全称化し q∈{2..9} で全 key 照合）。(B) H族（3点∈H∖{p0}・3方向相異・p0∈span・radical=p0・三点キーでは NL|P2;P2;P2|p0m0p0s1|r1:alz:p0）を高さ不変量 I=Θ²/(D_ab D_bc D_ca) で完全分類（軌道↔I∈F_q*/{±}・軌道数 (q−1)/2/q−1・軌道サイズ 2C(q+1,3)q²/C(q+1,3)q²・安定化群 3q/24）し q∈{3,4,5,7,8,9,11,13} で全照合。一般三点の精製キー有限センサス（q=2..5・impure=0）と残る分裂族の open を登録。"}
  - {type: extended_by, target: K1516, note: "K1507課題(a)「P3–P6 key内推移性」をK1516が全称証明で解決: P1–P6全keyがκとliftLのみの明示構成語で正準ターゲットに送られ（P3はl_{λ,0}のλ=t/x2スケーリングが必須、P6はt=γ/(a1b1)と順序交換t↦−t）、軌道数公式q+4/2q+3と全keyサイズ閉形式が全素数冪qの全称定理化（q≤13全census・q≤9全ペア構成・q=11..19 key毎300対両順序で機械検証）。"}
artifacts:
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/w46-PROOF.md, role: proof, note: "補題1（Nの点軌道3個・2段厳密構成・全q）、補題2a/2b（G_K推移性・平方和論法: x²+y²=c可解、3変数等方性、Frobenius全射）、定理1/2（P1/P2単一軌道・全称）、定理3の系（q≥4で空軌道ちょうど2個・全称）、定理4（key非空性の明示例と軌道数公式）、定理5（サイズ閉形式）、§7（全称証明と有限機械検証の区別）"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/w46.js, role: verifier, note: "軌道BFS+全ペア分類スイープ（key一致・per-keyサイズ照合・総ペア数検査）+per-orbit dump。GF(q) q∈{2..19,23,25,27,29,31}対応"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/README.md, role: manifest, note: "結果サマリ・ファイル一覧・開示（check.py/build.py未実行・q=23未実施・P3–P6 key内推移性は有限検証）"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q16_orbits.txt, role: data, note: "q=16 新規実測: NP=4369、35軌道（=2q+3）、P1 rep(1,17) size69632・P2 rep(1,273) size34816が空軌道、全key単一軌道、P6-coll size2048=q³/2・P6-nc size522240=q³(q²−1)/2"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q17_orbits.txt, role: data, note: "q=17 新規実測: NP=5220、21軌道（=q+4）、空rep(1,18)/(1,307)、P6-coll size4913=q³・P6-nc size1414944=q³(q²−1)、総和=|P6|=11358856 厳密一致"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q19_orbits.txt, role: data, note: "q=19 新規実測: NP=7240、23軌道（=q+4）、空rep(1,20)/(1,381)、P6-coll size6859=q³・P6-nc size2469240=q³(q²−1)"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q11_orbits.txt, role: data, note: "q=11: 出版15軌道・空rep(1,12)/(1,133)と完全一致、key分類初の全ペア検証"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q13_orbits.txt, role: data, note: "q=13: 出版17軌道・空rep(1,14)/(1,183)と完全一致、P6-coll size2197=q³（per-tclass）×12軌道"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q2_orbits.txt, role: data, note: "q=2: 7軌道=2q+3、P6 tclass=1、出版と一致"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q3_orbits.txt, role: data, note: "q=3: 7軌道=q+4、出版と一致"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q4_orbits.txt, role: data, note: "q=4: 11軌道=2q+3、P6 6軌道=3tclass×(coll,nc)、出版と一致"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q5_orbits.txt, role: data, note: "q=5: 9軌道=q+4、P6-coll size125=q³×2軌道・nc size3000×2軌道、出版REP({e2,e1},{e2,e0}を含む9 rep)と完全一致"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q7_orbits.txt, role: data, note: "q=7: 11軌道=q+4、出版と一致"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q8_orbits.txt, role: data, note: "q=8: 19軌道=2q+3、P6-coll size256=q³/2×7軌道、出版と一致"}
  - {path: research/experiments/w46-g0-pair-orbit-classification-20261201/outputs/w46_q9_orbits.txt, role: data, note: "q=9: 13軌道=q+4、P6-coll size729=q³×4軌道、出版と一致"}
---
# W(3,q) pencil族 G0 ペア軌道の完全分類・軌道数公式・空軌道=2の全称定理化

## 主結果

1. **軌道数公式（12値で一致、q=16,17,19は新規）**: G0=N=⟨τ_u: u⊥p0⟩ の
   点ペア軌道数は q+4（奇数q）/ 2q+3（偶数q）。
   実測: q=2,3,4,5,7,8,9,11,13（既刊と一致）+ q=16→35, 17→21, 19→23（新規）。
2. **分類定理（key と軌道の一致、全12値の全ペア走査で検証）**: key =
   (pattern P1..P6; P6では t-class {t,−t}, t=γ/(αβ); collinear flag p0∈line(a,b))。
   各 key にちょうど 1 軌道（impure=0、orbits-per-key=1、size-mismatch=0、total-pairs-check=true）。
   key の不変性・非空性は全称証明（w46-PROOF.md §0, §5）。
3. **定理1/2（全称証明）**: P1・P2 は各々単一軌道。構成: 補題1（Nの点軌道は{p0},A,Bの3個、
   厳密ベクトル2段構成）+ 補題2（G_K=⟨τ_u: u∈⟨e2,p0⟩⟩ が {b∈B: b⊥e2} と
   {a∈A: a0≠0} 上を平方和論法で推移）。
4. **系（全称、K1505主系の完成）**: q≥4 の全素数冪で pencil 族の G0 空ペア軌道は
   ちょうど 2 個（P1軌道 {e2,e1} と P2軌道 {e2,e0}）。
5. **定理5（軌道サイズ閉形式、新規）**: P1=q³(q+1)、P2=q³(q+1)/2（単一軌道・全称証明）。
   P3=q(q²−1)/2、P4=q³(q²−1)、P5=q³(q²−1)/2（単一軌道・12値機械検証）。
   P6: t-class毎に collinear軌道 q³（奇数）/q³/2（偶数）、non-collinear軌道
   q³(q²−1)（奇数）/q³(q²−1)/2（偶数）。collinear総数=(q−1)q³/2 は数え上げで全称証明、
   総和は |P6|=q⁵(q−1)/2（K1505定理C）と厳密一致。

## 証明と実験の区別

全称証明: 補題1/2、定理1/2、系（空軌道=2, q≥4）、key不変性・非空性、collinear総数。
有限機械検証（q∈{2,3,4,5,7,8,9,11,13,16,17,19} + 全ペアkeycensus q∈{5,9,13,23,25,27,29,31,37,41}）: P3/P4/P5単一軌道、P6 key内推移性、
定理5のper-orbitサイズ、軌道数公式の数値一致。
P3–P6のkey内推移性の全称証明は今後課題（Stab_N(e2)の構造が本質的に必要）。

## 接続

- K1505: 主系の条件を閉じ空軌道=2を全称定理化。次候補(a)の「G0推移性のq≥16実証」は不要となり、
  (b)「census枝刈り応用」はP1/P2が全称的に空であることから強化される。
- K1504 §5: n_i表の行数・軌道サイズが閉形式で確定。q=11,13のn_i計算（約395M/1.4Gインスタンス）は長期レーン。
- K1506: 定理A dualityは族全体の性質であり軌道分類と独立に成立。
- 11×11レーンへの接続: なし（本項はW(3,q)の構造理論。標準11×11空盤・19 roots・二石root {60,27}・
  第三手 {100,108}・全closure class は全時点UNKNOWN・verdict不消費・新規WIN/LOSS行なし）。