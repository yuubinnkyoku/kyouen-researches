---
id: K3242
title: "grid積テンソルコードの対角シフトXのA/T上Jordan構造の完全決定（任意パリティ・任意k≥2）: 本質的因子の一意性（t_r = B−b_r・essential ⟺ 2b_r > B・高々1個）と非本質的因子のスカラー化（(1+y_s)^{c_s} = 1）によりK3241 open(a)の混合モノミール場合が空疎・e(χ)閉形式（本質的r*存在時 e(χ) = 2^{b*−t*} = 2^{v₂(D)}（あるs≠r*でv_s>0のとき）または⌈v*/2^{t*}⌉（それ以外））・完全ブロックサイズ公式 K_j(χ) = a_j·P − max(0, a_j−v*)·Q（a_j = min(j2^{t*}, 2^{b*})・P = ∏_{s≠r*}2^{b_s}・Q = ∏_{s≠r*}(2^{b_s}−v_s)）・dim ker(π(X)^j | A/T) = Σ_{χ bad, minpoly(λ(χ))=π} K_j(χ)（deg π倍なし・F_q拡大で次元保存）・半単純性判定の修正（本質的因子があっても g_s = 1 (s≠r*) かつ g_{r*}の全因数多重度 ≤ 2^{t*} なら半単純・(3,4),(1,x+1)はg_T = x³+1が無平方）・ジャンプ判定 deg g_T > deg rad(g_T) ⟺ 本質的因子かつe(χ) ≥ 2のbad χ・常にe_π ≤ 2^{v₂(D)}。K3241 open(a)(b)を解決。1533ケース+37機構スポット+3回帰 ALL PASS・決定的・proved"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, tensor-product, diagonal-map, non-coprime, gcd, jordan-block, nilpotent, local-ring, unit, minimal-polynomial, multiplicity, semisimple, essential-factor, frobenius, character, closed-form, even-case, k-factor
aliases: [unique essential factor criterion 2b greater than B, inessential factors act as scalars, mixed monomial case is vacuous, e of chi closed form, jordan block size formula a j P minus max zero a j minus v star Q, kernel dimension formula sum over bad characters no degree factor, semisimplicity criterion corrected essential but semisimple, jump criterion essential and bad chi with e at least two, e pi bounded by 2 to v2 of D, three four one plus x is essential yet squarefree]
relations:
  - type: resolves-open
    target: K3241
    note: "K3241のopen(a)「偶数ケースのe_π閉形式」を解決: e(χ) = 2^{b*−t*}（あるs≠r*でv_s>0）または⌈v*/2^{t*}⌉（v_s = 0 ∀s≠r*・このときv*>0）、e_π = max over bad χ with minpoly(λ(χ)) = π、予想されていた上界e_π ≤ 2^{v₂(D)}を証明（1056ケースでtight・265ケースでstrict below）。open(b)「XのA/T上のJordanブロックサイズ完全決定」を解決: K_j(χ) = a_j·P − max(0, a_j−v*)·Q・dim ker(π(X)^j | A/T) = Σ_{χ bad, minpoly(λ(χ))=π} K_j(χ)（deg π倍なし）。さらにopen(a)で想定された混合モノミール（z₁+z₂+…）場合が空疎であることを特定: 非本質的因子は全χ成分でスカラー化するため"
  - type: related
    target: K3241
    note: "K3241の半単純性の読みを修正・厳密化: 本質的因子の存在だけではg_T ≠ g_charにならない。正しい判定: X半単純 ⟺ [本質的因子なし] または [本質的r*かつg_s = 1 (∀s≠r*) かつg_{r*}の全既約因数の多重度 ≤ 2^{t*}]。最小反例 (3,4),(1,x+1): 本質的 (b* = 2 > B/2 = 1) なのにg_T = x³+1は無平方 (census 77ケースの非自明なessential-but-semisimple)。rad(g_T) = rad(g_char) (K3241 T9) は全パリティでそのまま"
  - type: related
    target: K3238
    note: "μ側の非対称性がテンソル側で定量化された: e_π ≤ 2^{v₂(D)}がtightになり得る条件（あるs≠r*でv_s > 0）とそうでない条件（⌈v*/2^{t*}⌉枝）が完全分離。Dとdim im μ = deg lcm(cof_r)の双対的関係は引き続きopen"
  - type: related
    target: K3240
    note: "輸送フレームワークψ⁻¹(T) = ideal(g_T)・g_T = A/T上のXの最小多項式 (K3241 T3経由) をそのまま使用。direct側はこの最小多項式を独立経路（R → A/Tの核・x安定性・最小次数元・g_T | x^D+1）で再計算し照合"
artifacts:
  - path: research/experiments/grid-jordan-structure-0647z-20261225/scripts/grid_jordan_verify.py
    role: verifier
    note: "1533コードケース（103長さタプル・k=2..5・N≤256・L = ord_{M_odd}(2) ≤ 16・互いに素/全奇数/偶数混在・g = 1・g = x^n+1・最大10スプレッド因数タプル）+37機構スポットχ+3 worked example回帰でALL PASS・stdlibのみ・決定的（再実行でJSON byte-identical・elapsed欄以外）・約5秒・exit 0。direct側は特徴標理論を使わない独立経路: g_TをR → A/Tの核から（x安定性行ごと再検証・最小次数元・g_T | x^D+1・dim ker = N − deg g_T・空核ならg_T = x^N+1）、e_πはg_TのF₂上因数分解（μ_{D'}の根列挙・試除・完全性検証）、Jordanはπ(X)^jの核次元（N≤128・商空間行列を明示構成）。閉形式側: L1本質性・λ(χ)・v_r(π_r)・TB/TC/TA'/TD予測。照合: supp(g_T)（1533）・e_π（2559）・K_j系列（2256・全j = 1..e+1）・半単純（1533）・ジャンプ（1533）・e_π ≤ 2^{v₂(D)}（2559）"
  - path: research/experiments/grid-jordan-structure-0647z-20261225/outputs/grid_jordan_verify.json
    role: data
    note: "コンパクト決定的JSON: 集計stats+failed_cases（0）・class_counts（essential 912・no_essential_even 429・odd 192・trivial_AT 128・essential_semisimple 77）・e_πヒストグラム{2:598, 3:35, 4:359, 5:11, 6:37, 7:3, 8:148, 9:27, 11:5, 13:26, 14:1, 16:58, 18:2, 22:2, 27:2, 32:7}・tight 1056/below 265・ジャンプ759ケースのスリム記録（最初の125件）・essential_semisimple例10件・L1スポット24件・worked examples 3件"
  - path: research/experiments/grid-jordan-structure-0647z-20261225/README.md
    role: proof
    note: "完全証明: L1（本質的因子の一意性: 2b_r > Bは同時に2個成立不能）・L2（非本質的因子のスカラー化: Frobenius (1+y)^{2^t} = 1+y^{2^t}とy^{2^{t}} = 0）・χ成分のS_χ = ideal(∏y_r^{v_r(π_r)})（π(ζ(1+y)) = y·unit・可分性）・TC（K_j = a_j·P − max(0,a_j−v*)·Q: 単項イデアルのモノミアルごと所属判定・他因子指数は動かないことによる正確な数え上げ・ユニットがS_χを保存）・TB（e(χ) = 2^{b*−t*}または⌈v*/2^{t*}⌉・両枝の跳躍計算）・TA'（半単純性判定の修正・(3,4)反例）・TD（ジャンプ判定）・F₂上次元公式（deg π倍なし・スカラー拡大の次元保存）・worked examples 5件（(2,4)→{2,2}・(2,16),(x+1)^13→{7,7,6,6}・(2,24)→e=4・(3,4)→x³+1無平方・(2,2,8)）・not-claimed明記"
  - path: research/experiments/grid-jordan-structure-0647z-20261225/outputs/grid_jordan_verify.log
    role: data
    note: "クリーン実行のstdout（cases=1533 pass=1533 fail=0 jordan_pi=2256 e_pi=2559 l1=37/37 worked=True・RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid-jordan-structure-0647z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid-jordan-structure-0647z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README（L1/L2/TC/TB/TA'/TD/F₂次元公式の完全初等証明。核: t_r = B − b_rなので本質的因子（t_r < b_r ⟺ 2b_r > B）は高々1個、非本質的因子は(1+y_s)^{c_s} = (1+y_s^{2^{t_s}})^{奇数} = 1で全χ成分スカラー化し混合モノミール場合が空疎、本質的成分ではN = X−λ = λ·y^{2^{t*}}·h（h単元）となり、S_χ = ideal(y_{r*}^{v*}∏_{s≠r*}y_s^{v_s})のモノミアル基底でy_{r*}^{a_j}m ∈ S_χをモノミアルごとに数えてK_j = a_j·P − max(0,a_j−v*)·Q、跳躍K_j − K_{j−1}の解析でe(χ) = 2^{b*−t*}（P > Q ⟺ あるv_s > 0）または⌈v*/2^{t*}⌉（P = Q）、v₂(D) = b* − t*でe_π ≤ 2^{v₂(D)}）。機械検証: 1533ケース+2559 e_π+2256 Jordan π+1533半単純/ジャンプ+37機構スポット（非本質的自明性・単元正規形・mult-by-Zのランク = dim ideal(y^{2^{t*}})（2^B ≤ 64））+3 K3241回帰 ALL PASS・決定的（elapsed欄以外byte-identical）・direct側は特徴標を使わない独立線形代数経路。手検証例: (2,4),(x+1,1)→g_T = (x+1)²・ブロック{2,2}、(2,16),(1,(x+1)^13)→g_T = (x+1)^7・ブロック{7,7,6,6}・dim M/S = 26、(2,24),(x+1,1)→e = 4、(3,4),(1,x+1)→g_T = x³+1無平方（本質的なのに半単純・TA'の最小反例）、(2,2,8),(1,1,x+1)→同様にessential-semisimple"
open_questions:
  - "μ側との双対性: dim im μ = deg lcm(cof_r)（K3238/K3241から継承）とD = lcm(n_r/gcd(n_r,c_r))の定量的双対関係。テンソル側のJordan理論に対応するμ側の構造（cofactor側の本質的因子のようなもの）はあるか"
  - "q点版・固定幅盤への接続: 今回のJordan構造は1点格子の積テンソル環の商にかんするもの。q点版の安定化長や一般化盤の解析にこの閉形式が効く条件の特定"
  - "11×11長期レーンへの接続: 円積代数の商の固有値多重度が必要になった場合、TA'/TB/TCにより追加実験なしで閉形式が得られる（記録のみ・未適用）"
date: 2026-12-25
session: 2026-12-25 0647z fastlane
---
