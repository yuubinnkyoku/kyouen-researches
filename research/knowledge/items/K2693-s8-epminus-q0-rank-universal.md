---
id: K2693
title: "定理 R16-18-UNIV (s=8 ep<0 で q0 rank = 16/17/18 exactly) [PROVED]: 22 点盤面 C(22,5)=26,334 集合 × φ∈(π/17,π/16) 全窓を 2 段階厳密認証 (strip: 右端 φ0=π/16 への左からの Q(α) 正確テイラー C0..C3、α=2cos(π/8)=√(2+√2)、共通分母 F4 体演算で ε0>0 を全タスクで保証、noStrip 0。interior: 2^256 scaled BigInt 区間演算 + Maclaurin 剰余つき厳密区間 + π=4(atan(1/2)+atan(1/3)) 区間 + 適応分割木 depth≤46)。box_q0 未満の達成 box 値は 17 形式に完全決定: 常時 15 値 {f10f6=f10−f6, minV=g6−f6=2cos6φ, X=g8−f4, Y=f10−f4, far=g6−f4, apex2=f4+g4=2sin4φ, sr2=g4−f4, Ef8=f8−f2, Eg8=g8−f2, crossG=g10+1, Gg2=g2+f6, apexB=f6+g6, near=f10−f2, sr1=g2−f2=2cos2φ, Gg6=g6−f2} + 条件付き 2 値 candA=g4+f6 (φ<φ1 側のみ box_q0 未満), crossF=f8+1 (φ<φ3 側のみ)。rank は 3 相位: 16 (φ1<φ<π/16) / 17 (φ3<φ<φ1) / 18 (π/17<φ<φ3)。交差 t=cot φ (float 参考): t1≈5.174450 (candA×boxq0, h1'=19.7>0), t3≈5.235481 (crossF×boxq0) は導関数全区間符号認証 + 端点符号で窓内にちょうど 1 本、t1<t3 で相位はこの順。ほか窓内交差 4 本 (far×apex2 t2≈5.230445 = K2689 ρ₈, Gg6×candA t4≈5.242821, Gg6×crossF t5≈5.331235, sr1×candA / sr2×Ef8 t6≈5.340987 同一根候補) は窓を 6 pin + 6 領域 (A..F) に分割して処理。達成値総数 (box_q0 上下含む distinct) は全 φ で 45 不変。D=g6−g10 は窓内不達成 (D<f10f6≤box 全集合)。gap カスケード 58 条件 (グローバル 16 + 領域 22 + pin 20) × 6,526 型 + 396 ACH (常時 372 + candA extra 24 は高 φ 側 (t<t_c∈(5.147,5.149)) のみ達成で実現区間 [0.19228,π/16) のみ認証) + 75 区別不等式 = fail 0 (428,114 ノード、~18 s、決定性 2 回 byte 一致)。s=6 (K2692) からの一般化知見: (i) 順序交差ペアの両方を達成する型 (box=max(v,w)) のための LEOR 分岐 (per-pair 選言 box≤max(v,w)、恒等 pair は nodeCertLE で交差点含むノードでも認証可)、(ii) 設計則「GE 境界は順序反転し得る相手を全て含めた min にする」(G-6=GE sr2 は sr2×Ef8 交差の Ef8<sr2 側で Ef8 達成型 {2,6,10,14,19} (pair cv が Ef8 と同一) を誤排除し偽、G-7=GE min(sr2,Ef8) が正)、(iii) pin 辺端マグニチュード保証 (二分 2^-50 後 |h(edge)|≥2^-40 になるまで STEP 2^-41 で辺拡張、辺端精度問題を一挙解決)、(iv) 部分窓達成族は rank 計算に寄与しない (全窓達成族のみで rank が確定)。polyid 58 恒等式 (点座標 40 + 値 16 + K2689 cross-ref far−apex2=2N²A(A+B)R, R=A⁴−4A³B−6A²B²−4AB³+9B⁴)、enum 166 spot (B=40) below-set 3 種のみ・rank 16=80/17=32/18=54・per-spot mismatch 0・達成値総数 45 不変、sweep 360 spot (B=60) fail 0、独立 float xcheck X1-X6 ALL PASS (spot 照合 rel err 7.7e-15、交差 7 本精密化・pin 包含・順序鎖 4000 サンプル min margin 4.1e-6・rank 相位 4000 サンプル・enum 整合 163 spot)。addendum T1/T3-IRR + T6-COINCIDENCE + P2-FACT: 交差 7 本を P_h(t)=(1+t²)^5·h ∈ Z[t] (deg≤10) に整数多項式化し P_h(A/B)·B^10 === ゲーム整数差を 15 spot×7 本で exact 一致 (105/105)。有理根定理で t1, t3 は無理数 [PROVED] (候補 12/8 個全部非根) ⟹ rank 二分法 (16⟺A/B>t1, 17⟺t3<A/B<t1, 18⟺A/B<t3) が全有理 spot で total。t1∈(5174450414008540,5174450414008541)·10⁻¹⁵、t3∈(5235481030174335,5235481030174336)·10⁻¹⁵ (厳密 BigInt 二分)。P6a と P6b は因数分解 P6a=−2(1+t)(1+t²)g66, P6b=+2(1−t)(t²+4t+1)g66 (g66=2−t−6t²−3t³−2t⁴−3t⁵+6t⁶−t⁷, deg 7, 係数比較 exact) を持ち、2 項線形恒等式 (1−t)(t²+4t+1)(sr1−candA)+(1+t)(1+t²)(sr2−Ef8)≡0 により比が窓内で有限非ゼロ ⟹ sr1×candA 交差と sr2×Ef8 交差はちょうど一致 (t6a=t6b=t6∈(5340987184123465,5340987184123466)·10⁻¹⁵、t6 も無理数、既約形は共通 5 次因子 ĝ66=2−t−8t²−2t³+6t⁴−t⁵) [PROVED] — pairwise gcd 表 (21 ペア) で実根を共有する組はこの組のみ (ほかは (1+t²) 分母芸術と窓外有理根 t∈{0,±1})、certify のマージ pin P6 は過大近似でなかった。P2=2t(t+1)(1+t²)²R(t), R=t⁴−4t³−6t²−4t+9 が exact 恒等式として K2689 の ρ₈ 閾値斉次式を再導出、R の有理根なし ⟹ ρ₈=t2 も無理数"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s8-special
- machine-certification
- interval-arithmetic
- rational-spot
- phase-transition
- window-degenerate-endpoint
- gap-cascade
- leor-branch
relations:
- type: extends
  target: K2692
  note: R89-UNIV (s=6 ep<0 rank = 8/9 exactly) の s=8 拡張。gap カスケード + 2 段階認証 (strip + interior) + 交差による rank 相位の枠組を踏襲し、窓内交差 1 本→6 本・rank 2 相位→3 相位へ一般化。LEOR 分岐・GE min 設計則・pin 辺端拡張は s=6 では不要だった新機構で、s≥10 の rank 全称化に必須の部品
- type: related
  target: K2689
  note: 第五値法則 s=8 ep<0 第五値 = min(far, apex2) と半代数的閾値 far−apex2 = 2N²A(A+B)R (正根 ρ₈≈5.2304) を本項の crossed(far,apex2) 条件・領域 B でそのまま使用。R 多項式は polyid で cross-ref 認証 (58 恒等式の一部)
- type: related
  target: K2688
  note: 第四値法則の s=8 ep<0 整数形 Fourth = [Im−Re](z^{s+2}) − N³[Im−Re](z^{s−4}) が named 値 Y = f10−f4 に一致 (polyid 照合)。Y 族が below-set 内のどこに位置するかを本項で確定
- type: related
  target: K2690
  note: FOURTH-univ (q0 rank ≥ 5, 全偶数 s≥8 両分岐) の s=8 ep<0 sharp 版として rank = 16/17/18 exactly を確定。下界 5 から exactly への最初の s=8 完成例
- type: related
  target: K2686
  note: F4RANK (q0 族は F4 族に厳密に勝る)・第二値法則と合わせ、q0 族が勝者にも第二値にもならない系の s=8 ep<0 側の rank 構造を本項で完成
artifacts:
- path: research/experiments/s8epminus-rank-0500z-20261220/proof.md
  role: proof
  note: §0 主張 (below-set 17 形式・rank 3 相位・達成値総数 45・D 不達成)、§1 盤面 22 点と 11 原子、§2 境界閉形式 19 named 値 (係数ベクトル表)、§3 窓 (π/17,π/16) と Q(α) 境界、§4 交差 7 本と 6 pin + 6 領域分割、§5 領域別値順序、§6 gap カスケード 58 条件と G-6 削除の記録、§7 達成 396 族と区別 75 本、§8 2 段階認証、§9 rank 相位の導出、§10 機械検証表、§11 s=6 との差分 (構造的知見 5 点)、§12 慣例開示
- path: research/experiments/s8epminus-rank-0500z-20261220/s8cert.js
  role: verifier
  note: selftest / polyid / enum / sweep / certify の 5 モード。certify は 58 条件×6,526 型 + 396 ACH + 75 ineq の strip + interval 全称認証 (428,114 ノード、~18 s、fail 0)。決定性 2 回 byte 一致 (elapsedMs 除く)
- path: research/experiments/s8epminus-rank-0500z-20261220/s8core.js
  role: verifier
  note: 区間演算コア (2^256 scaled BigInt、Maclaurin 剰余、F4 体演算、exprMagAtPoint、pin 辺端拡張 bisectPin)
- path: research/experiments/s8epminus-rank-0500z-20261220/xcheck.js
  role: verifier
  note: 独立 float 経路 X1-X6 (certify に非依存)。X1 spot 照合 (rel err 7.7e-15)、X2 交差 7 本精密化、X3 pin 包含、X4 順序鎖 4000 サンプル、X5 rank 相位 4000 サンプル、X6 enum below-set 整合。ALL PASS
- path: research/experiments/s8epminus-rank-0500z-20261220/model.js
  role: verifier
  note: 盤面生成 model_points(5,A,B) (0330z R89-UNIV kit と同一ファイル)
- path: research/experiments/s8epminus-rank-0500z-20261220/outputs/s8-certify.json
  role: certificate
  note: 58 条件 fail 0、endpoints OK、pins (hex 区間) / regions 記録、ACH 396 (extra 24 は実現区間つき)、ineq 75、mono 7、ノード 428,114
- path: research/experiments/s8epminus-rank-0500z-20261220/outputs/s8-enum.json
  role: certificate
  note: B=40 166 spot 完全列挙。per-spot mismatch 0、below-set 3 種、rank 16=80/17=32/18=54、distinct=45 不変 [COMPUTED]
- path: research/experiments/s8epminus-rank-0500z-20261220/outputs/s8-sweep.json
  role: certificate
  note: B=60 360 spot 族達成検査 fail 0 (族 box === 整数形 BigInt、candA extra は t<5.14 達成必須 / t>5.16 不達成必須)
- path: research/experiments/s8epminus-rank-0500z-20261220/outputs/s8-xcheck.json
  role: certificate
  note: X1-X6 ALL PASS、交差 float 値 (h1..h6) 記録
- path: research/experiments/s8epminus-rank-0500z-20261220/README.md
  role: doc
  note: 再現手順 (node s8cert.js selftest/polyid/enum 40/sweep 60/certify + node xcheck.js) と主な数値
- path: research/experiments/s8epminus-rank-0500z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/experiments/s8epminus-rank-0500z-20261220/addendum-tstar8.md
  role: proof
  note: 補題 T1/T3-IRR (t1, t3 無理数、rank 二分法 total)、T6-COINCIDENCE (sr1×candA / sr2×Ef8 交差の一致、機構は 2 項線形恒等式と因数分解 P6a=−2(1+t)(1+t²)g66 / P6b=2(1−t)(t²+4t+1)g66)、T6-UNIQUE (pairwise gcd で実根共有はこの組のみ)、P2-FACT (K2689 ρ₈ 閾値の t 多項式再導出、ρ₈ 無理数)。§1 定式化 (P_h(A/B)·B^10 === ゲーム整数差)、§2-§4 各補題、§5 慣例開示
- path: research/experiments/s8epminus-rank-0500z-20261220/tstar8.js
  role: verifier
  note: 交差 7 本の記号導出 ((t+i)^{2r} 展開) + float 照合 + 15 spot×7 本 exact ゲーム整数形照合 + 有理根定理 (候補全数評価) + 厳密 BigInt 二分 (10^15 スケール) + primitive PRS gcd・因数分解・2 項線形恒等式・既約形・pairwise gcd 表 (21 ペア) + P2 因数分解照合、allOK
- path: research/experiments/s8epminus-rank-0500z-20261220/outputs/s8-tstar8.json
  role: certificate
  note: allOK true。全 7 本の整数係数、有理根評価結果 (h1/h3/h5: なし、h2: {0,−1}、h4: {1}、h6a: {−1}、h6b: {1}、いずれも窓外)、二分隔離区間、gcd_h6a_h6b (deg 7, divides both, 窓内根)、P2 因数分解一致
- path: research/log/2026-12-20-s8epminus-rank-0500z.md
  role: log
  note: 発見順 (explore→polyid→enum→sweep→certify 219 失敗→0)、バグ 6 件 (pin 辺端・LEOR・G-6 偽条件・領域 A touches・ach-extra 区間・enum 名前正規化) の記録、次回レジューム候補
