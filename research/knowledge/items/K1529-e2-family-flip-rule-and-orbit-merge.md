---
id: K1529
title: "e2-族 flip 存在則の統一（向き反転元が存在するのは第2点のe1係数 v1=0 と同値・g(e2)=(b,0,d,c2) のe1係数は常に0という一行証明）+ 明示 flip 族（ケースC {l_[−μv2,μ,−(1+μ²v2²)/μ,μv2]κ(−v3(μv2+1),μv3,x3)} 位数 q(q−1)・ケースD {l_[−1,0,c,−1]κ(c0,−t,x3)} 位数 q³）が K1522 の P2 Weyl swap 族と P3 t0 swap 族（K1526）を正規化形で厳密再生し P1/P4 の swap なしを単一条件で説明、|Stab_unord|=|Stab_ord|+|flip| で K1521 無秩序位数表を再生 + 系: スライス {(e2,e2+tp0)} はトーラス l_[a,0,0,a⁻¹] で単一順序対軌道に合流（K1527系Dとの対照を第1点安定化群のトーラス自由度で統一説明）+ K1528 master equation の独立第2導出（双実装一致）"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w56, e2-family-flip-rule, slice-orbit-merge]
relations:
  - {type: extends, target: K1528, note: "K1528次候補(b)「無秩序化（swap族）のmaster equation化」を解決。flip存在はケース条件 v1=0（ケースA/B vs C/D/E）と同値で、ケースC/D の flip 族の明示閉形式が K1522 の swap 族表の e2 側全行を統一再生。本セッションは K1528 と並走して同一 master equation・同一ケース族を独立導出（双実装一致・w56.js T1/T2/T4 が w55 の族を再現）。"}
  - {type: extends, target: K1522, note: "swap∈{0,fix}則のe2-族における統一理由付け: flip存在⟺v1=0。明示flip族はP2 swap族{l_[[0,b],[c,0]]κ(0,0,x3):bc=−1}（μ=1でWeyl元s・s²=l_{−I}）とP3 swap族{l_[−1,0,c,−1]κ(c0,−1,x3)}（K1526のt0を含む）を正規化形で厳密再生し、P1/P4のswapなしも出る。e1-族側はK1527定理Gが既に統一（両族でK1522表の全行が閉じた）。"}
  - {type: extends, target: K1521, note: "|Stab_unord| = |Stab_ord| ⊔ |flip| の非交和として無秩序位数表（P1: q(q−1)・P2: 2q(q−1)・P3: 2q³・P4: q）を構成的に再生。"}
  - {type: extends, target: K1527, note: "系（軌道合流）: スライス{(e2,e2+tp0)} の q−1 対はトーラス l_[a,0,0,a⁻¹] のスカラー a⁻¹ で互いに移り単一順序対軌道+同一安定化群。K1527系D（e1-族 P(e2,t) はtごとに別軌道）との対照を「Stab(e2)=N にはトーラス自由度が残り Stab(e1)=L にはない」で統一説明。"}
artifacts:
  - {path: research/experiments/w56-e2-family-flip-rule-20261202/w56-PROOF.md, role: proof, note: "定理B（flip存在則の証明と明示族・既知族の再生）・定理C（軌道合流）・§0 K1528とのケース対応表（I-a/I-b/II-a/II-b/P0 ↔ A–E・同一master equationの独立導出記録）・備考（ケースE ペア(e2,p0)はflipなし: b=d=0でdet=0）"}
  - {path: research/experiments/w56-e2-family-flip-rule-20261202/w56.js, role: verifier, note: "独立実装。q∈{2,3,4,5,7,8,9,11,13,16,25,27}でS1..S5/T1..T9全ALL PASS（pass 30/30）。T5はflip族の反転性+G0全域exhaustive逆列挙（構造プレフィルタ g(e2)~v はflip定義の必要条件で全域。q≤13はuniverse内全v・q=13で2,378v）。T1/T2/T4はK1528ケース族の第2実装再現"}
  - {path: research/experiments/w56-e2-family-flip-rule-20261202/README.md, role: manifest, note: "主張表・再現方法・実行環境開示"}
  - {path: research/experiments/w56-e2-family-flip-rule-20261202/outputs/w56_q13.txt, role: output, note: "q=13（universe内全2,378 v）ALL PASS・2.9s"}
---

# K1529: e2-族 flip 存在則の統一とスライス軌道合流

## 定理B（flip 存在則・全称・全標数）

第1点 e2 の順序対 (e2, v)（v ≁ e2, p0）に向き反転元（g(e2) ~ v かつ g(v) ~ e2）が存在するのは
**v1 = 0 と同値**（g(e2) = (b, 0, d, c2) の e1 係数は基本式から常に 0）。
存在するとき flip 元の全体は（K1528 のケース表示で）:

- **ケースC**（v = e0+v2e2+v3p0）: {l_[−μv2, μ, −(1+μ²v2²)/μ, μv2]κ(−v3(μv2+1), μv3, x3)}
  （μ ∈ F_q^*, x3 ∈ F_q、位数 q(q−1)）
- **ケースD**（v = e2+tp0, t≠0）: {l_[−1,0,c,−1]κ(c0,−t,x3)}（位数 q³）

P2 代表（ケースC・v2=v3=0）では前者は K1522 の P2 swap 族（bc=−1、μ=1 で Weyl 元 s、
s²=l_{−I}）に、P3 代表（ケースD・t=1）では後者は K1522/K1526 の P3 swap 族
（t0 = l_{−I}κ(0,−1,0) ∈ 族、t0²=id）に厳密一致し、P1（ケースB）・P4（ケースA）の
swap なしも v1≠0 から出る。|Stab_unord| = |Stab_ord| + |flip|（非交和）により
K1521 の無秩序位数表が再生される。ケースE（ペア (e2,p0)）には flip がない
（g(e2) ~ p0 は b=d=0 を強制し det M = 0 で矛盾）。

e1-族側は K1527 定理G が既に統一しており、両族で K1522 の swap 族表の全行が
「第1点ごとの flip 存在則」から閉じた。

## 系（スライス軌道合流）

l_[a,0,0,a⁻¹] は (e2, e2+tp0) を単一スカラー a⁻¹ で (e2, e2+atp0) に移す。
ゆえにスライス {(e2, e2+tp0) : t≠0} の q−1 対は**ただ一つの順序対 G0-軌道**に属し
ケースD の同一安定化群 {l_[1,0,c,1]κ(c0,0,x3)} を共有する。
K1527 系D（e1-族は t ごとに別軌道）との対照は、Stab(e2) = N に残るトーラスの
射影スカラーが第2点の p0 係数を再スケールできるかどうかで統一説明される。

## K1528 の独立補強

本セッションは K1528（w55・並走セッション）と独立に同一の master equation
g(v) = (a v0, v1, c v0 + c0a⁻¹v1 + a⁻¹v2, c0v0 + x3v1 + v3) とケース族 A–E に到達した
（w56-PROOF.md §0 に対応表）。w56.js の T1/T2/T4 が第2実装として K1528 のケース族を
再現する（T4 は K1525 の P1–P4 明示族との set-equality）。

## 現在の根拠

- 証明: w56-PROOF.md（成分比較・全標数で有効）。
- 機械検証: w56.js が q ∈ {2,3,4,5,7,8,9,11,13,16,25,27} で S1..S5/T1..T9 全 ALL PASS
  （pass 30/30。T5 は q≤13 universe 内全 v での G0 全域 flip exhaustive、
  T6 は K1522/K1526 既知族との set-equality、T9 はケースE の flip なし）。

## 限界・開示

- T2 の逆方向列挙は q ≥ 11 で stride サンプリング（証明は全称・正方向は全 q 全数）。
- T5 の exhaustive 列挙は q ≥ 16 でサンプル v（q ≤ 13 は全 v）。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1489/K1504/K1505/K1506/K1525/K1527/K1528
  と同じ慣例的開示）。
- 標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全 closure class は
  全時点 UNKNOWN・verdict 不消費・k-chain 測定なし・WIN 行裁定は chain owner 待ち。
