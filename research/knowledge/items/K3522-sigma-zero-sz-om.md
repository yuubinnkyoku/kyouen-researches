---
id: K3522
title: "SIGMA-ZERO同値 (SZ): has-1・s偶の行s-2零値が行s-3の1回避と同値 (全称proved)・ODD-MIRROR (OM): s奇のrho遠方一様1がsigma零回避と同値 (全称proved)・far-2個数の行s-1等価形 (proved)・P5/P6/T1非一様点の全1族局在 (s<=18完全)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "SIGMA-ZERO EQUIVALENCE (2026-12-27 0845z, PROVED universal by assembly): for EVERY multiset X with 1 in X, |X|>=2, s=sum(X) EVEN, s>=4, and every R>=s: H(R;X;s-2)=0 <=> H(R-1;X;s-3)<>1. Proof: sigma(R)=mex{A-children, B-child, C-child}; A-child (x>=2 -> x-1) is the rho-row (z=(s-1)-1) of a has-1 odd family X' and is <>0 for u=R-1>=s-1 by K3520 OE+FE (row s'=PM => rho avoidance, proved); B-child (remove 1) is the pre-merge row of Y=X\\\\{1} at z=s-1=sum(Y): ones>=2 => =PM(s-1,.) exactly (PM-EXACT-IF-1, K3520/K3521 proved) with PM in {2,1} for t>=s-1; ones=1 => 1-free pre-merge, <>0 for t>=s-1 by K3511 Theorem F (far-zone, unconditional since MERGE-GENERAL) + PM-NEAR at t=s-1; C-child = 1 XOR tau(R-1). mex=0 iff 0 not in child set iff tau(R-1)<>1 (all-ones: A vacuous, B via PM-EXACT). COROLLARY (single-condition chain): sigma-uniform-0 <=> tau-avoid-1, and tau-avoid-1 ALONE (no masking conjuncts) implies rho-uniform-0 for u>=s+1 via the proved uniform formula rho(u)=mex{1,1 XOR sigma(u-1)} - sharpening K3521 report 5.5's three-conjunct reduction (sigma(v)=1 <=> tau(v-1)=1 AND all-A<>1 AND B=2): the A/B non-vanishing is proved, so the whole P5/P6 observation family reduces to the single open statement tau(R)<>1 (R>=s-1, non-all-ones has-1, s even). ODD-MIRROR (PROVED universal): for s=sum(X) ODD, s>=5, 1 in X, |X|>=2, every t>=s+2: H(t;X;s-1) in {1,2} and =2 iff H(t-1;X;s-2)=0. Proof: HR collapse (unconditional: A=PM(s-1,t-1)=0 for t-1>s=M(q(s)), B=c_s(t-1)=v(s-1,s,t-1)=0 far (x=s-1 even, m=q(x)=s-2), C=1 XOR sigma(t-1); rho=mex{0,1 XOR sigma} = 2 iff sigma(t-1)=0 else 1). COROLLARY: s-odd rho-uniform-1 (t>=s+2) <=> sigma-avoid-0 (u>=s+1). COUNT-EQUIVALENCE (proved via K3511 Theorem F): for 1-free X, far2count(X) = #{u in [s+1,2s+n-3] : H(u;X;s-1)=(s-1)%2} (tails by K1312 T-CSUM); the K3511 count-rule conjecture K=floor((min+s%2-1)/2) is EQUIVALENT to 'row s-1 takes the value (s-1)%2 exactly K times in the far window'; machine-confirmed on ALL 367 1-free families s<=18 (identity + rule, 0 mismatch). CONDITIONAL PROPOSITION (hand): K3513 ZSTAR-2M row-(s-1) collapse for a mixed 1-free X + K3512 (two-token count, proved) => K(X)=floor((m+s%2-1)/2) for that X (Z0-forms trivial; all-equal families need a separate route). ALL-ONES-ONLY EXCEPTIONS (census, complete): s even <=18 (+s=20 spot): sigma=2 in the far region occurs ONLY for all-ones (1^k) at R=s+3 (8 points + the 9th at the s=20 spot, reconciling K3521 P6 census {0:15078,2:9}); hence by SZ tau=1 only at all-ones R=s+2, and tau-avoid-1 holds for ALL non-all-ones has-1 s-even families s<=18 complete (extends K3521's remaining-class s=6..14 census to the full non-all-ones class). s odd <=17 (+s=19 spot): rho=2 only for all-ones at t=s+2 (7+1 points); non-all-ones rho-uniform-1; sigma(s)=2 and rho(s+1)=1 for ALL has-1 s-odd families (s<=17 complete; special form mex{0,2,3}=1). All exception values match K3509 CF (proved) exactly (A1 cross, k=2..20, rows s-3/s-2/s-1). K3521 report 5.5 prose note: the s-odd non-uniform points are the sigma(t-1)=0 points (C-child 1 XOR sigma = 1), machine-settled by OM (9,636 pts bad 0). Machine: 53,094 pts bad 0 (S1 SZ 14,794 / S2 localization 14,794 / O1 OM 9,636 / O2 9,636 / C1 367 fams / A1 CF 2,427), tamper 5/5 detected (1,629/5/121/5/927), independent Python 3,566 pts bad 0, deterministic byte-identical audit"
relations:
- type: extends
  target: K3521
  note: §5.5の3条件還元 (sigma=1 ⟺ tau=1∧A≠1∧B=2) をSZで単一条件化 (tau-avoid-1のみでsigma≡0→rho≡0)。P5/P6/T1非一様点を全1族明示点に局在 (9点=s=4..18+s=20spot全1族)
- type: depends_on
  target: K3520
  note: 定理OE/FE (rho回避・proved) がSZのA子非零の根拠。補題HR (無条件化) がOMの崩壊式
- type: depends_on
  target: K3511
  note: 定理F (far-zone・無条件化) がSZのones=1 B子非零と個数等価形の根拠。個数規則予想の行s-1等価形を導出
- type: depends_on
  target: K3519
  note: 定理U (窓端値)・PM-NEAR・MERGE-GENERAL (c_s/B子) が組み立て部品
- type: depends_on
  target: K3509
  note: 全1族CF (proved) が例外点の正体 (A1照合 k=2..20)
- type: related
  target: K3513
  note: ZSTAR-2M + K3512 ⟹ 混合1-free族の個数規則 (条件付き命題)。全等族は別路線
- type: related
  target: K3515
  note: tau-avoid-1 (行s-3) は非全1族でs<=18完全成立を機械確定。全称証明はband-edge (K3515/K3516) 領域の残作業
artifacts:
- path: research/experiments/sigma-zero-sz-om-0845z-20261227/verify.js
  role: verifier
  note: 主検証器 (S1/S2/O1/O2/C1/A1/TAMPL・fail-closed・決定的)。53,094点 bad 0・改ざん5種全検知
- path: research/experiments/sigma-zero-sz-om-0845z-20261227/report.md
  role: proof
  note: 正本記録 (定理SZ/OM手証明・個数等価形・条件付き命題・census・限界)
- path: research/experiments/sigma-zero-sz-om-0845z-20261227/output/audit.json
  role: data
  note: 実測値正本 (ALL-PASS・2回実行byte-identical・sha256 fa8c5984...)
- path: research/experiments/sigma-zero-sz-om-0845z-20261227/xcheck.py
  role: verifier
  note: 独立Python交差検証 (別コード経路・生再帰)。3,566点 bad 0
- path: research/experiments/sigma-zero-sz-om-0845z-20261227/output/xcheck.txt
  role: data
  note: Python交差検証正本
- path: research/experiments/sigma-zero-sz-om-0845z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (出版ピンとsha256一致 865b2f71...)
- path: research/experiments/sigma-zero-sz-om-0845z-20261227/vtoken.js
  role: verifier
  note: K0832単一トークン閉形式vの転写 (出版ピンとsha256一致 0be18a3d...)
- path: research/experiments/sigma-zero-sz-om-0845z-20261227/cf.js
  role: verifier
  note: K3509全1族CF (K3511キットとsha256一致 cc006de0...)
- path: research/experiments/sigma-zero-sz-om-0845z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/log/2026-12-27-sigma-zero-sz-om.md
  role: log
  note: 実行記録 (探索経緯・K3511 R/F再発見の重複回避lesson・次課題)
scope: >-
  κ=1残余ゲームH(R;X;z)のhas-1族 (1∈X) の行s-2/s--3とs奇の行s-1/s-2の遠方構造に
  関する増分: (1) 定理SZ (s偶・行s-2零値 ⟺ 行s-3の1回避・全称proved)、
  (2) 定理OM (s奇・rho遠方∈{1,2}で2⟺sigma零・全称proved)、(3) 単一条件化された
  観測還元 (tau-avoid-1/sigma-avoid-0のみでP5/P6/T1均一性が従う)、
  (4) far-2個数の行s-1等価形 (proved) とZSTAR+K3512条件付き命題、
  (5) 例外点の全1族局在census (s<=18完全+spot・全1族側はCFでproved)。
  tau-avoid-1/sigma-avoid-0の全称証明 (band-edge構造) は範囲外・次課題。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  機関: node決定的電池 (S1 SZ点別s偶4..18完全14,794点・S2局在14,794点・
  O1 OM点別s奇5..17完全9,636点・O2局在9,636点・C1個数等価形+規則367族0不一致・
  A1全1族CF照合k=2..20行s-3/s-2/s-1+Hraw交差2,427点) 53,094点 bad 0。
  TAMPL 5種全検知 (SZ反転1,629・sigma≡0主張5=全1族例外点ちょうど・等価形偶奇反転
  121族・CF例外点0主張5・OMトリガ反転927)。独立Python (別実装・生再帰)
  3,566点 bad 0 (SZ s偶4..12・OM s奇5..11・等価形s<=12・全1族例外点)。
  決定性: audit.json 2回実行byte-identical (sha256 fa8c5984a9a667c4...)。
  手証明: 定理SZ (A子=FE/OE回避・B子=PM-EXACT (ones>=2) またはK3511F+PM-NEAR
  (ones=1)・C子定義・mex=0⟺0∉子集合)・定理OM (HR崩壊のmex計算)・
  個数等価形 (K3511F+K1312)・条件付き命題 (ZSTAR-2M+K3512)。
  check.py/build.py未実行 (慣例開示)。
---

# SIGMA-ZERO同値・ODD-MIRROR・far-2個数の行s-1等価形 (K3522)

## 命題

**(1) 定理SZ (全称・proved)**: 1∈X・|X|>=2・s=sum(X) 偶・s>=4・R>=s で

  H(R;X;s-2) = 0 ⟺ H(R-1;X;s-3) ≠ 1。

**(2) 定理OM (全称・proved)**: 1∈X・|X|>=2・s 奇・s>=5・t>=s+2 で

  H(t;X;s-1) ∈ {1,2} かつ H(t;X;s-1)=2 ⟺ H(t-1;X;s-2)=0。

**(3) 個数等価形 (proved)**: 1-free X (|X|>=2) の far-2 個数は

  K(X) = #{u ∈ [s+1, 2s+n-3] : H(u;X;s-1) = (s-1)%2}。

個数規則予想 K=floor((min+s%2-1)/2) (K3511) は「行s-1が遠方窓で値 (s-1)%2 を
ちょうど K 回取る」と等価。

## 証明 (組み立て・詳細はreport.md)

- SZ: sigma(R) の A子 (FE/OEで≠0)・B子 (PM-EXACTまたはK3511Fで≠0)・C子=1⊕tau。
  mex=0 ⟺ tau(R-1)≠1。
- OM: HR崩壊 rho(t)=mex{PM(s-1,t-1)=0, c_s(t-1)=0, 1⊕sigma(t-1)} (t>=s+2)。
- 等価形: K3511 定理F (2 ⟺ rho(R-1)=(s-1)%2) を個数に読み替え・tail は K1312。

## 系 (観測の単一条件化)

- s偶: sigma≡0 ⟺ tau-avoid-1。tau-avoid-1 のみで (均一式経由) rho≡0 (u>=s+1)。
  K3521 §5.5 のマスキング条件 (A子=1・B子=1) は不要。
- s奇: rho≡1 (t>=s+2) ⟺ sigma-avoid-0 (u>=s+1)。

## census (完全・s<=18等)

- s偶: sigma=2 は全1族 R=s+3 のみ (8点 + s=20 spot = K3521 P6 の9点と整合)。
  非全1族は sigma≡0・ゆえに (SZで) tau-avoid-1 が非全1族で s<=18 完全成立。
- s奇: rho=2 は全1族 t=s+2 のみ (7点 + s=19 spot)。sigma(s)=2・rho(s+1)=1 は
  s<=17 全 has-1 で成立 (特殊形 mex{0,2,3}=1)。
- 例外点はすべて K3509 CF (proved) と一致。

## 残る開放問題

- 非全1族・s偶: tau(R)≠1 (R>=s-1) の全称証明 (band-edge・K3515/K3516領域)。
- 非全1族・s奇: sigma(u)≠0 (u>=s+1) の全称証明。
- 全等族の個数規則・K3516 START RULE全称化。

## 限界

- 標準11×11の空盤・二石rootの値は本結果からは従わずUNKNOWNのまま。
  verdicts不消費・adoption-pending。WIN/LOSS adjudication は chain owner 専権。
- check.py/build.py未実行 (慣例開示)。generated/・README.mdの再生成は統合時に実施。
