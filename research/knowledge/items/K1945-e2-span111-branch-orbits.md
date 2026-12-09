---
id: K1945
title: "span-111分岐neg(52,29)の軌道解明とE2のrigorous範囲拡張: 基本単位 ε=836977699+2032062√169650 の自己同型作用 (w,r)→(uw+754vr, 225vw+ur) が 225w²−754r²=6561 と積分性を同時保存・既知3メンバーは（符号違いを除き）2軌道に分解（117307/148939はε隣接）・96新点を5重検証（最小新span 157,478,043 = 第4メンバー、K1944未解決②解決）・T6一般補題: 全平方比分岐(p,q)上でdiscは自動完全平方 s=2(w²+1)|p²−q²|/(pq)（420+24点検証）・T7積分性判定式: d2積分 ⟺ (r−3w)|s(w) ∧ (r−3w+s/(r−3w))偶（±両符号同時、rフリップ軌道全滅の解明）・補題 |w|≤2·span, |r|≤span により W=10⁶,R=2×10⁶ センサスはspan≤500,000で完全 → **E2(m)はm≤500,001で厳密**（8.3倍拡張）"
kind: theorem
status: proved
topics: [circle-4, number-theory, pell-equation, generalized-pell, orbit-structure, fundamental-unit, integrality-criterion, census-completeness, 24m]
aliases: [span-111 branch orbits, neg(52,29) fundamental unit, T6 automatic discriminant square, T7 integrality criterion, E2 rigorous range 500001]
relations:
- type: related
  target: K1944
  note: 直接の後続。K1944の未解決②（span-111分岐の第4メンバー予言・検証）を解決。T6/T7はK1944のT2/T3（master方程式・約数対）の補強で、分岐上の点存在条件がd2積分性のみに帰着することを示す。E2(m≤500001)はK1944のm≤60001を同じW=10⁶,R=2×10⁶センサスデータから補題で引き出した8.3倍改善
artifacts:
- path: research/experiments/e2-span111-branch-orbits-20261209/scripts/e2_span111_orbits.js
  role: code
  note: CFによる基本単元計算（u²−169650v²=1）・12符号シード×±ε^k軌道歩行・K1944再構成（disc平方→d2積分→BigInt D=0・除外線）・軌道分類・companion交差検査・新点抽出
- path: research/experiments/e2-span111-branch-orbits-20261209/scripts/e2_span111_verify.js
  role: code
  note: 独立検証スタック。V1幾何共円（(0,0),(1,d1),(2,d2),(3,r)の4点が共円、D=共円行列式と独立な円方程式による検査）・V2分岐Pell・V3 disc平方・V4 companion閉包・V5センサス補題 |w|≤2span, |r|≤span
- path: research/experiments/e2-span111-branch-orbits-20261209/scripts/e2_span111_t6.js
  role: code
  note: T6一般補題検証: 420センサス点全点（分岐表の(p,q)と照合）+ neg(52,29)軌道24点（rフリップ非再構成側を含む）で s=2(w²+1)|p²−q²|/(pq)・s²=disc・k=4c/(pq)の積分性・M:N比一致
- path: research/experiments/e2-span111-branch-orbits-20261209/scripts/e2_span111_t7.js
  role: code
  note: T7積分性判定式検証: 420センサス点全点で判定式PASS・neg(52,29)軌道で再構成側16/16 PASS・rフリップ側16/16 FAIL（予想どおり）
- path: research/experiments/e2-span111-branch-orbits-20261209/output/e2_span111_orbits.log
  role: data
  note: 軌道解析全出力: 4解空間軌道（符号違いを除き2）・全204点行（span, (w,r), point）・96新点（span 157478043, 185718956439, 196366685796793, 249317242955611, …, 3.28×10⁷⁸）
- path: research/experiments/e2-span111-branch-orbits-20261209/output/e2_span111_verify.log
  role: data
  note: V1〜V5 ALL PASS + span≤500,000完全リスト（68 span・324点・最大493397）
- path: research/experiments/e2-span111-branch-orbits-20261209/output/e2_span111_t6.log
  role: data
  note: T6: census OK=420 BAD=0・rフリップ軌道 OK=24 BAD=0・ALL PASS
- path: research/experiments/e2-span111-branch-orbits-20261209/output/e2_span111_t7.log
  role: data
  note: T7: census OK=420・軌道再構成側16 PASS・rフリップ側16 FAIL・ALL PASS
---

# span-111分岐の軌道解明・T6/T7補題・E2(m≤500,001)厳密

K1944で確立した分岐構造（全212クラスが平方比分岐p²:q²→一般化Pell）を受け、span-111分岐 neg(52,29)（450w²−1508r²=13122 ⟺ 225w²−754r²=6561）の軌道構造を完全に解明し、K1944未解決②（第4メンバーの予言・検証）を解決した。あわせて2つの一般補題（T6・T7）を証明し、既存センサスデータからE2のrigorous範囲を8.3倍に拡張した。

## 定理群

**T6（分岐上のs閉形式・disc自動平方、全称）** 平方比分岐(p,q)上の任意の整数解(w,r)（正負両タイプ）に対し、M=kp², N=kq², k=4c/(pq), c=w²+1 とおくと MN=16c²・M+N=2(r²−5w²+4)（これが分岐Pell方程式と同値）であり、

  s = |M−N|/2 = 2(w²+1)|p²−q²|/(pq),  disc = (r²−9w²)(r²−w²+8) = s²。

よって**分岐Pell方程式の整数解ではdiscは自動的に完全平方（かつ非負）**であり、点の存在条件はd2積分性のみに帰着する。sはwだけで決まる。検証: 420センサス点全点（分岐表の(p,q)と照合、k積分性・M:N比含めALL MATCH）+ neg(52,29)軌道24点（非再構成のrフリップ側を含む）。

**T7（積分性判定式、全称）** d2 = [(r−w)(r−3w) ± s]/(2(r−3w))、A=r−3w とおくと d2 = w + (A² ± s)/(2A) なので、

  **d2積分（±両符号同時成立） ⟺ A | s かつ (A + s/A) 偶**。

±の2符号は A±s/A の偶奇が一致するため同時に成立・同時に不成立。これがrフリップダイコトミー（各軌道で(w,r)と(w,−r)の片側だけが再構成する）の正体: sはrに依存しないが A=r−3w はrフリップで r−3w → −(r+3w) に変わるため、同じsに対する可除性が片側だけ成立する。検証: 420点全点PASS・neg(52,29)軌道で再構成側16/16 PASS・rフリップ側16/16 FAIL。

**T8（span-111分岐の軌道構造、全称）** 225w²−754r²=6561 の自己同型群: u²−169650v²=1 の各解に対し (w,r)→(uw+754vr, 225vw+ur) は形式を保存し**積分性も自動保存**する。基本単位は ε = 836977699 + 2032062√169650（連分数、機械検証 u²−169650v²=1）。センサス既知解 (±99,±54), (±91889,±50196), (±132803,±72546) は符号違いを除き**2軌道**: O₁ = orbit(99,−54)（span 111）、O₂ = orbit(91889,50196)（span 117307 と 148939 は**ε隣接**・(132803,−72546) = ε⁻¹·(91889,50196)）。各軌道はT7により再構成側・rフリップ側に分かれ、再構成側の全要素が点を持つ。**分岐は（最低）2つの無限点列を持つ**。センサス範囲外の軌道（最小代表が|w|>10⁶）の存在は未解決のまま（有限性は非主張）。

**系（第4メンバー、K1944未解決②の解決）** O₁の次点 (w,r) = (123355809, 67385304)（= ε⁻¹·(99,54)のrフリップ）は点 (157478043, 34122234, 67385304) とcompanion (33263070, −90092739, 67385304) を持ち、**span = 157,478,043**。以下、O₁/O₂交互に span 185,718,956,439・196,366,685,796,793・249,317,242,955,611・…（24新span・96新点、最大 ~3.28×10⁷⁸、±ε^k k≤6）まで全てBigInt検証済み。5重検証: D=0 BigInt・V1幾何共円（(0,0),(1,d1),(2,d2),(3,r)の円方程式、D=共円行列式とは独立）・V2分岐Pell・V3 disc平方・V4 companion閉包、ALL PASS。

**T9（センサス完全性補題 → E2(m≤500,001)厳密、全称）** 任意のoff-line点について |w| = |d1−d2| ≤ |d1|+|d2| ≤ 2·span、|r| ≤ span（span = max(0,d1,d2,r) − min(0,d1,d2,r) ≥ max(|d1|,|d2|,|r|)、紙証明+420点0違反）。よって W=10⁶, R=2×10⁶ のw-センサス（K1944）は **span ≤ 500,000 の全点を完全列挙**しており、**E2(m)は m ≤ 500,001 で厳密**（K1944の m ≤ 60,001 から8.3倍改善・追加計算不要）。span ≤ 500,000 の完全リストは68 span・324点（2,3,8,14,19,54,…,435482,480904,493397）。60000 < span ≤ 500000 のブレークポイント（76393, 77922, 79386, …, 493397 の25個）はこれで全て確定。

## エピステミック状態

T6・T7・T9は代数恒等式の展開証明+機械検証で全称。T8の軌道分解は基本単元の機械計算（CF、u²−169650v²=1をBigInt検証）と自己同型作用の恒等式（展開証明）に基づくが、「分岐がちょうど2軌道」は非主張（|w|>10⁶に最小代表を持つ追加軌道の有無は未解決）。96新点は全て5重検証済み。rフリップ側の全滅はT7の判定式で16/16再現（各軌道で片側のみが可除性を満たすことの一般証明は未解決・判定式そのものは全称）。check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。
