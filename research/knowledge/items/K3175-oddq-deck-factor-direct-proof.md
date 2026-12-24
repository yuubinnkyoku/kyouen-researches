---
id: K3175
title: "デッキ恒等式の直接証明(DECK-FACTOR・全標数≠2体でproved): E(W−2sNu) = −8dC²(s²−A²−BC) が整数多項式恒等式として成立(E(x)=P·N(x)−Re(m²·x̄²)・P=Tr(nn^q−4NuNv^q)/2・W=Cn+2ANu・s²=A²+BC・A=−det(Nu,Nv),B=det(Nv,n),C=det(Nu,n))。系としてデッキ恒等式 Tr(nn^q−4NuNv^q)=Tr((n²−4NuNv)(W−2sNu)^{q−1}) が任意のデッキ triple (Nu,n,Nv)∈GF(q²)³ で線由来の制約なしに成立(符号独立性・C=0ケースはC²因子から従う・C=0はm²=Nu(λ²Nu−4Nv)による3行証明も可)。s∈GF(q)は本質的必要条件(s∈GF(q²)\\GF(q)では反例・probe P2)。補題CLASS-ELEM(ζ^{class(x)}=x^{q−1}・1行証明)によりK3174 PN-deckの閉形式から離散対数が除去され、deck→t値写像は「GF(q)平方根+有理演算のみ」になる。合成ルートTDEC(K3171(P5)+K3109+K3099+CLASS-ELEM)は本セッションと0540zセッションが独立同時導出(相互確認・合成自体はK3174 PN-deckとして出版済みのため本項目では再出版しない)"
kind: proposition
status: proved
topics: [geometry, number-theory, algebra]
aliases:
- DECK-FACTOR master factorization: in the chart GF(q^2) = GF(q)[w]/(w^2-d) (d a fixed nonresidue; split coordinates x = x1 + x2*w, conj(x) = x1 - x2*w, det(x,y) = x1*y2 - x2*y1, N(x) = x*conj(x), Re(x) = (x+conj x)/2), for EVERY triple (Nu, n, Nv) in GF(q^2)^3 over any field of characteristic != 2, with P = Re(n conj n) - 4 Re(Nu conj Nv) (= t_j, the deck t-value), m2 = n^2 - 4 Nu Nv, E(x) = P N(x) - Re(m2 conj(x)^2) (binary quadratic form), A = -det(Nu,Nv), B = det(Nv,n), C = det(Nu,n), W = C n + 2A Nu, the integer polynomial identity E(W - 2s Nu) = -8 d C^2 (s^2 - A^2 - BC) holds, together with E(Nu) = -2 d C^2. Chart-independent (a basis change scales (A,B,C,s,W) together and x -> x^{q-1} kills GF(q)* factors). Proof: exact multivariate polynomial arithmetic over Z[a,b,g,k,m,n2,d,s] (prove_deck_identity.py, checks (I)-(VIb) all expand to the zero polynomial); structural route E(X-2sNu) = E(X) - 4s E1 + 4s^2 E(Nu) with E1 = 0 (I), E(W) = -4(A^2+BC) E(Nu) (II), E(Nu) = -2dC^2 (VIa)
- corollary (deck identity, direct): if s^2 = A^2 + BC with s in GF(q) and W - 2sNu != 0, then Tr(n n^q - 4 Nu Nv^q) = Tr((n^2 - 4 Nu Nv)(W - 2s Nu)^{q-1}) in GF(q) for EVERY deck triple with NO line origin, no classes, no discrete logs, no K3109/K3099/K3171 — the identity is unconditional algebra, unlike the PN-deck route (K3174) which covers line-origin decks via the pencil-trace chain
- corollary (sign independence): E(W - 2sNu) depends on s only through s^2, so both anchors W -+ 2s Nu give the same t-value
- corollary (C = 0): the C^2 factor gives E(W - 2sNu) = 0 for ALL s when C = 0; in particular E(Nu) = 0 and E(lambda^2 Nu - 4 Nv) = 0, recovering the two degenerate-tangent anchors directly; 3-line human proof via m2 = Nu(lambda^2 Nu - 4 Nv) when n = lambda Nu
- corollary (scope boundary): the identity genuinely REQUIRES s in GF(q): for s in GF(q^2)\GF(q) with s^2 = A^2 + BC it FAILS (probe P2, q in {5,7,11,13}, ~400 random counterexamples each) — the asym-only scope of the closed form, seen from the algebraic side
- Lemma CLASS-ELEM (proved, one line): for x in K* of class c (x = lambda g_c, lambda in GF(q)*), zeta^{class(x)} = x^{q-1}; applying it to K3174's PN-deck closed form t(l) = Tr(m^2 zeta^{class(W-+2sNu)})/2 removes the discrete logarithm: the deck -> t-value map is rational plus one GF(q) square root
- composition route TDEC (independently and simultaneously derived; coincides with K3174 PN-deck, mutual confirmation, NOT republished here): K3171 (P5a)/(P5b) give the tangent pair classes from deck; K3109 t_P(tau_j) = t_j; K3099 t_P(c) = Tr(m^2 zeta^c)/2; CLASS-ELEM converts zeta^{class} to x^{q-1}; K3111 Lemma DISC identifies m^2 = n^2 - 4 Nu Nv
scope: 全奇素数q・任意標数≠2体上の任意デッキ triple（線由来の制約不要）。線由来デッキへの幾何的解釈（W∓2sNuの類が接線対）はK3171 (P5a)/(P5b)による。証明は記号多項式計算で有限計算に依存しない。
evidence: research/experiments/oddq-deck-tclosed-0630z-20261224/（検証キット: 証明ノート§2b・prove_deck_identity.py・probe_deck_identity.py/2.py・q∈{5,7,11,13,17}ランダムデッキ照合0失敗・q=11で3000/3000）。
date: 2026-12-24
relations:
- type: related
  target: K3174
  note: "PN-deck系（deck→t(ℓ)閉形式・K3171(P5)+K3109の合成）と本項目の合成ルートTDECは独立同時導出で同一内容（相互確認）。本項目の新規内容は(i) CLASS-ELEMによる離散対数除去、(ii) 恒等式の任意tripleへの直接証明拡大（PN-deckは線由来のみ）、(iii) s∈GF(q)必要条件の代数的境界"
- type: depends_on
  target: K3111
  note: "Lemma DISC: m²=n²−4NuNv（正規化基底）でペア側m²がデッキ係数に一致。E(x)の定義とC=0の3行証明で使用"
- type: related
  target: K3171
  note: "(P5a)/(P5b): 接線類対τ_jがデッキから W±2sNu（C≠0）・{Nu, λ²Nu−4Nv}（C=0）で計算できる。DECK-FACTORはこの類のt値恒等式側を線なしで直接証明"
- type: related
  target: K3109
  note: "t_P(τ_j)=t_j（接線t値定理・proved）。DECK-FACTORはこの合成部品を使わない独立第2ルートを与える"
- type: related
  target: K3099
  note: "t_P(c)=Tr(m²ζ^c)/2閉形式（proved）。CLASS-ELEMはζ^{class(x)}=x^{q−1}で離散対数を除去する"
- type: related
  target: K3173
  note: "C=0ケースはK3173 (DEG)二分法の退化接線行と完全一致。E(Nu)=0・E(λ²Nu−4Nv)=0が両錨を直接に示す"
- type: related
  target: K3136
  note: "E行列路線への寄与: デッキ恒等式が無条件代数になったことで、接線側のt値構造は幾何・census・離散対数なしで組織可能。secant側の√Δ_c障害物は残存"
artifacts:
- path: research/experiments/oddq-deck-tclosed-0630z-20261224/notes/notes-0630z.md
  role: proof
  note: "証明ノート: §1 Lemma CLASS-ELEM、§2 Theorem TDEC（合成・K3174 PN-deckとの相互確認）、§2b DECK-FACTOR直接証明（主因数分解・任意デッキで普遍・系4つ）、§3 双璧線への橋（並走セッションと重複・相互確認記録）、§5 GF4Lite低メモリfieldとq=47/53結果、§6 次リード"
- path: research/experiments/oddq-deck-tclosed-0630z-20261224/scripts/prove_deck_identity.py
  role: proof
  note: "DECK-FACTOR記号証明: 多変数整数多項式の厳密計算で (I)〜(VIb) の差が全て零多項式であることを確認（主因数分解・E(Nu)=−2dC²・C=0両錨・符号独立性）"
- path: research/experiments/oddq-deck-tclosed-0630z-20261224/scripts/probe_deck_identity.py
  role: data
  note: "構造プローブ: ランダムデッキで恒等式成立を確認（q∈{5,7,11,13,17}・0失敗）"
- path: research/experiments/oddq-deck-tclosed-0630z-20261224/scripts/probe_deck_identity2.py
  role: data
  note: "拡張プローブ: P1（χ=+1）成立・P2（GF(q²)値のs）は不成立（asym限定の境界確定）・P3/P3b（C=0両錨）成立"
- path: research/experiments/oddq-deck-tclosed-0630z-20261224/scripts/verify_tdec_twin.py
  role: verifier
  note: "独立検証: DISC2/SZ/P5(a)(b)/TDEC（等式レベル・デッキt値との照合）+ 双璧線BRIDGE/XLAM/DISC/CHI/TWINSEC/DEGT、q∈{5,7,11,13,17,19,23,29,31,37,41}"
- path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/verify_tdec_twin.json
  role: data
  note: "全qの検証結果（ALL PASS・fails 0・退化接線計数は0600zと一致）"
---

# デッキ恒等式の直接証明(DECK-FACTOR)とCLASS-ELEM

0600z §6リード「デッキ恒等式の直接証明」の完成。恒等式は主張よりも
強い形で成立する: 任意のデッキ triple で、線由来の制約なしに。

## 主張（すべて全称・証明済み）

1. **(CLASS-ELEM)** x ∈ K* に対し ζ^{class(x)} = x^{q−1}。
   （x = λ·g_c、λ ∈ GF(q)* なら x^{q−1} = g2^{c(q−1)} = ζ^c。）
   類のゼータ値は離散対数なしで x^{q−1} として取り出せる。
   K3174 PN-deckの閉形式 t(ℓ) = Tr(m²ζ^{class(W∓2sNu)})/2 に適用すると
   deck→t値写像から離散対数が消え、「GF(q)平方根 + 有理演算」になる。
2. **(DECK-FACTOR)** チャート GF(q²)=GF(q)[ω]/(ω²−d) で、任意の
   triple (Nu, n, Nv) と s に対し整数多項式恒等式
   $$E(W-2s\,Nu) = -8dC^2(s^2 - A^2 - BC), \qquad E(Nu) = -2dC^2$$
   が成立（E(x)=P·N(x)−Re(m²·x̄²)・P=t_j・m²=n²−4NuNv・
   W=Cn+2ANu・A=−det(Nu,Nv)・B=det(Nv,n)・C=det(Nu,n)）。
3. **(系: デッキ恒等式・直接)** s²=A²+BC・s ∈ GF(q)・W−2sNu ≠ 0 なら
   $$\mathrm{Tr}(nn^q - 4NuNv^q) = \mathrm{Tr}((n^2-4NuNv)(W-2s\,Nu)^{q-1})$$
   が**任意のデッキ triple**（線由来の制約不要・標数≠2）で成立。
   幾何・類・離散対数・K3109/K3099/K3171 すべて不要。
4. **(系: 符号独立性)** E(W−2sNu) の s 依存は s² のみ。
   両錨 W∓2sNu は同じ t 値を与える。
5. **(系: C=0)** C²因子により C=0 では全 s について E(W−2sNu)=0。
   特に E(Nu)=0・E(λ²Nu−4Nv)=0（退化接線行の両錨）。
   n=λNu のとき m²=Nu(λ²Nu−4Nv) による3行の人力証明もある。
6. **(系: 境界)** s ∈ GF(q) は本質的必要条件。s ∈ GF(q²)\GF(q)
   （χ(A²+BC)=−1・双璧型）では反例が存在（probe P2）。
   閉形式のasym限定スコープの代数的な正体。

## 証明の構造

DECK-FACTORは記号多項式計算（prove_deck_identity.py・
ℤ[a,b,g,k,m,n₂,d,s] 上で (I)〜(VIb) の差が全て零多項式）で確定。
構造ルート: E(X−2sNu) = E(X) − 4s·E₁ + 4s²·E(Nu) で E₁≡0 (I)、
E(W) = −4(A²+BC)·E(Nu) (II)、E(Nu) = −2dC² (VIa) を合わせると
主因数分解 (VIb) を得る。任意の可換環上で成立する。

合成ルート（TDEC: K3171 (P5)→K3109→K3099→CLASS-ELEM→K3111 DISC）は
本セッションで独立に導出したが、0540zセッションが同じ合成を
K3174の系PN-deckとして同時出版していた。同一内容のため合成自体は
再出版せず相互確認として記録する（AGENTS.md・K番号規約）。
本項目の新規内容は (i) CLASS-ELEM による離散対数除去、
(ii) 恒等式の任意 triple への直接証明拡大、(iii) s∈GF(q) 必要条件。

## 意義

- デッキ恒等式が無条件代数になった: PN-deck（K3174）は線由来
  デッキに限るが、DECK-FACTOR は線の存在を仮定しない。恒等式の
  証明は pencil–trace 合成連鎖から独立。
- E は二変数二次形式で、その因数分解構造が完全に明示された。
  secant側（√Δ_c 障害物）への潜在的な取っ手。
- C=0（退化接線行）の両錨が自明の系になり、K3173 (DEG) と整合。

## 検証状況

| 検証 | 範囲 | 結果 |
|---|---|---|
| DECK-FACTOR (I)〜(VIb) | 整数多項式恒等式（全チャート変数） | 零多項式確認済み（prove_deck_identity.py） |
| DECK-FACTOR数値照合 | ランダムデッキ、q∈{5,7,11,13,17}・主因数分解はq=11で3000/3000 | 0失敗（probe P2の負の結果含む） |
| TDEC/P5(a)(b)等式レベル | 全非対称rep線、q∈{5,7,11,13,17,19,23,29,31,37,41} | ALL PASS（fails 0・K3174 PN-deckとの相互確認） |

検証は独立実装による照合であり、証明の一部ではない。
