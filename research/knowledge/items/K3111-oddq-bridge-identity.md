---
id: K3111
title: "ブリッジ恒等式(奇数 q ノルム模型): 任意の非拡散線 ℓ の正規化基底 (u,v) に対し、線 t 値 t(ℓ)=Tr_K(nn^q−4Nu·Nv^q)/2 とデッキ係数 A,B,C(K3077、GF(q) 成分の2×2小行列式)が t(ℓ)²−N(m²)=4D²(A²+BC) を満たす。ここで m²=τ²τ_K² は大域 M-対判別式定数、D=g2−g2^q、N は K/GF(q) ノルム。χ_q(D²)=−1(D^q=−D)より χ_q(t(ℓ)²−N(m²))=−χ_q(A²+BC)。K3077 Thm SZ(双璧 ⟺ χ_q(A²+BC)=−1)と合わせて線レベルの二分法「双璧 ⟺ χ_q(t²−N(m²))=+1」が従い、K3099 の watch item(A²+BC と t²−N(m²) の平方類の正確な関係)を閉じる。証明は純代数: 判別式補題 n²−4NuNv=(u^{q²}v₂−uv₂^{q²})²=(ττ_K)²=m²(正規化 m(u,v₂)=ττ_K より1行)と、K 上の展開 t²−N(m²)=4[(bc′−b′c)²+(ab′−a′b)(ac′−a′c)](a=n, b=Nu, c=Nv, ′=q フロベニウス)、および各反対称小行列式の D 因子分解 bc′−b′c=DA 等。M-対に依らず任意の非拡散線で成立"
kind: proposition
status: proved
topics: [geometry, number-theory]
aliases:
- Bridge identity: t(l)^2 - N(m^2) = 4 D^2 (A^2 + BC) for every non-spread line l of W(3,q) (odd q norm model), with normalized basis (u, v2) (v2 = v * tau*tau_K / m(u,v)), deck coefficients A = Nu2*Nv1 - Nu1*Nv2, B = n2*Nv1 - n1*Nv2, C = n2*Nu1 - n1*Nu2 (K3077), line t-value t = Tr_K(n n' - 4 Nu Nv')/2, global m^2 = tau^2 tau_K^2, D = g2 - g2'. Proof: (i) Lemma DISC: disc of the norm form N(ru+v2) = Nu r^2 + n r + Nv equals (u^{q^2} v2 - u v2^{q^2})^2 = (tau tau_K)^2 = m^2 (one line, from the normalization m(u,v2) = tau*tau_K); (ii) pure expansion in K (using x'' = x): t^2 - N(m^2) = 4[(bc'-b'c)^2 + (ab'-a'b)(ac'-a'c)] with a = n, b = Nu, c = Nv; (iii) each anti-invariant minor factors as bc'-b'c = D*A etc. (x - x' = x2*D for x = x1 + x2*g2), giving t^2 - N(m^2) = 4D^2(A^2+BC); (iv) chi_q(D^2) = D^{q-1} = -1 since D' = -D. Corollary: chi_q(t^2 - N(m^2)) = -chi_q(A^2+BC); with K3077 Thm SZ this is the line-level form of K3099 Lemma TWIN (twin <=> chi_q(t^2 - N(m^2)) = +1) and gives the exact square-class relation t^2 - N(m^2) = 4D^2(A^2+BC) closing K3099's watch item (4D^2 is a fixed nonsquare)
scope: 全奇素数 q、W(3,q) ノルム模型の全非拡散線(M-対 rep 線に限定されない)。証明は初等代数のみで有限計算に依存しない。t(ℓ) は線レベルのデッキ不変量であり、K3099 のペアレベル t_P との同定(接線 t 値予想 K3109)は別項目。
evidence: research/experiments/oddq-bridge-2215z-20261223/(キット一式・英語証明 notes/bridge-proof.md)。数値検証: delta_probe.py で全 M-対 rep 線 q∈{5,7,11,13,17,19,23,29,31} で bridge_all=True・χ_q(D²)=−1・双璧/asym の χ パターンが K3077 Thm SZ/K3099 と完全一致・t は M-対内で対不変。bridge_all_lines.py で全非拡散 rep 線(M-対外も含む)q∈{5,7,11,13,17} で 100% 成立(拡散 rep 線は各 q ちょうど2本をスキップ)。
relations:
- type: depends_on
  target: K3077
  note: デッキ係数 A,B,C・正規化基底・Thm SZ(双璧 ⟺ χ_q(A²+BC)=−1)の枠組みを使用。Grassmann 関係 BNu=An+CNv がデッキ D1 と一致することで係数同定を確認
- type: related
  target: K3099
  note: K3099 の watch item「A²+BC と t²−N(m²) の平方類の正確な関係は未証明」を閉じる(χ_q(t²−N(m²))=−χ_q(A²+BC)、すなわち t²−N(m²)=4D²(A²+BC) で 4D² は固定非平方)。線レベル二分法として K3099 Lemma TWIN の別形を与える
- type: related
  target: K3109
  note: K3109(接線 t 値定理、2350z に proved)と合わせて K3077 Thm SZ + 本恒等式から K3099 のペアレベル Lemma TWIN が従う(独立別証明路線として完成)
artifacts:
- path: research/experiments/oddq-bridge-2215z-20261223/notes/bridge-proof.md
  role: proof-note
  note: 証明本文(英語)。Lemma DISC・展開恒等式・D 因子分解・χ_q(D²)=−1・系まで
- path: research/experiments/oddq-bridge-2215z-20261223/scripts/delta_probe.py
  role: verifier
  note: ブリッジ恒等式+接線データプローブ(q≤31、全 M-対 rep 線)
- path: research/experiments/oddq-bridge-2215z-20261223/scripts/bridge_all_lines.py
  role: verifier
  note: 全非拡散 rep 線での一般形検証(q≤17)
- path: research/experiments/oddq-bridge-2215z-20261223/outputs/delta_probe_main.json
  role: data
  note: q≤19 のプローブ出力(bridge_ok・χ・tangent・secant データ)
- path: research/experiments/oddq-bridge-2215z-20261223/outputs/delta_probe.json
  role: data
  note: q=23,29,31 のプローブ出力
---

# ブリッジ恒等式

K3077(デッキ対合・Thm SZ)と K3099(双璧 t 値の2次特徴付け)は、それぞれ
線レベルのデッキ判別式 A²+BC とペアレベルの2次指標判別式 t²−N(m²) で
同じ双璧/非対称二分法を特徴づけていたが、両判別式の平方類の関係は
K3099 の watch item として残っていた(zkill の sigma_t 表で q≤31 の符号
一致が観測済み)。本項目はこれを恒等式で閉じる:

$$t(\ell)^2 - N(m^2) = 4D^2(A^2 + BC)$$

- 任意の**非拡散線** ℓ(M-対 rep 線に限定しない)で成立。
- χ_q(4D²) = −1 なので、t²−N(m²) と A²+BC は常に逆の平方類。
- K3077 Thm SZ と合わせて「双璧 ⟺ χ_q(t(ℓ)²−N(m²))=+1」(線レベル)。

証明の骨子(詳細は notes/bridge-proof.md):

1. **補題 DISC**: 正規化基底 (u,v₂) のノルム形式
   N(ru+v₂)=Nu r²+nr+Nv の判別式は
   n²−4NuNv=(u^{q²}v₂−uv₂^{q²})²=m(u,v₂)²=(ττ_K)²=m²。
   正規化 m(u,v₂)=ττ_K から1行で従う。
2. **展開恒等式**: a=n, b=Nu, c=Nv ∈ K に対し
   t²−N(m²)=4[(bc′−b′c)²+(ab′−a′b)(ac′−a′c)]
   は t=aa′−2(bc′+b′c)、m²=a²−4bc、x″=x の純展開。
3. **D 因子分解**: x−x′=x₂D より bc′−b′c=DA、ab′−a′b=DC、
   ac′−a′c=DB。ゆえに t²−N(m²)=4D²(A²+BC)。
4. **χ_q(D²)=−1**: D′=−D より D^{q−1}=−1。

備考:

- デッキ係数の同定は Grassmann 関係 BNu=An+CNv(2次元ベクトルの
  標準恒等式)が K3077 デッキ D1 と一致することで確認済み。
- K3109(接線 t 値定理、2350z に proved)により、K3077 Thm SZ +
  本恒等式 + K3109 から K3099 のペアレベル Lemma TWIN が再導出される
  (第2独立証明。K3099 自身の直接証明とは独立のルート)。
- 数値検証は q≤31(全 M-対 rep 線)・q≤17(全非拡散 rep 線)で
  100% 成立。証明は有限計算に依存しない。
- 当初仮番号 K3108 で公開したが、2210z レーンの再採番済み項目
  (K3108-oddq-zkill-oddcase-universal)と衝突したため本番号に再採番
  (2026-12-23 22:5xZ、自分のファイル・参照のみ更新)。
