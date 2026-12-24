---
id: K3190
title: "KAP-SCALE: κ値の行内スカラー分解（PHI-EQV の節分解 Y_i = kap_i·g2^{c_i}、kap_i ∈ GF(q)* に基づき、κ₁ = (kap_1^{ρa}/kap_2^a)·N(g2)^{w₁}（swap; id は同側）、w₁ = (c₁^{ρa}−c₂^a−h)/(q+1) ∈ ℤ ラップカウント、χ(N(g2)) = −1）+ Y-PROD（Y₁Y₂ = W·C² (C≠0) / W·A² (C=0)、W = n²−4NuNv は正規化フレーム定数）+ KAP-PROD-R（kap₁kap₂ = W·P/g2^{c₁+c₂}）+ SCALE-C2B（χ(r_a)·χ(r_{ρa})·(−1)^{w₁+w₂} = −1、r_a = kap₁/kap₂、κ を使わない純行不変量 χ-恒等式）——K3187 §10-4 は行あたり1ビット u_a = χ(kap₁^a) に帰着（N-ANCHOR: χ(N(Y_i)) = (−1)^{c_i} は恒等式で u_a の情報を運ばない）"
kind: proposition
status: proved (Y-PROD, KAP-SCALE, KAP-PROD-R, SCALE-C2B, ROW-ID, PARTNER-SYM, §10-4 帰着。いずれも C2-EXIST フレーム（F1/F2 census 仮定）+ sqrt 規約の前提で、ANCHOR-PHASE・D-FORM・PHI-EQV・C2b-ALL・CHI-ETA などの proved 要素から導出) + computed (census 51 行・27 ペアで全 8 検証族 0 失敗、κ は ratio 法による独立再計算と照合、18因子プール ≤3 因子積の負探索で u_a/χ(kap₂)/χ(r) に適合なし——有限探索であり非存在証明ではない) + observed (N(Nu) = 1 が 46/51 行、例外 5 行は未説明・規約依存)
topics: oddq, cprime, quadratic-character, anchor, involution, chart, invariant, norm-model
aliases: [KAP-SCALE, Y-PROD, KAP-PROD-R, SCALE-C2B, ROW-ID, PARTNER-SYM]
relations:
  - type: extends
    target: K3187
    note: "残課題 §10-4（κ₁ 単独の値公式）への構造的進展。κ₁ の値は行内スカラー kap_i と既知定数 N(g2) の既知冪に完全分解され（KAP-SCALE）、未知は行あたり1ビット u_a = χ(kap₁^a) に純化。§10-4 は未閉鎖（u_a の公式は残る）"
  - type: depends_on
    target: K3187
    note: "PHI-EQV（節分解の存在と一意性）、D-FORM（det = −4sC²/4A³）、KAP-PROD（ρ-不動行で κ₁κ₂ = η^{-1}）、FIXED-CHAR を前提として使用"
  - type: depends_on
    target: K3188
    note: "ANCHOR-PHASE（x±Y = W·Y^q ペアリング、Y-PROD の証明の脚）、S-SIGN、S2-MASTER の系（C=0 行で s² = A²）を前提として使用"
  - type: depends_on
    target: K3189
    note: "C2b-ALL（全ペアタイプで χ(κ₁κ₂) = −1、SCALE-C2B の導出で使用）と CHI-ETA（χ(N(g2)) = χ(η) = −1、ラップの χ への寄与 (−1)^w の根拠）を前提として使用"
  - type: related
    target: K3181
    note: "RHO-TRANSFER の κ₁ 値公式要件が「行あたり1ビット u_a」に縮小。SCALE-C2B は C2b の行不変量版の独立な表現（κ を経由しない）。RHO-TRANSFER の未証明要素は u_a の公式とチャート rank-1 恒等式（1100z §8-4）のみ"
artifacts:
  - path: research/experiments/oddq-kapscale-1308z-20261224/notes/notes-1308z-kap.md
    role: proof
    note: "証明ノート: §1 節分解、§2 Y-PROD 証明、§3 KAP-SCALE 証明（ラップカウントの整数性と χ(N(g2)) = −1）、§4 KAP-PROD-R、§5 SCALE-C2B、§6 ROW-ID/PARTNER-SYM、§7 §10-4 帰着と負探索、§8 N(Nu) 観察、§9 検証、§10 エピステミック区分表、§11 残課題"
  - path: research/experiments/oddq-kapscale-1308z-20261224/scripts/probe_kappa_scale.py
    role: verifier
    note: "q=5..23 の 51 行・27 ペアで W-CONST/Y-PROD/KAP-PROD-R/K-DECOMP（ラップ込み、κ は ratio 法で独立再計算と照合）/ROW-ID/PARTNER-SYM/CHI-NG2/SCALE-C2B の全 8 検証族 0 失敗。行データは出版済み anchor_invariants.json と 51/51 一致"
  - path: research/experiments/oddq-kapscale-1308z-20261224/scripts/search_kap_chi.py
    role: verifier
    note: "§7 の負探索: 18因子標準行不変量プールの ≤3 因子積全列挙を χ(kapS1)/χ(kapS2)/χ(r) の3対象に照合、51 行すべてでの一致を要求、適合なし（最良 8〜10/51）"
  - path: research/experiments/oddq-kapscale-1308z-20261224/outputs/probe_kappa_scale.log
    role: log
    note: "全 8 検証族の実行ログ（7 素数、0 失敗）"
  - path: research/experiments/oddq-kapscale-1308z-20261224/outputs/search_kap_chi.log
    role: log
    note: "負探索の実行ログ（3 対象とも NONE）"
  - path: research/experiments/oddq-kapscale-1308z-20261224/outputs/kap_scale_q5-23.json
    role: data
    note: "行ごとの kap_i、χ(kap_i)、cls、ラップカウント、行不変量の完全記録（u_a 公式探索用データ）"
  - path: research/experiments/oddq-kapscale-1308z-20261224/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-kapscale-1308z-20261224/MANIFEST-dependencies.txt
    role: manifest
date: 2026-12-24
---

# KAP-SCALE: κ値の行内スカラー分解と §10-4 の1ビットへの帰着

## 定理 Y-PROD（proved）

**Y₁·Y₂ = W·C²（C≠0 行）/ W·A²（C=0 行）**。W = n²−4NuNv は正規化
の下でフレーム定数（W = μ²、全行共通）。

証明: C≠0 では ANCHOR-PHASE（K3188）の x±-ペアリング
x₋Y₁ = WY₁^q、x₊Y₂ = WY₂^q から
det = kdet(Y₁,Y₂) = Y₁Y₂(x₋−x₊)/(W·Dg) = −4s·(Y₁Y₂/W)、
D-FORM det = −4sC² と比較。C=0 では K3188 ペアリング表の因数分解
Y₁Y₂ = A²·Nu·Z = A²·W（Z = λ²Nu−4Nv）。∎

## 定理 KAP-SCALE（proved）

PHI-EQV の節分解により各行 a の各アンカーは一意に
Y_i^a = kap_i^a·g2^{c_i^a}（kap_i^a ∈ GF(q)*、c_i = cls(Y_i^a)）。
κ₁ の定義 Y₁^{ρa} = κ₁·τ_K·Y₂^a（swap; id は同側）に代入すると

**κ₁(a) = (kap_1^{ρa}/kap_2^a)·N(g2)^{w₁}、
w₁ = (c₁^{ρa}−c₂^a−h)/(q+1) ∈ ℤ**

（PHI クラスシフト c₁^{ρa} ≡ c₂^a+h (mod q+1) の q+1 倍数分の
ラップ。g2 の位数は q²−1 なので g2^{k(q+1)} = N(g2)^k が残る）。
census 27 ペアで w ∈ {−1, 0}。**χ(N(g2)) = −1**（CHI-ETA: η = N(g2)、
χ(η) = χ_K(g2) = −1）ゆえ、ラップは χ に (−1)^w を寄与する。
κ の値が持つ「クラス情報を超えた K レベル情報」の正体は行内スカラー
kap_i の比と、既知定数の既知冪のみ。

## 定理 KAP-PROD-R / 系 SCALE-C2B（proved）

**kap₁·kap₂ = W·P/g2^{c₁+c₂}**（P = C²/A²、Y-PROD から即時）。
r_a := kap₁/kap₂ とおくと χ(r_a) は行不変量で計算でき、
χ(κ₁κ₂) = χ(r_a)·χ(r_{ρa})·(−1)^{w₁+w₂} と C2b-ALL
（χ(κ₁κ₂) = −1）から:

**χ(r_a)·χ(r_{ρa})·(−1)^{w₁+w₂} = −1**（全 ρ-ペア）

—— κ を経由しない純行不変量の χ-恒等式（census 27 ペア 0 失敗、
w の整数性を含む）。

## 補題 ROW-ID / PARTNER-SYM（proved）

- ROW-ID（C≠0 行）: kdet(Y_i,Nu) = −C²、kdet(Y₁,Nv) = −(A−s)²、
  kdet(Y₂,Nv) = −(A+s)²、kdet(Y₁,n) = 2C(A−s)、kdet(Y₂,n) = 2C(A+s)。
- PARTNER-SYM: κ₁(ρa) = (η·κ₂(a))^{-1}（swap）/ (η·κ₁(a))^{-1}（id）。

## §10-4 の帰着（proved）と負探索（computed）

χ(κ₁(a)) = χ(kap_1^{ρa})·χ(kap_2^a)·(−1)^{w₁} であり、χ(r_x) =
χ(kap_1^x)·χ(kap_2^x) は KAP-PROD-R により行データから計算可能、
χ(kap_2^a) = χ(r_a)·u_a。よって **κ₁ 値公式 ⟺ 行あたり1ビット
u_a := χ(kap₁^a)**:
χ(κ₁(a)) = u_{ρa}·u_a·χ(r_a)·(−1)^{w₁}。

**恒等式 N-ANCHOR（proved; 51/51）**: χ(N(Y_i^a)) = (−1)^{c_i^a}
（N(Y_i) = kap_i²·η^{c_i}、χ(η) = −1 から。χ_K は GF(q)* 上自明:
χ_K(x) = χ(x)^{q+1} = 1）。N(Y₁) は c₁ のパリティを超える情報を
全く運ばず、u_a は kap₁² = N(Y₁)·η^{−c₁} の平方根の符号として
残る自由ビットである。
**エラッタム**: 本項目の初版は「u_a = χ(N(Y₁^a))·(−1)^{c₁^a}」
（χ_K(kap₁) を χ(kap₁) と誤認）と記載していたが、これは N-ANCHOR
により常に +1 となり census データ（χ(kap₁) = −1 が 27/51 行）で
反駁されるため訂正した。帰着自体（1ビット/行）は影響を受けない。

負探索: u_a、χ(kap₂)、χ(r) を標準 18 因子プール（χ(A),χ(B),χ(C),
χ(s),χ(t),χ(det),chN,χ(±2),χ(N(Nu)),χ(N(Nv)),(−1)^{τ},(−1)^{c_i},
(−1)^{cls(Nu)},(−1)^{fixed},(−1)^{[C=0]},(−1)^{[sig=id]}）の
≤3 因子積で表せるか全列挙——**51 行すべてに適合する候補なし**
（最良 8〜10/51）。有限な負探索であり、非存在証明ではない。
u_a の公式は行不変量の単純文字積の外にある。

## 観察（observed、未説明）

N(Nu) = Nu^{q+1} = N_{E/q}(u0) が 51 行中 46 行で 1
（例外: q=13 row23、q=17 row27/31、q=23 row34/45）。
模型規約（正規化 + 正準点代表）依存。

## 検証（証明の一部ではない）

probe_kappa_scale.py（q=5..23、51 行・27 ペア）: W-CONST、Y-PROD、
KAP-PROD-R、K-DECOMP（κ は ratio 法で独立再計算し照合）、ROW-ID、
PARTNER-SYM、CHI-NG2、SCALE-C2B の全 8 検証族 **0 失敗**。
search_kap_chi.py: 負探索再現。行データ A,B,C,s,t,det,sig,clsY,tau,k12
は出版済み anchor_invariants.json と 51/51 一致。

## エピステミック区分

| 命題 | status |
|---|---|
| Y-PROD（Y₁Y₂ = W·C²/A²、W フレーム定数） | **proved**（ANCHOR-PHASE + D-FORM + ペアリング表から。C2-EXIST フレーム + sqrt 規約の前提） |
| KAP-SCALE（κ = 行内スカラー比 × N(g2)^ラップ、χ(N(g2)) = −1） | **proved**（節分解 + PHI クラスシフトから） |
| KAP-PROD-R（kap₁kap₂ = W·P/g2^{c₁+c₂}） | **proved**（Y-PROD から即時） |
| SCALE-C2B（χ(r_a)χ(r_{ρa})(−1)^{w₁+w₂} = −1） | **proved**（KAP-SCALE + KAP-PROD-R + C2b-ALL から） |
| ROW-ID / PARTNER-SYM | **proved**（初等） |
| §10-4 帰着（κ₁値公式 ⟺ 1ビット/行 u_a） | **proved**（KAP-SCALE + KAP-PROD-R から; χ(κ₁) = u_{ρa}·u_a·χ(r_a)·(−1)^{w₁}） |
| N-ANCHOR（χ(N(Y_i)) = (−1)^{c_i}、恒等式） | **proved**（節分解 + CHI-ETA から; 51/51。初版の誤公式の訂正） |
| 負探索「≤3因子積で表せない」 | **computed**（有限探索、非存在証明ではない） |
| census 51 行・27 ペアの照合 | computed（検証は証明の一部ではない） |
| N(Nu) = 1（46/51） | **observed**（未説明、規約依存） |

## 残課題

1. u_a = χ(kap₁^a) の公式（§10-4 の最後の1ビット。方向:
   N(Y₁) = θ^{c₁}Y₁² の K レベル構造、接線点との関係）。
2. チャート rank-1 恒等式（1100z §8-4）。
3. q=29..47 への KAP-SCALE 拡大検証（K3188 §残課題4 と共通）。
