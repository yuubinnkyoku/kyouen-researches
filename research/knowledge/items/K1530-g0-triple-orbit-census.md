---
id: K1530
title: "G0 三点軌道の転移定理とH族の完全分類: (A) p0 を含む三点集合 {p0,x,y} の G0 軌道はペア {x,y} の軌道（K1507/K1511 分類）と G0 同変全単射で一対一（計数もそのまま・偶標数の P6 t-クラス半分則を含む）。(B) 三点がすべて H∖{p0} にあり 3 方向が互いに異なり p0∈span（Θ≠0・NL・radical=p0）の族は高さ不変量 I = Θ²/(D_ab D_bc D_ca) ∈ F_q*/{±} で完全分類される（D_xy = x0y2−x2y0 = H 上の B、Θ = h_a D_bc + h_b D_ca + h_c D_ab、h=x3）。軌道数 (q−1)/2（奇標数）・q−1（偶標数）、軌道サイズ 2C(q+1,3)q²・C(q+1,3)q²、安定化群位数 3q・24、族総数 C(q+1,3)q²(q−1)"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w57, triple-census, height-invariant]
relations:
  - {type: extends, target: K1507, note: "ペア key 分類の次ランク（三点集合への作用）を開始。(A) p0 を含む三点はペア軌道に転移（K1507 の軌道サイズ閉形式・偶標数半分則が三点側でもそのまま成立することの全称化）。(B) 一般三点は新規の精製キー（3組のペアkey・p0所属/p0∈span フラグ・rank・radical）で有限センサス（q=2..5・全クラス impure=0）、うち H 族（NL|P2;P2;P2|p0m0p0s1|r1:alz:p0）は高さ不変量 I で全称完全分類。残りの分裂族（P6 を含む族・p0∉span の族）は open として登録。"}
  - {type: extends, target: K1511, note: "G0 = {g∈Sp(4,q): gp0=p0}・|G0|=q⁴(q²−1)・基本式 g=l_Mκ(c0,c2,x3) をそのまま使用。H 上の誘導作用 (v,h) ↦ (Mv, h+u·v)（u=(c0,c2)）を導出し、標準形計算の基盤とした。"}
  - {type: extends, target: K1516, note: "ペアの key 内推移性（K1516）と対になる三点側の第一歩。p0m1 三点は key 内推移性をペアから継承し、H 族は I-ペア内推移性を標準形計算で全称証明。"}
  - {type: extended_by, target: K1531, note: "次候補(a)の前半を実行: H 内三点全般（F1..F6 の6族・退化・共線・p0 入りを含む）の G0 軌道を全称完全分類。F1 は本項定理Bと同一（計数・|Stab| を w58 で q≤13 再確認）。F5 は Stab(ℓ)≅AGL(1,q) の調和比、F6 は Stab(m0)≅PSL(2,q) の P¹ 3点作用（q≡1 mod 4 でχ(D)分割・それ以外単一軌道）に帰着。残る分裂族は p0∉span の H 外族のみ。"}
artifacts:
  - {path: research/experiments/w57-g0-triple-census-20261202/w57-PROOF.md, role: proof, note: "定理A（同変全単射）・定理B（H族: 交代恒等式による Θ の κ-不変性・det M=1 による l-不変性・標準形 (m,k) と diag 作用 (m,k)↦(m/λ²,k/λ)・スワップ元 l_[[0,−1],[1,0]] で I↦−I・I-ペア内の完全接続）の成分比較による全称証明（全標数）"}
  - {path: research/experiments/w57-g0-triple-census-20261202/w57.js, role: verifier, note: "3モード。hfam: q∈{3,4,5,7,8,9,11,13} で族数=C(q+1,3)q²(q−1) 厳密一致（q=13 で 738,192）・I-値=q−1・I-ペア=予言軌道数・各ペア フルBFS 単一軌道・軌道サイズ閉形式一致・I↦−I witness 全OK。p0m1: q∈{2,3,4,5,7,8,9} で全 key 計数+単一軌道 ALL OK。triplecensus: q∈{2,3,4,5} 一般三点の完全列挙・精製キー分類・全クラス impure=0"}
  - {path: research/experiments/w57-g0-triple-census-20261202/README.md, role: manifest, note: "主張と根拠の区別（全称証明 vs 有限計算）・再現方法・慣例的開示"}
  - {path: research/experiments/w57-g0-triple-census-20261202/outputs/w57_hfam_q13.txt, role: output, note: "q=13: orbits=6/6 full-single-orbit+size=6 bad=0 flip-witness=12/12（最大検証・34.8s）"}
  - {path: research/experiments/w57-g0-triple-census-20261202/outputs/w57_triplecensus_q5.txt, role: output, note: "一般三点 620,620 個・60キー・35フル単一軌道・impure=0（有限計算として記録）"}
---

## 命題・範囲

K1505/K1507/K1511/K1516 と同一設定（V=F_q⁴、交代形式 B、p0=e3、H=p0^⊥、
G0={g∈Sp(4,q): gp0=p0}、|G0|=q⁴(q²−1)）。対象は「互いに異なる3射影点の
無秩序集合」への G0 作用。全標数。

**定理A（転移）**: Φ:{p0,x,y}↦{x,y} は G0 同変全単射（p0 を含む三点 ↔
p0 を避けるペア）。よって軌道・計数は K1507/K1511 のペア分類から完全に移る。

**定理B（H族の完全分類）**: H族 = {a,b,c}⊂H∖{p0}、3方向互いに異なる、p0∈span。
v(x)=(x0,x2)、h(x)=x3、D(x,y)=x0y2−x2y0（≠0）、
Θ = h_a D_bc + h_b D_ca + h_c D_ab とおくと:

1. p0∈span ⟺ Θ≠0（span の v-関係は (D_bc, D_ca, D_ab) の1次元）。
2. I := Θ²/(D_ab D_bc D_ca) は G0 不変量（κ は交代恒等式で消え、
   l_M は det M=1、射影正準化で分子分母が同倍）。
3. 標準形: a=e0, b=e2, c=((1,m),k)（m,k∈F_q*）。diag(λ,λ⁻¹) で
   (m,k)↦(m/λ², k/λ)。スワップ元 l_[[0,−1],[1,0]]（三点の a↔b 役割交換）で
   (m,k)↦(−1/m, −k/m)、I↦−I。
4. よって軌道 ↔ I∈F_q*/{±}。軌道数 (q−1)/2（奇）・q−1（偶）。
   軌道サイズ 2C(q+1,3)q²（奇）・C(q+1,3)q²（偶）、安定化群位数 3q・24、
   族総数 C(q+1,3)q²(q−1)。

## 現在の根拠と限界

- 証明: w57-PROOF.md（全称・全標数・成分比較）。
- 機械検証: w57.js hfam が q∈{3,4,5,7,8,9,11,13}（素体・拡大体）で
  族数・I-値の全数・I-ペア=軌道数・各 I-ペア フルBFS 単一軌道・軌道サイズ
  閉形式・I↦−I witness の全照合 ALL PASS（q=13 は族 738,192 個）。
  p0m1 が q∈{2,3,4,5,7,8,9} で定理Aの全 key 計数・単一軌道 ALL OK。
- 有限計算（全称主張なし）: triplecensus が一般三点を q∈{2,3,4,5} で完全列挙
  （455/9,880/98,770/620,620 個）し、精製キー（3組のペアkey・p0所属/p0∈span
  フラグ・rank・radical の alpha z/nz と p0 同定）で 25/36/73/60 クラスに分類。
  全クラス impure=0。多くは単一軌道だが H 族以外にも分裂クラスが残る
  （例: NL|P1;P4;P6|1|nc|p0m0p0s0|r1:alnz は q=3 で2軌道）。
  これらの不変量の一般則は本項では主張しない。

## 限界・開示

- triplecensus は有限計算（q≤5）。radical 求解が O(q³) で q=7+ は未実施。
- 定理Bの標準形計算で「残る4つの順序入れ替えも2生成の同値関係に帰着する」
  はスワップ+diag の組合せ論として自明だが、6順序の個別係数計算は
  機械照合（I↦−I witness）で確認したものとして開示。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1525/K1527/K1528 と
  同じ慣例的開示）。
- 標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は
  全時点UNKNOWN・verdict不消費・本項はk-chain測定なし（新規WIN/LOSS行なし）・
  WIN行裁定はchain owner待ち。

## 次候補

- (a) 残りの分裂族の完全分類（定理Bの高さ不変量の一般化）。
- (b) triplecensus の q=7+ 拡張（radical の O(1) 求解）。
- (c) 四点（quadruple）へのランク上げ・K1504 §5 の n_i 側への接続。
