---
id: K3109
title: "接線 t 値定理(奇数 q ノルム模型): 非対称 M-対 rep 線 j の接線類対 τ_j(線 j に両クラスが接する唯一の類対 {i,d−i}、双璧線は接線クラスを持たない)は、ペア t 値(K3071 Thm 4.1 / K3099 の閉形式 t_P=Tr(m²ζ^{i(P)})/2)が線 t 値 t_j(K3077 デッキ側、K3111 と同じ定義)に一致する唯一の類対、すなわち t_P(τ_j)=t_j。K3052 Thm B(τ_j の存在と一意性・双璧は接線なし)+ K3071 Lem 2.2(接線判定: ペア P が線 L に接する ⟺ t(L)=t_P)+ R4(t_P 相異なる性)+ K3071 Thm 4.1(非拡散 M-対 ↔ t∈GF(q) 全単射、非対称↔{t_P}・双璧↔GF(q)∖{t_P})の系として証明済み(2350z クロージャー)。帰結として j↦τ_j は t 値の唯一のマッチング、{t_P}={t_j: 非対称 rep 線}、双璧 rep 線の t 値はちょうど χ=+1 側(双璧値)。τ 全単射(2210z 定理)の独立再証明と、K3099 Lemma TWIN の第2独立証明(K3077 Thm SZ + K3111 + 本定理)も従う"
kind: proposition
status: proved
topics: [geometry, number-theory]
aliases:
- Tangent t-value theorem: for every odd prime q and every asymmetric M-pair rep line j, the tangent class pair tau_j (the unique class pair {i, d-i} both of whose classes are tangent to j; twin rep lines have no tangent class) is the unique class pair P with t_P = t_j, where t_P is the pair t-value (K3071 Thm 4.1, closed form t_P = Tr(m^2 zeta^{i(P)})/2 of K3099) and t_j is the line t-value (K3077 deck side, t = Tr_K(n n^q - 4 Nu Nv^q)/2). Proved (2350z) as a corollary of K3052 Thm B + K3071 Lem 2.2 / Thm 2.3 / Cor 2.4 / Thm 4.1, all proved before the 2215z publication of this item as a conjecture (the closure was missed there)
- derivation: both classes of tau_j are tangent to j (K3052 Thm B), so t(j) = t_P(tau_j) by the tangency criterion D_{c(P)}(L) = 0 iff t(L) = t_P (K3071 Lem 2.2); uniqueness of the pair with t_P = t_j is the injectivity of t_P (R4, K3071 s+mu/s or K3099); the set identity {t_P} = {t_j : asym} and the twin/asym split GF(q) = {t_P} sqcup (twin values) are K3071 Thm 4.1 (t is M-invariant and bijects M-pairs with GF(q), asym onto {t_P}); twin values = chi = +1 side is Thm 4.1 + K3111 (line-level twin iff chi_q(t^2 - N(m^2)) = +1)
- corollaries: (a) tau bijectivity (the 2210z oddcase theorem) has an independent re-proof: j -> tau_j is the unique pair with t_P = t_j and t is injective on M-pairs; (b) K3099 Lemma TWIN has a second independent proof: K3077 Thm SZ (twin pair iff chi_q(A^2+BC) = -1) + K3111 (chi_q(t^2-N(m^2)) = -chi_q(A^2+BC)) + item (iv) give twin iff chi_q(t^2-N(m^2)) = +1 and {t_P} = chi = -1 side
- trace-form re-derivation (2350z kit notes/tangent-closure.md §3, not part of the proof, independent cross-check): disc_i(l) * N(c_i) = 2(t(l) - t_P(i)) in GF(q), where disc_i(l) = Tr(B/c_i)^2 - 4 Tr(A/c_i) Tr(C/c_i) is the discriminant of the intersection binary quadratic Tr((Nu r^2 + n rs + Nv s^2)/c_i) on P^1(GF(q)); five-line expansion from Tr(x)^2 = Tr(x^2) + 2N(x), Tr(y)Tr(z) = Tr(yz) + Tr(yz^q), c_i^{q-1} = -zeta^i, and n^2 - 4 Nu Nv = m^2 (K3111 Lemma DISC); equivalent to K3051 (2.3) / K3071 Lem 2.2 phi_t(s_P) = 2(t - t_P) s_P under a change of normalization (not a new theorem)
scope: 全奇素数 q、W(3,q) ノルム模型の非拡散 M-対。証明は既存の証明済み項目(K3052・K3071・K3111)の引用のみで有限計算に依存しない。2215z 出版時点では「q≤31 検証・証明未」としていたが、2350z に出版時点で既に証明済みだった K3052 Thm B + K3071 の系だと判明し proved に更新。
evidence: research/experiments/oddq-tangent-closure-2350z-20261223/(クロージャーキット: 証明ノート・独立検証スクリプト・出力)。research/experiments/oddq-bridge-2215z-20261223/(出版時キット: delta_probe.py による q≤31 数値検証。数値証拠としては今も有効)。
relations:
- type: depends_on
  target: K3071
  note: "本体。Lem 2.2(接線判定 D_{c(P)}(L)=0 ⟺ t(L)=t_P、T1 によりペア接線 ⟺ t=t_P)、Thm 2.3(profile 文字公式、profile=1 ⟺ t=t_P)、Cor 2.4(非対称 M-対 tangent at P = t=t_P を持つ唯一の M-対)、Thm 4.1(非拡散 M-対 ↔ GF(q) 全単射、非対称↔{t_P}・双璧↔GF(q)∖{t_P})。R4(t_P 相異なる性)も K3071 の s+μ/s 単射性"
- type: depends_on
  target: K3052
  note: "Thm B: 非対称 M-対 rep 線 j の接線類対 τ_j の存在と一意性、双璧 M-対は接線なし。K3109 (i)(ii) の存在側の前提"
- type: related
  target: K3111
  note: "条件付き別証明路線が完成(2350z): K3077 Thm SZ + K3111 + K3109(iv) ⟹ K3099 Lemma TWIN。線レベル t とペアレベル t_P を結ぶ同定は K3109 本体、χ 値の橋は K3111"
- type: related
  target: K3099
  note: "ペア t 値 t_P の閉形式・相異なる性(R4)・双璧/非対称の χ 二分法(Lemma TWIN)を使用。本定理により Lemma TWIN は2つの独立証明を持つ(K3099 直接証明と SZ/K3111/K3109 ルート)"
- type: related
  target: K3078
  note: "z-system の接線ペア τ_j(C' 解析の構造素)と同じ τ。τ の全単射性は 2210z キット(research/experiments/oddq-zkill-oddcase-2210z-20261223/)で証明済みに加え、本定理から独立再証明が得られる"
artifacts:
- path: research/experiments/oddq-tangent-closure-2350z-20261223/notes/tangent-closure.md
  role: proof
  note: "クロージャー証明ノート(英語): §2 導出チェーン((i)-(iv) の証明・τ 全単射の独立再証明・Lemma TWIN 第2証明)、§3 トレース形式判別式 (D) 恒等式の独立再導出、§5 検証計画、§6 status"
- path: research/experiments/oddq-tangent-closure-2350z-20261223/scripts/verify_disc_identity.py
  role: verifier
  note: "独立検証: 全非拡散線軌道(rep 線でない)×全類で (D) 恒等式(等式レベル)・T1 接線={i: t_P(i)=t(ℓ)}・T2 profile 公式・T3 双璧/非対称構造・T4 t 基底独立性・{t_P}=非対称 t 集合・双璧 t との素性、q∈{3,5,7,11,13,17,19,23,29,31} 全 ALL PASS"
- path: research/experiments/oddq-tangent-closure-2350z-20261223/outputs/disc_identity_main.json
  role: data
  note: "q≤19 の summary + detail(全軌道の接線類集合・tP)"
- path: research/experiments/oddq-tangent-closure-2350z-20261223/outputs/disc_identity.json
  role: data
  note: "q=23,29,31 の同じデータ(全 ALL PASS)"
- path: research/experiments/oddq-bridge-2215z-20261223/scripts/delta_probe.py
  role: verifier
  note: "(旧キット・出版時検証) tP・tang(接線クラス)データ収集と t 値マッチング検証(q≤31)。数値証拠として有効"
- path: research/experiments/oddq-bridge-2215z-20261223/scripts/parity_check_fast.py
  role: verifier
  note: "(旧キット) P4: τ 全単射の独立再検証(サブセットマスク DP、q≤31)"
- path: research/experiments/oddq-bridge-2215z-20261223/outputs/delta_probe_main.json
  role: data
  note: "(旧キット) q≤19 の tP・tang・t データ"
- path: research/experiments/oddq-bridge-2215z-20261223/outputs/delta_probe.json
  role: data
  note: "(旧キット) q=23,29,31 の tP・tang・t データ"
---

# 接線 t 値定理

線レベルの t 値(K3077 デッキ側、K3111 で使用)とペアレベルの t 値
(K3071 Thm 4.1、K3099 の閉形式)は別個の不変量だが、非対称 rep 線 j
では接線類対 τ_j がちょうど両者を結ぶ:

$$t_P(\tau_j) = t_j$$

- τ_j の定義: 非対称 rep 線 j に対し、両クラスが接線(プロファイル1、
  クラス内の点対のちょうど1点が線上)となる類対 {i, d−i} はただ1つ
  (K3052 Thm B)。双璧 rep 線は接線クラスを持たない(空の tang リスト)。

## 証明(2350z クロージャー: K3052 + K3071 の系)

1. **(i) t_P(τ_j) = t_j**: τ_j の両クラスは j に接するので、
   K3071 Lem 2.2(接線判定: クラス c(P) が線 L に接する
   ⟺ D_{c(P)}(L) = 0 ⟺ t(L) = t_P)を L = j に適用して
   t(j) = t_P(τ_j)、すなわち t_P(τ_j) = t_j。
2. **(ii) 一意性**: t_P は類対上単射(R4)なので t_P = t_j を満たす
   類対は高々1つ。(i)で τ_j が存在するのでそれがただ1つ。
3. **(iii) {t_P} = {t_j : 非対称 rep 線}**: t は M 不変なので t_j は
   j の M-対の t 値。K3071 Thm 4.1 により非対称 M-対 ↔ {t_P} は
   t で全単射。
4. **(iv) 双璧線の t 値 = χ=+1 側**: Thm 4.1 により双璧 M-対は
   GF(q)∖{t_P} をちょうど運ぶ。K3111(線レベル二分法: 双璧
   ⟺ χ_q(t²−N(m²))=+1)と合わせて、双璧 t 値集合
   GF(q)∖{t_P} と χ=+1 側が一致する。

補足: 2215z 出版時点では「予想・q≤31 検証・証明未」としていたが、
これは出版時点で既に証明済みだった K3052 Thm B と K3071
(Lem 2.2 / Thm 2.3 / Cor 2.4 / Thm 4.1)の直接の系だった
(2215z は τ から t_P を読む向きで考え、t から接線を読む向きの
Lem 2.2 との接続を見落としていた)。2350z に proved に更新。

## 系

- **τ 全単射の独立再証明** (2210z 定理の別証明): (i)+(ii) により
  j ↦ τ_j は「t_P = t_j となる唯一の類対」への写像で、t の M-対上
  単射性(Thm 4.1)と R4 から非対称 rep 線(=(q+1)/2 本)と類対
  (=(q+1)/2 個)の全単射。
- **K3099 Lemma TWIN の第2独立証明**: K3077 Thm SZ
  (双璧 M-対 ⟺ χ_q(A²+BC)=−1)+ K3111
  (χ_q(t²−N(m²)) = −χ_q(A²+BC)) + (iv) ⟹ 双璧 ⟺
  χ_q(t²−N(m²))=+1・{t_P} = χ=−1 側。K3099 の直接証明
  (ノルム1トーラスのトレースファイバー)とは独立のルート。

## トレース形式の独立再導出(検証用・証明には不使用)

クロージャーキット(notes/tangent-closure.md §3)で、K 値 D_c ルート
(K3051 (2.3))と独立に GF(q) トレース形式判別式で接線判定を再導出:

$$\mathrm{disc}_i(\ell)\cdot N(c_i) = 2\,(t(\ell) - t_P(i)) \in GF(q)$$

disc_i(ℓ) = Tr(B/c_i)² − 4Tr(A/c_i)Tr(C/c_i)(A=Nu, B=n, C=Nv ∈ K、
交点二次形式 Tr((Nu r²+nrs+Nv s²)/c_i) の判別式)。証明は純展開:
Tr(x)²=Tr(x²)+2N(x)、Tr(y)Tr(z)=Tr(yz)+Tr(yz^q)、c_i^{q−1}=−ζ^i、
n²−4NuNv = m²(K3111 Lemma DISC)。K3051 (2.3)/K3071 Lem 2.2
(φ_t(s_P)=2(t−t_P)s_P)と正規化違いで同値(新定理ではなく独立別導出)。

## 検証状況

| 検証 | 範囲 | 結果 |
|---|---|---|
| (D) 恒等式(等式レベル)・T1-T4・setEq・disj | 全非拡散線軌道×全類、q∈{3,5,7,11,13,17,19,23,29,31} | 全 ALL PASS(2350z キット verify_disc_identity.py) |
| t_P(τ_j)=t_j・一意性・{t_P} 集合一致・双璧素性 | 全非対称 rep 線、q∈{5,7,11,13,17,19,23,29,31} | 全 True(2215z キット delta_probe.py) |

K3071 キットの t_span.py V3(rep 線・q≤23)を「全軌道・q≤31・等式
レベル」に拡大したカバレッジ。数値検証は証明ではなく独立実装による
交差検証として位置づける。
