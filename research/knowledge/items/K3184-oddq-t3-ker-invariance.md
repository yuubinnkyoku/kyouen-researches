---
id: K3184
title: "T3-INV含意定理(奇数qノルム模型・全奇素数qでproved含意): T3-RANK1(T3(a,P)=E[a][sP]·E[ρa][P]がλ(a)μ(P)に分解・接線対角込み)を仮定すると s(ker2 B(E_q)) = ker2 B(E_q) が従う。証明はF2行空間のs不変性(符号対数で R_i∘s = R_{ρ(i)} + R_{ρ(0)} + (ψ_i+ψ_0)·1、φ_Pが同じPでキャンセルするのがT3クロスチャートの本質)から直交補空間へ。0830z残課題(a)・1300z持ち越しのs(ker2 B(E))全称化はT3-RANK1に帰着。UW単独では論理的に不十分(h=4で2^16全列挙: UW類4096中1024がs非不変カーネル・T3類4096は全て不変・h=6サンプルでも36%非不動): K3177の「UW全称証明ルート」は訂正され、T3-RANK1+μ-law⟹UW(1100z)と合わせT3-RANK1がs/ρ対合構造のマスター法則。T3-RANK1検証はq≤61の全15保存素数に拡大(1100z C5のq≤23から・q=59 dim4・q=61込み・接線対角込み・0失敗・E再構築はq=41/43の保存行列と0不一致)。系: T3-RANK1+full-lift一意性(q=41で39824分割中ちょうど1個)⟹正準零和3分割のs適合性。負の結果: 行内チャートwのrank-1(Case B・E[j][sP]=ε_jν_PE[j][P])は15素数中12で反例(q=3,11,17のみ成立)"
kind: proposition
status: proved
topics: [geometry, algebra, involution, kernel, cprime, shadow]
aliases: [T3-INV, T3-RANK1 kernel invariance, UW insufficiency]
relations:
  - type: derived_from
    target: K3181
    note: "T3-RANK1・T3-UW・RHO-TRANSFERは1100zで導入・検証(q≤23)。本項目はT3-RANK1を仮説として含意を証明し、検証をq≤61に拡大。T3-RANK1の証明ルート(RHO-TRANSFER+ANCHOR-SWAP+単一行チャートrank-1)はK3181 §8のまま"
  - type: related
    target: K3179
    note: "UW単独ではs(ker2 B)=ker2 Bが従わないことを抽象類の完全列挙で確定(訂正: K3177関係ノート「UW全称証明が最有力」)。T3-RANK1+μ-law⟹UW(1100z §5)なのでT3-RANK1がUWルートを包含する。UW⟹N9はK3179のまま"
  - type: related
    target: K3177
    note: "残課題(a) s(ker2 B(E))=ker2 B(E)の全称化がT3-RANK1への帰着として解消(含意は全称proved・仮説はq≤61で検証済み)。4例計算観測(q=11,17,41,59)は本キットのパイプラインで再検証"
  - type: related
    target: K3163
    note: "正準零和3分割のs適合性がT3-RANK1+full-lift一意性の条件付き定理に昇格(零和のs不変性はNEG-pair・proved)"
  - type: related
    target: K3183
    note: "T1c provedによりRHO-TRANSFERの原料はANCHOR-SWAPと単一行チャートrank-1恒等式に縮小済み。T3-RANK1証明が閉じれば本項目の含意でK3163/K3177のker構造観測が全称定理化"
  - type: depends_on
    target: K3138
    note: "B(E)の構成(行0=全1・行i≥1=[E[i]≠E[0]])とker2 Bの定義を使用"
artifacts:
  - path: research/experiments/oddq-t3-ker-1200z-20261224/notes/notes-1200z.md
    role: proof
    note: "§2 T3-INV完全証明(2ステップ)・§3 正準分割s適合性の条件付き系・§4 UW不十分性(命題・有限反例)・§5 Case B否定・§6 検証表・§7 残リード"
  - path: research/experiments/oddq-t3-ker-1200z-20261224/scripts/verify_t3_ker.py
    role: verifier
    note: "C1 E再構築(q=41/43保存行列と0不一致)・C2 dim ker B表照合・C3 T3-RANK1(接線対角込み)・C4 μ-law・C5 λ-law・C6 UW直接・C7 s(ker)=ker(全カーネルベクトル)・C8 行空間s不変性・C9 Case B(負の結果)。15素数全て0失敗(C9を除く)"
  - path: research/experiments/oddq-t3-ker-1200z-20261224/scripts/abstract_lab.py
    role: verifier
    note: "h=4完全列挙(2^16): UW類4096(1024非不変)・T3類4096(全不変)・UW∩T3=2048。h=6 UW類シードサンプル20000中7278非不変"
  - path: research/experiments/oddq-t3-ker-1200z-20261224/outputs/t3_ker.json
    role: data
    note: "15素数のC1-C9全結果+λ・μ因子表"
  - path: research/experiments/oddq-t3-ker-1200z-20261224/outputs/abstract_lab.json
    role: data
    note: "抽象実験室の全結果と反例サンプル"
scope: 全奇素数q(含意は無条件proved・仮説T3-RANK1はconjectured・q≤61で0失敗検証)。検証は保存抽出データのみ(q=47,53はフルデータなし)。抽象反例はh=4完全列挙+h=6シードサンプル。
date: 2026-12-24
---

# T3-INV: T3-RANK1 ⟹ s(ker2 B(E)) = ker2 B(E)

## 定理 (T3-INV・proved含意・全奇素数q)

**仮説 T3-RANK1.** T3(a,P) := E[a][sP]·E[ρ(a)][P] が λ(a)·μ(P) に分解
される(全 (a,P)・接線対角込み・全ての長方形条件と同値)。

**定理.** T3-RANK1 ⟹ s(ker2 B(E_q)) = ker2 B(E_q)。

**証明** (notes §2)。符号対数 e_j(P) := [E[j][P] = −1] ∈ F2 で
T3-RANK1 は e_a(sP) + e_{ρ(a)}(P) = ψ_a + φ_P (1)。B の行空間
W = span{1, R_i = e_i + e_0}。(1) を同じPで2回適用すると

  S R_i = R_{ρ(i)} + R_{ρ(0)} + (ψ_i + ψ_0)·1 ∈ W

(φ_P がキャンセル、R_0 := 0 の規約で ρ の不動行も可)。よって
S(W) = W。ker2 B = W^⊥、S は直交置換なので S(ker2 B) = ker2 B。∎

**系(条件付き).** T3-RANK1 + full-lift一意性(q=41: 39824分割中
ちょうど1個・exact、q=11,17: 分割一意)⟹ 正準零和3分割のs適合性
(零和のs不変性はNEG-pair・proved)。

## UW不十分性 (proved・有限反例)

h=4・s=ρ=(01)(23)・χ(−1)=−1 で全 2^16 抽象±1行列を完全列挙:

- **UW類 4096 個中 1024 個が s非不変カーネル** — UW単独では
  s(ker2 B)=ker2 B が従わない(反例サンプル保存)。
- T3類 4096 個は全て s不変(定理と整合・反例は存在し得ない)。
- UW∩T3 = 2048(包含関係なし・T3はUWより強い)。
- h=6 UW類(134,217,728個)のシードサンプル20000中 7278 非不動。

構造的理由: UW は g_{ρ(j)} = g_j + c(g_j = e_j + Se_j)で
ρ対称化された行空間(dim ≤ ⌈h/2⌉+1)しか拘束しないが、W の
s不変性は全行の移動を要求する。T3-RANK1 がちょうど欠けていた
行ごとの移動(1)を供給する。**K3177関係ノートの「UW全称証明が
最有力」は訂正され、T3-RANK1 + μ-law ⟹ UW (1100z §5) と合わせ
T3-RANK1 が s/ρ 対合構造のマスター法則**(UW・ker不変性はどちらも
その系)。

## 検証 (computed・15素数・保存データのみ)

- **T3-RANK1: 0失敗・全15保存素数 q=3..61**(1100z C5はq≤23・
  新規は 29,31,37,41,43,59,61・q=59 dim-4・q=61 を含む)。
- μ-law μ(sP)=χ(−1)μ(P)・λ-law λ(a)λ(ρa)=χ(−1)・UW直接: 全て0失敗。
- s(ker)=ker・行空間s不変性: 0失敗(非自明は 11,17,41,59)。
- E再構築は保存行列(q=41,43)と0不一致・dim ker Bは出版表と15/15一致。
- **負の結果(Case B)**: 行内チャート w_j(P)=E[j][P]E[j][sP] の
  rank-1(E[j][sP]=ε_jν_PE[j][P])は q=3,11,17 のみ成立し
  12/15素数で反例 — rank-1構造はT3クロスチャートに宿る
  (両チャートがrank-1なら比E[a][sP]/E[a][P]がrank-1=Case Bになる)。

## 限界・次回

- 仮説T3-RANK1はconjectured(検証q≤61)。証明ルートはK3181 §8のまま:
  (i) ANCHOR-SWAP(ρの幾何学的正体)・(ii) 単一行チャートrank-1恒等式
  (T1cはK3183でproved済み)。T3-INVによりこのルートが閉じれば
  K3179 UWレーンとK3163/K3177 ker構造レーンが同時に全称化される。
- λ・μ因子の閉形式は未発見(u_P・epsP・tang_Dとの部分一致のみ)。
  閉形式が得られればμ-lawがprovedになりUWが無条件で従う。
- q=47,53はフル抽出データがmainにないため未検証(コアファイルのみ)。
