---
id: K2694
title: "定理 R12-UNIV (s=8 ep>0 で q0 rank = 12 exactly) [PROVED]: 22 点盤面 C(22,5)=26,334 集合 × φ∈(π/16,π/15] 全窓を 2 段階厳密認証 (strip: 左端 φ0=π/16 への右からの Q(√2,β) 正確テイラー C0..C3、β=√(2−√2)、4 次体演算 (基底 {1,√2,β,β√2}、厳密ゼロ=係数ゼロ、符号=適応精度区間 256→2048 bit) で ε0>0 を全タスクで保証、noStrip 0。interior: 2^256 scaled BigInt 区間演算 + Maclaurin 剰余つき厳密区間 + π=4(atan(1/2)+atan(1/3)) 区間 + 共有適応分割木 depth≤12)。box_q0 未満の達成 box 値は exactly 11 値に完全決定 (spot 不変): {D=g6−g10=2sin2φ·f8 (SHARP-core analog), minV=f10−g10=−2cos10φ, F4=f8−f4=2sin2φ·g6, far=g6−f4, near=f10−f4, mv2=g4−f4=2cos4φ, apex2=f4+g4=2sin4φ, cross=g8−f2, crossF=f8−f2, cf2=f6+1, X=g2+g10=2cos4φ·g6}。値鎖 D<minV<F4<far<near<mv2<min(apex2,cross)<max(apex2,cross)<crossF<cf2<X<boxq0、窓内交差は apex2×cross の 1 本のみ (h:=cross−apex2 は全窓厳密単調減少 h'<0、h(π/16)>0、h(π/15)<0 ⟹ 交差 φ* は窓内にちょうど 1 つ)。rank(box_q0)=12 exactly は全窓一様 (相位遷移なし — 交差は両値とも boxq0 未満なので rank に影響しない)。達成値総数 (boxq0 上下含む distinct) は全 φ で 45 不変。D は達成値の大域最小 (A0: box≥D 全集合)。左端 φ0=π/16 (8φ0=π/2) は退化点で縮退群 {D,minV}=β, {far,near}=g6, {mv2,apex2}=√2, {cross,crossF,cf2}=1−f2(φ0), {X,boxq0}=g2+f6 を持ち、6 本の区別不等式 (minV>D, near>far, apex2>mv2, crossF>cross, cf2>crossF, boxq0>X) は C0=0∧C1>0 のテイラーで処理 (C1 = 8β√2, 8√2, 16, 8(g2−1), 4β√2)。gap カスケード 13 条件 (A0..A5 標準 + S1..S4 順序非依存 3 項選言 + A9..A11) × 6,526 signature 型 (26,334 集合から dedupe、K2693 の ep− 盤面と同一型数で相互検証) + ACH 144 族 (D:4,minV:8,F4:4,far:16,near:40,mv2:40,apex2:2,cross:4,crossF:16,cf2:4,X:4,boxq0:2、全族が恒等 pair を含む) + 区別 12 = fail 0 (98,194 ノード、~4 秒、決定性 2 回 byte 一致)。構造恒等式 minV−D = near−far = −2Re(z⁸)(A²−B²−2AB) (EMIRROR 整合、polyid 認証): ep 符号そのもの (Re(z⁸)) が両差に比例するため ep+ 窓での値鎖 D<minV が導関数レベルで保証される。addendum T*-IRR + NO-TIE: 交差 t*=cot φ* の整数多項式 P_h(t)=(1+t²)^5·h = 2t(t−1)q8(t)、q8=t⁸−12t⁶−48t⁵−26t⁴−32t³−12t²+16t+1 は有理根なし (候補 ±1 がともに非根、q8(1)=−112, q8(−1)=16) ⟹ t*∈(24/5,29/6) (spot (24,5) h<0 / (29,6) h>0 の BigInt 挟み込み、float 参考値 ≈4.831888995) は無理数 [PROVED]、P_h の有理根は {0,1} (8φ≡0 mod π/2 の自明交差、窓外) のみ ⟹ 有理 spot では常に cross≠apex2 (11 値は常に distinct) [PROVED]。polyid 49 恒等式 (点座標 rung 40 + 値 collapse 9: D=2Im(z²)IMRE8, minV=−2Re(z¹⁰), F4=4AB·N·RP6 (K2686 形), mv2=2N³Re(z⁴), apex2=2N³Im(z⁴), X=2Re(z⁴)RP6 (K2687 形), boxq0=2Im(z¹⁰) (K2685), EMIRROR, minV−D=near−far)、enum 150 spot (B=40) below-set=11 値の BigInt 整数形全一致・FAM 完全一致・rank12 150/150・値鎖 150/150・達成値総数 45 不変・fail 0、sweep 350 spot (B=60) 族 box5===整数形 fail 0・交差内部性 (crossAbove 208/crossBelow 142)、独立 float xcheck (grid 2^17 点 + 150 spot、13 条件 + 12 区別 + h'<0 + 主張 box<boxq0⟹box∈11値±1e-9) viol=0"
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
- window-degenerate-endpoint
- gap-cascade
- quartic-field-strip
relations:
- type: extends
  target: K2692
  note: R89-UNIV (s=6 ep− rank = 8/9 exactly) の枠組 (2 段階認証 strip+interior、gap カスケード、ACH、区別不等式) の s=8 ep+ への適用。交差 1 本の場合の順序非依存 3 項選言 S1..S4 は本項の新機構で、K2693 の LEOR + 部分窓分割 (交差 7 本対応) より軽量
- type: related
  target: K2693
  note: s=8 の相補側 (ep−, φ∈(π/17,π/16), rank = 16/17/18 の 3 相位) と対をなす。ep+ 側は below-set 11 値・交差 1 本・rank 一様 12 で、条件付き達成値 (ep− の candA/crossF 型) が存在しない。signature 型数 6,526 が両 kit で一致 (盤面同一) — 相互検証
- type: related
  target: K2690
  note: FOURTH-univ (q0 rank ≥ 5, 全偶数 s≥8 両分岐) の s=8 ep+ sharp 版として rank = 12 exactly を確定。near = f10−f4 が第四値整数形 [Im−Re](z^{s+2}) − N³[Im−Re](z^{s−4}) に一致
- type: related
  target: K2689
  note: named 値整数形・第五値法則の s=8 ep+ 側構造。far=g6−f4, apex2=f4+g4 の整数形を本項の値鎖で位置確定
- type: related
  target: K2686
  note: F4RANK・第二値法則 (F4 = 4AB·N·RP6) の s=8 ep+ での再確認 (polyid 49 恒等式に含む)
- type: related
  target: K2685
  note: QG 整数形 boxq0 = 2Im(z^{s+2}) の s=8 実装 (boxq0 = 2Im(z¹⁰))、rank 対象の被計測値
- type: related
  target: K2687
  note: X 値 (g2+g10 = 2cos4φ·g6 = 2Re(z⁴)·RP6) の X-collapse 整数形を s=8 ep+ 値鎖の boxq0 直下に位置確定
- type: related
  target: K2681
  note: ep+ 側 SHARP-core (s=6 ep+ rank4) の s=8 analog: D = g6−g10 = 2sin2φ·f8 が達成値の大域最小 (A0) かつ値鎖の左端
artifacts:
- path: research/experiments/s8epplus-rank12-0540z-20261220/proof.md
  role: proof
  note: §0 主張 (11 値・rank 12 一様・交差 1 本・達成値総数 45・t* 無理数)、§1 盤面、§2 境界閉形式 12 named 値 (trig + 整数形表)、§3 窓と左端退化 (Q(√2,β) 縮退群 5 つ)、§4 交差 (T*-IRR/N0-TIE 導出)、§5 gap カスケード 13 条件と S1..S4 の導出 (box<boxq0∧box∉V→矛盾のカスケード証明)、§6 FAM 144 + 区別 12、§7 2 段階認証 (epsbar 2.769e-4、決定性)、§8 rank 導出、§9 機械検証表、§10 s=6/s=8ep− との差分 (構造的知見 5 点)、§11 慣例開示
- path: research/experiments/s8epplus-rank12-0540z-20261220/r12cert.js
  role: verifier
  note: enum / sweep / polyid / certify の 4 モード。certify は 13 条件×6,526 型 + ACH 144 + 区別 12 + h 認証 (単調減少・端符号・括り込み) の strip + interior 全称認証 (98,194 ノード、~4 秒、fail 0)。決定性 2 回 byte 一致。Q(√2,β) 4 次体演算 (基底掛け算表 MT、isqrt、適応精度符号判定) 内蔵
- path: research/experiments/s8epplus-rank12-0540z-20261220/tstar8p.js
  role: verifier
  note: P_h(t) = 2t(t−1)q8(t) の記号導出 (z^k binom 展開) + 15 spot ゲーム整数 exact 照合 + 因数分解係数比較 + 有理根定理 (q8 候補 ±1 全数評価) + 挟み込み spot 述語 BigInt 検証 + float 二分参考値
- path: research/experiments/s8epplus-rank12-0540z-20261220/xcheck8.js
  role: verifier
  note: 独立 float 経路 (certify に非依存)。grid 2^17 点 + 150 spot で 13 条件 + 12 区別 + h'<0 (数値微分) + 主張 (box<boxq0 ⟹ box∈11 値 ±1e-9) を全数チェック、viol=0
- path: research/experiments/s8epplus-rank12-0540z-20261220/addendum-tstar8p.md
  role: proof
  note: T*-IRR (q8 有理根なし ⟹ t* 無理数)、NO-TIE (P_h 有理根 {0,1} ⟹ 有理 spot で cross≠apex2)、2t(t−1) 自明根の構造 (8φ≡0 mod π/2)、K2693 rank 二分法との対比
- path: research/experiments/s8epplus-rank12-0540z-20261220/model.js
  role: verifier
  note: 盤面生成 model_points(5,A,B) (0330z R89-UNIV kit と同一ファイル)
- path: research/experiments/s8epplus-rank12-0540z-20261220/outputs/r12-certify.json
  role: certificate
  note: allOK true。gap 84,838 OK / ACH 144 OK / achIdentityAllPresent / distIneqs 12/12 (6 本 C0=0,C1>0 strip) / hMonoNeg+hLeftPos+hRightNeg+hLeftSign=1 / tstar bracket (24/5, 29/6) / epsbar・maxDepth 12・ノード 98,194 記録
- path: research/experiments/s8epplus-rank12-0540z-20261220/outputs/r12-enum.json
  role: certificate
  note: B=40 150 spot 完全列挙。valsOK (below = 11 値 BigInt 整数形) 150/150、achOK (FAM 12 族完全一致) 150/150、rank12 150/150、orderOK (値鎖) 150/150、dMinOK 150/150、total45 150/150 [COMPUTED]
- path: research/experiments/s8epplus-rank12-0540z-20261220/outputs/r12-sweep.json
  role: certificate
  note: B=60 350 spot 族達成検査 fail 0 (族 box5 === 整数形 BigInt)、値鎖 350/350、crossAbove 208 / crossBelow 142 (交差の内部性)
- path: research/experiments/s8epplus-rank12-0540z-20261220/outputs/r12-polyid.json
  role: certificate
  note: 49 恒等式 allOK (rung 40 + collapse 9)
- path: research/experiments/s8epplus-rank12-0540z-20261220/outputs/r12-tstar8p.json
  role: certificate
  note: allOK true。P_h 係数 (t^0..t^10)、q8 係数、q8(1)=−112/q8(−1)=16、15 spot 照合、括り込み (24/5, 29/6)、TstarIRR + NoTie true
- path: research/experiments/s8epplus-rank12-0540z-20261220/outputs/r12-xcheck.json
  role: certificate
  note: 独立 float xcheck viol=0 (grid 2^17 + 150 spot)
- path: research/experiments/s8epplus-rank12-0540z-20261220/README.md
  role: doc
  note: 再現手順 (node r12cert.js polyid/enum/sweep/certify ×2 + tstar8p.js + xcheck8.js) と主な数値、s=8 両側対照表 (ep+ vs ep−)
- path: research/experiments/s8epplus-rank12-0540z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-s8epplus-rank12-0540z.md
  role: log
  note: 発見順 (explore→polyid→enum→sweep→certify)、バグ 3 件 (c8 構成誤り・FAM mv2 転写漏れ・t* 挟み込み符号逆) の記録、次回レジューム候補 (s=10 両側・交差多項式の s 一般化)
