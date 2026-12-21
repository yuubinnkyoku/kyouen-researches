---
id: K2692
title: "定理 R89-UNIV (s=6 ep<0 で q0 rank = 8 or 9 exactly) [PROVED]: fifth-0055z の rank ≥ 7 観測 (145 spot) を全有理 spot に全称化。18 点盤面 C(18,5)=8568 集合 × φ∈(π/13,π/12) 全窓を 2 段階厳密認証 (strip: 右端 φ0=π/12 への左からの Q(√3) 正確テイラー C0..C3 + |T''|≤1.42·Σ|c|a² 等で ε0>0 を全 77236 タスクで保証、εbar≈1.0697e-3、noStrip 0。interior: 2^256 scaled BigInt 区間演算 + Maclaurin 剰余つき厳密区間 + π=4(atan(1/2)+atan(1/3)) 区間 + 共有適応分割木 maxDepth 5)。分類は gap カスケード A0 (box≥f8f4 ∀S) + A1..A8 (box≤L∨box≥R 選言、A7 は crossF/boxq0 の 3 項) で box<boxq0 → box∈{f8f4,minV,X,apex2,near,sr1,far,crossF} (8 値)。達成は 124 族集合の恒等式 pair + ∀pairs≤boundary 全窓認証 (f8f4 4/minV 8/X 4/apex2 2/near 16/sr1 8/far 72/crossF 4/boxq0 6)。区別不等式 9 本 D<f8f4<minV<X<apex2<near<sr1<far<crossF, far<boxq0 を窓全体で単独認証。h:=crossF−boxq0 は h'=6g6+8f8+2f2>0 で窓上厳密単調増加、左端 h<0、h(π/12)=2−√3>0 (Q√3 正確) ⟹ 交差 φ* は窓内にちょうど 1 つで rank は φ<φ* で 9、φ>φ* で 8 (相位遷移)。t*=cot φ*∈(3.995,4.000) を境界 spot (799,200) rank8/(4,1) rank9 の BigInt 整数形で挟み込み (float: t*≈3.995001652)。D=g4−g8 は ep<0 で不達成 (D<f8f4≤box ∀S)。境界閉形式 (M=N⁴): f8f4=f8−f4=2sin2φ·g6=[Im−Re](z⁸)−N²[Im−Re](z⁴)、minV=2cos4φ=2N²Re(z⁴)、X=2cos4φ·g2=N[Re+Im](z⁶)−N³[Im−Re](z²)、apex2=2sin4φ=2N²Im(z⁴)、near=f8−f2=[Im−Re](z⁸)−N³[Im−Re](z²)、sr1=2cos2φ=2N³Re(z²)、far=2cos3φ·g1=N²[Re+Im](z⁴)−N³[Im−Re](z²)、crossF=f6+1=N[Im−Re](z⁶)+N⁴、boxq0=g8+g2=[Re+Im](z⁸)+N³(A²−B²+2AB)。polyid 41 恒等式 (整数形 9 + 点座標 32)、enum 158 spot 完全一致 (rank8=131/rank9=27、達成値総数 27 不変)、sweep 357 spot box5===整数形 (BigInt)、独立 float 経路 viol=0、決定性 2 回 byte 一致。addendum T*-IRR: t*=cot φ* は無理数 [PROVED] — P(t):=(1+t²)⁴·h=(−2)t⁸−4t⁷+44t⁶+36t⁵−64t⁴−76t³+20t²+12t+2 ∈ Z[t] の根、有理根定理 (候補 ±1,±2,±1/2 全部非根) で t*∉Q、P′<0 on [3.995,4] (厳密有理区間) + 厳密 BigInt 二分 42 歩で t*∈(3995001651997874,3995001651997875)·10⁻¹⁵、系として全有理 spot で crossF≠boxq0 (合流退化なし) で rank 二分法 (9⟺A/B>t*, 8⟺A/B<t*) が total"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s6-special
- fifth-value
- machine-certification
- interval-arithmetic
- rational-spot
- window-degenerate-endpoint
- phase-transition
relations:
- type: extends
  target: K2691
  note: R4-UNIV (s=6 ep>0 rank = 4 exactly) の ep− 対応。ep+ と ep− で最小達成値の公式が交代 (D=g4−g8 → f8f4=f8−f4) し、rank が 4 から 8/9 へ跳ね上がる非対称を本項で完成
- type: extends
  target: K2681
  note: SHARP-core の s=6 ep− 実例 D(T)=2M sin2φ(cos e+sin e), e=π/2−6φ = M·f8f4 を A0 + f8f4 の 4 集合族として独立再導出 (値も等号族も一致、cited ではなく独立認証)
- type: related
  target: K2686
  note: E1 = near, E2 = F4(ep<0) = far の整数形と一致 (polyid で照合)
- type: related
  target: K2690
  note: X = minV·g(2φ) = 2cos4φ·g2 の整数形と一致 (polyid で照合)
artifacts:
- path: research/experiments/s6rank89-0330z-20261220/proof.md
  role: proof
  note: §0 主張、§1 盤面 18 点原子表 (r4cert と同一)、§2 境界閉形式 9 種 (trig+整数形)、§3 窓 (s=6∧ep− ⟺ φ∈(π/13,π/12))、§4 gap カスケード A0..A8、§5 pair 分解、§6 2 段階認証 (strip 左テイラー + interior)、§7 達成族 124 と区別 9 本、§8 交差 φ* と rank 相位、§9 ep+/ep− 非対称、§10 機械検証、§11 依存、§12 慣例開示
- path: research/experiments/s6rank89-0330z-20261220/r89cert.js
  role: verifier
  note: enum / sweep / polyid / certify の 4 モード。certify は 8568 集合×9 gap + 124 ACH = 77236 タスクの strip + interval 全称認証 (epsbar≈1.0697e-3、maxDepth 5、totalNodes 92668、約 2 分)。決定性 2 回 byte 一致
- path: research/experiments/s6rank89-0330z-20261220/xcheck.js
  role: verifier
  note: 独立 float 経路。A0..A8 + 区別不等式の全数チェック viol=0 (certify と独立のコード経路)
- path: research/experiments/s6rank89-0330z-20261220/outputs/r89-certify.json
  role: certificate
  note: 77236 タスク allOK。taskFail 0、noStrip 0、achIdentityAllPresent true、distIneqs 9/9、hMono/hLeftNeg/hRightPos OK
- path: research/experiments/s6rank89-0330z-20261220/outputs/r89-enum.json
  role: certificate
  note: 158 spot (B≤40, A≤400): valsOK 158/158、族完全一致 158/158、rank8=131/rank9=27、D 不達成 158/158、達成値総数 27×158 (不変) [COMPUTED]
- path: research/experiments/s6rank89-0330z-20261220/outputs/r89-sweep.json
  role: certificate
  note: 357 spot (B≤60, A≤1200): 族 box5===整数形 (BigInt) 357/357、値鎖 357/357、crossBelow=62/crossAbove=295
- path: research/experiments/s6rank89-0330z-20261220/outputs/r89-polyid.json
  role: certificate
  note: 多項式恒等式 41 本 (整数形 9 + 点座標 32) 全部 zero=true
- path: research/experiments/s6rank89-0330z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s6rank89-0330z.md
  role: log
  note: 発見順 (famex→prescan→certify)、バグ 3 件の記録、次回レジューム候補
- path: research/experiments/s6rank89-0330z-20261220/addendum-tstar.md
  role: proof
  note: 補題 T*-IRR。P(t) = (1+t²)⁴·h の整係数導出 (e^{iφ}=(t+i)/√(1+t²) 変換)、P(799/200)>0>P(4)=−398、P′<0 on [3.995,4]、有理根なし ⟹ t* 無理数、厳密二分 15 桁、rank 二分法 total の系
- path: research/experiments/s6rank89-0330z-20261220/tstar.js
  role: verifier
  note: P の記号導出 + float 照合 (t=1..5) + ゲーム整数形との交叉検証 ((799,200),(4,1),(7,2) で sign(crossF−boxq0)=sign(P(A/B))) + 有理根 6 候補 + P′ 区間上界 + 厳密二分 42 歩、allOK
- path: research/experiments/s6rank89-0330z-20261220/outputs/r89-tstar.json
  role: certificate
  note: allOK true、tStarLo/Hi = 3995001651997874/3995001651997875 e-15
