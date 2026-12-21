id: K2324
title: "定理（J・N族の記号証明・9族完結・K2323→K2324に振り直し）: K2321の残り2文法族 **J(a,c,m)=(1,1)^a,(1,2)^(ac)**（a,c≥1、3m≥ac+2a+1、状態 [0,m+ac+a-1]∪[m+ac+a+1,4m-a]∪[4m+2+c-a,4m+1+c]）と **N(m)=(0,0),(0,1),(1,2)^(m-2)**（m偶数≥4、(-2,m/2-3)∪[m/2+1,7m/2]∪[7m/2+2,4m+1]）の到達可能性・状態式・inc閉形式が全称的にPROVED。**これでK2321の9族全てがPROVEDとなり、残余67の会計全体が証明済みwitnessの上に載る**。Jのinc閉形式: (6ma−2a²+2a)+c(6ma−4a²+4a)+(a−a²)(c²−c)（H chain inc + 尾部ステップincのFaulhaber和、norm_state(j_state)−norm(W)の多項式恒等式として機械検証）。Nのinc閉形式: **4m²+4m=4m(m+1)**（m=4の退化2ステップ尾部も同値に到達、多項式恒等式）。**Jの相構造（新規発見）**: 尾部(1,2)^(ac)は t=ka+ρ（k=相index、0≤ρ≤a−1）で3ブロック（ρ=0: B0=[0,m+a+ka−1]、B1=[m+a+ka+1,4m−a]、R=[4m−a+2+k,4m+k+1]）と4ブロック（ρ≥1: +縮むR=[4m−a+2+k,4m+k+1−ρ]と育つG=[4m+k+3−ρ,4m+k+2]）の不変式で、各相はちょうどaステップ: Rは毎ステップ上端から1縮みρ=aで死に、その最終ステップの{y+1}がGにmergeしてGが次相のRになる。c相後（t=ac）の状態が公開J状態そのもの。補題チェイン: seed seam（H chainのS_a==k=0状態）+L1a（ρ 0→1）+L1b（ρ→ρ+1）+L2b（相末、a≥2）+L2a（a=1のspine、全相長1）+final seam+inc恒等式+worst-case domain含意（k=c−1、ρ=a−2、単調bound）。**Nの偶奇ペア構造（新規発見）**: 尾部(1,2)^(m−2)（n=m/2）は5ブロックO_full(j)（奇数t=2j−1）と4ブロックE_full(j)（偶数t=2j）が交互し、B=[j+1,m−3−j]が往復ごと両端から1ずつ縮んでj=n−1で死に、境界ステップ E_full(n−2)→O_tail(n−1)→E_tail(n−1)=公開N状態。ブロック間gapは全てちょうど2。m=4は退化2ステップスライス（seed→O_tail(1)→E_tail(1)、具象証明）。検証: l3_spor_j.py SPOR_J_OK checks=24（Q1補題チェイン、Q2 seam、Q3 inc恒等式、Q4 domain含意、Q5具象リプレイ320ケース0 bad）+l3_spor_n.py SPOR_N_OK checks=22（R1補題チェイン8本、R2 seam、R3 inc恒等式4m²+4m、R4 domain含意、R5偶数m∈[4,80]全39ケース0 bad）、各2回実行byte-identical"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, grammar-family, symbolic-proof, reachability, phase-decomposition, parity-pair, oracle-complete, sporadic, inc-closed-form, residue67-closure]
aliases: [jn-proofs, k2323-collision-renumbered, nine-families-complete, j-phase-decomposition, n-parity-pair, residue67-proved-witnesses]
relations:
  - type: extends
    target: K2322
    note: "K2322で残されたJ・Nの2族を証明し、9族全てがPROVEDに。残余67会計（K2321）全体が証明済み文法witnessの上に載る（DX/Ds K2318、MASTER/TB1*/TB2/DZ1 K2319/K2320、9族 K2322+K2323）。"
  - type: extends
    target: K2321
    note: "Jの尾部は相分解 t=ka+ρ で、各相がちょうどaステップ（R死滅→Gが次相のR）。Nの尾部は偶奇ペア分解（O_full/E_full交互、Bが両端から縮む）。どちらも全ブロックgap=2で偶発mergeなし。"
  - type: extends
    target: K2318
    note: "pair_push_family.pyのMP/Dom/Oracle/sym_apply_poly機構をそのまま再利用。Jは4変数MP(m,a,k,ρ)で積kaを含む多項式状態、Nはm/2の分数係数MPで運用。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/scripts/l3_spor_j.py
    role: verifier
    note: "J族証明スクリプト（SPOR_J_OK checks=24、2回実行byte-identical）。Q1: L1a/L1b/L2b/L2a補題チェイン（全ステップvalid・sym_apply精確・inc≥4・oracle決定domain）。Q2: seed/final seam。Q3: inc多項式恒等式。Q4: worst-case domain含意。Q5: 具象リプレイ320ケース0 bad。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/scripts/l3_spor_n.py
    role: verifier
    note: "N族証明スクリプト（SPOR_N_OK checks=22、2回実行byte-identical）。R1: seed00/seed01/first/first-m4/OfEf/EfOf/EfOt/OtEtの8補題。R2: final seam。R3: inc恒等式4m²+4m。R4: loop range==lemma domain（mの多項式恒等式）。R5: 偶数m∈[4,80]全39ケース0 bad。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/output/j-log.json
    role: log
    note: "J機械ログ（checks計数・P5グリッド計数・inc閉形式の文字列表現）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/output/n-log.json
    role: log
    note: "N機械ログ（checks計数・R5グリッド計数・inc閉形式4m^2+4m）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/output/j-run1.log
    role: log
    note: "J実行ログ1回目（j-run2.logとbyte-identical）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/output/j-run2.log
    role: log
    note: "J実行ログ2回目。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/output/n-run1.log
    role: log
    note: "N実行ログ1回目（n-run2.logとbyte-identical）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/output/n-run2.log
    role: log
    note: "N実行ログ2回目。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/README.md
    role: manifest
    note: "キットREADME（J相分解・N偶奇ペア分解の構造解説・inc閉形式・チェック結果・再現手順・認識状態）。MANIFEST-sha256同梱。"
