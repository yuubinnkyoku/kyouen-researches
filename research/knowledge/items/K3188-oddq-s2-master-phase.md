---
id: K3188
title: "S2-MASTER: S2-LAW の証明と閉形式（t² − 4·Dg²·(A²+BC) = N(W) は ℤ 係数多項式恒等式、α_q = 1/(4·disc)、β_q = −N(μ²)/(4·disc)、χ(α_q) = −1、χ(β_q) = chN）+ ANCHOR-PHASE（x±·Y± = W·Y±^q、トーラス位相 = 錨クラス、CLASS-SUM、PHASE-RHO k(a)+k(ρa) = cls(μ²)+h）+ PAR-CHAR（σ = id ⟺ ペア内ちょうど1つの C0+ 行）——K3187 残課題 §10-1・§10-3 閉鎖、S-SIGN proved 昇格"
kind: proposition
status: proved (S2-MASTER, S2-CLOSED, S2-CHI, S-SIGN, ANCHOR-PHASE, PAIRING-TABLE, CLASS-SUM, PHASE-RHO; PAR-CHAR は C2-EXIST フレーム内 proved = F1/F2 census 仮定は K3187 と同様に残る) + computed (census FITS 7/7、51 行位相・ペア則、960 乱数デッキ q≤29、閉形式 12 素数 q≤31 の機械検証)
topics: oddq, cprime, quadratic-character, anchor, involution, torus, norm-model, polynomial-identity
aliases: [S2-MASTER, S2-CLOSED, S2-CHI, ANCHOR-PHASE, PAIRING-TABLE, CLASS-SUM, PHASE-RHO, PAR-CHAR]
relations:
  - type: proves
    target: K3187
    note: "残課題 §10-1（S2-LAW の形式的証明と (α_q, β_q) の閉形式）を閉鎖。S2-LAW は verified → proved、S-SIGN は derived → proved に昇格。§10-3（parallel の特徴づけ）も PAR-CHAR で閉鎖"
  - type: depends_on
    target: K3187
    note: "T-NEG（t_{ρa} = −t_a、proved）と PHI-EQV（φ(y) = y^q/y による クラスシフト ⟺ GF(q)* 比例）を前提として使う。ANCHOR-PHASE の位相形式 u± = φ(Y±) と PAR-CHAR の場合分けはこの2つとペアリング表から従う"
  - type: related
    target: K3181
    note: "ANCHOR-SWAP (C2) の σ ∈ {id, swap} に対し、PAR-CHAR が σ の値を行タイプ (C, s vs A) で完全決定する。RHO-TRANSFER の未証明要素は κ₁ 単独の値公式（K3187 §10-4）と混合ペア C2b の符号法則（§10-2）に縮小したまま"
  - type: related
    target: K3185
    note: "C=0 行の錨（c₀ 側 = A·Nu、c₁ 側 = A·(λ²Nu−4Nv)）の位相が PAIRING-TABLE で proved 化。TAN-C0/TAN-C1 の錨等式と接続"
  - type: related
    target: K3186
    note: "TAN-C1 の y₁ = −A/α と本項の α_q = 1/(4·disc) を合わせると C=0 行の c₁ 錨の K レベル値も閉じる"
artifacts:
  - path: research/experiments/oddq-s2phase-1308z-20261224/notes/notes-1308z.md
    role: proof
    note: "証明ノート: §1 S2-MASTER 3ステップ証明（補題 ALT・SYM2）・§2 閉形式と χ-事実・§3 ANCHOR-PHASE・§4 ペアリング表と C=0 構造・§5 PHASE-RHO・§6 PAR-CHAR・§8 エピステミック区分表・§9 残課題"
  - path: research/experiments/oddq-s2phase-1308z-20261224/scripts/prove_s2law.py
    role: verifier
    note: "記号証明器: ℤ 係数多項式エンジン（dict 単項式、変数 nu0..n1,Tg,eta,s,lam）で 11 恒等式 (I)(II)(III)(IV)(V)(VI)(C0-*) を零多項式として検証。スタンドアロン・依存なし。これが S2-MASTER/ANCHOR-PHASE の証明の機械検証"
  - path: research/experiments/oddq-s2phase-1308z-20261224/scripts/verify_s2law.py
    role: verifier
    note: "数値検証: 960 乱数 K レベルデッキ（q=5..29、25% C=0 強制）で (I)〜(VI)・C0 ブロック、模型定数で閉形式 α/β がフィットと一致 + FITS 7/7 + χ(α)=−1 + χ(β)=chN + μ² K 非平方（q=5..31 の 12 素数）"
  - path: research/experiments/oddq-s2phase-1308z-20261224/scripts/check_full51.py
    role: verifier
    note: "census 51 行 end-to-end: k(a) = x₊-ペア錨クラス（ペアリング表）と sig = PAR-CHAR 予測、0 不一致"
  - path: research/experiments/oddq-s2phase-1308z-20261224/outputs/prove_s2law.log
    role: log
    note: "記号証明の実行ログ（11 恒等式 PASS）"
  - path: research/experiments/oddq-s2phase-1308z-20261224/outputs/verify_s2law.log
    role: log
    note: "数値検証の実行ログ（960 デッキ、12 素数閉形式、census ペア則）"
  - path: research/experiments/oddq-s2phase-1308z-20261224/outputs/check_full51.log
    role: log
    note: "51 行 end-to-end 検証ログ（0 不一致）"
  - path: research/experiments/oddq-s2phase-1308z-20261224/outputs/check_pair_law.log
    role: log
    note: "ペアタイプ構造集計ログ"
date: 2026-12-24
---

# S2-MASTER / ANCHOR-PHASE / PAR-CHAR: S2-LAW の証明と錨位相定理

## 定理 S2-MASTER（proved: ℤ 零多項式）

任意の可換環上（特に任意の GF(q²) フレーム (Tg, η)、任意の
(Nu, Nv, n) ∈ K³）で

  **t² − 4·Dg²·(A² + B·C) = N(W)**

（Y = nn^q − 4NuNv^q、t = Tr(Y)/2、W = n² − 4NuNv、
A = −kdet(Nu,Nv)、B = kdet(Nv,n)、C = kdet(Nu,n)、Dg² = Tg²−4η = disc）。

証明: (I) Y − Y^q = −4·Dg·A（補題 ALT: x·y^q − x^q·y = −kdet(x,y)·Dg）、
(II) 古典 Tr(x)² − 4N(x) = (x−x^q)²、
(III) N(Y) = N(W) + 4·Dg²·B·C（Nv でまとめて ALT を 2 回、
補題 SYM2 も利用可）、(IV) 組み立て。
prove_s2law.py が (I)〜(IV) を ℤ 係数の零多項式として機械検証
（任意の q・フレーム・GF(q⁴) デッキレベルで成立）。

## 系 S2-CLOSED / S2-CHI（proved）

正規化 W = μ²（μ = τ·τ_K、μ^{q²} = −μ）の下で
  **s² = A²+BC = α_q·t² + β_q、α_q = 1/(4·disc)、β_q = −N(μ²)/(4·disc)**。
- α_q はフレームのみで決まり正規化に非依存。
- χ(α_q) = χ(disc) = **−1**（既約性 ⟺ disc 非平方）。
- **χ(β_q) = chN = χ(−1)**: 補題 χ(N(x)) = χ_K(x) と μ² の K 非平方性
  （(μ²)^{(q²−1)/2} = μ^{q²−1} = −1）から。
- **S-SIGN s_{ρa} = s_a は proved に昇格**（S2-MASTER + T-NEG ⟹ s² の ρ-不変 + sqrt 規約）。

census FITS（K3187 §7 の表）と閉形式が 7/7 一致、q=5..31 の 12 素数で
フィットとも一致（verify_s2law part2）。

## 定理 ANCHOR-PHASE（proved: mod s² = A²+BC の ℤ 零多項式）

x± := t ± 2·Dg·s、Y± := C·n + 2·(A ± s)·Nu に対し
  **x₊·Y₊ = W·Y₊^q、x₋·Y₋ = W·Y₋^q**。
位相形式（W = μ²）: u± := x±/μ² = φ(Y±) = θ^{cls(Y±)}——
**トーラス位相は x± とペアする錨のクラスそのもの**。
census で観測されていた「k = 錨クラス」（49/51 + parallel 2 行）の完全説明。

**ペアリング表（proved）**: x± がペアする公開錨は行タイプで決まる:
C≠0 → (x₊,Y₂), (x₋,Y₁); C=0・s=−A → (x₊, c₁ 錨 = A·Z), (x₋, c₀ 錨 = A·Nu);
C=0・s=+A → 逆。導出は C=0 因数分解 n = λ·Nu（λ ∈ GF(q)*）、
W = Nu·Z、Y = Nu·Z^q、Y^q = Nu^q·Z（Z = λ²Nu − 4Nv）と普遍恒等式
t − 2·Dg·A = Y、t + 2·Dg·A = Y^q（(I) の言い換え）。

**系 CLASS-SUM（proved）**: cls(Y₁) + cls(Y₂) = cls(W) = cls(μ²)。
**系 PHASE-RHO（proved）**: u₊(ρa) = θ^h·u₋(a) より
  **k(a) + k(ρa) = cls(μ²) + h (mod q+1)**
（census 7 素数の定数 q=5:2, 7:1, 11:11, 13:2, 17:4, 19:7, 23:17 と完全一致）。

## 定理 PAR-CHAR（proved, C2-EXIST フレーム内）

**σ(a) = id（parallel）⟺ ρ-ペア {a, ρa} のうちちょうど一方が
「C = 0 かつ s = +A」型（C0+）**。両方 C0+ / 両方非 C0+ は swap。

証明: PHASE-RHO の cls(x₊-ペア錨(ρa)) = cls(x₋-ペア錨(a)) + h と
ペアリング表で 4 ケース（A: 両方非 C0+ → swap、B/C: 片方 C0+ → id、
D: 両方 C0+ → swap）に場合分け、PHI-EQV で確定。
census 51/51（C0+ 行は q=17 row13・q=23 row6 の 2 行のみ、いずれも
parallel、相手の C≠0 側も id。C0−–C0− ペア（q=13）は crossed）。

**帰結**: 混合ペア C2b（K3187 §10-2）は単一符号法則
χ(A_{C0})·χ(s_{Cn}) = χ(−1)^{[crossed]} に簡約（PAR-CHAR + D-FORM）。

## 検証（証明の一部ではない）

- prove_s2law.py: 11 恒等式すべて零多項式 PASS（スタンドアロン）。
- verify_s2law.py: 960 乱数デッキ（q=5..29）で全恒等式;
  閉形式・χ-事実・K 非平方を q=5..31 で確認。
- check_full51.py: 51 行 k 法則 + PAR-CHAR 予測 0 不一致。
- anchor_invariants.json（1330z キット、sha256 一致確認）を使用。

## 残課題

1. κ₁ 単独の値公式（K3187 §10-4）。ANCHOR-PHASE により未決定自由度は
   GF(q)* スケールのみに純化。
2. 混合ペア C2b の符号法則 χ(A_{C0})·χ(s_{Cn})（§10-2、PAR-CHAR で
   必要な値の組は確定済み）。
3. cls(Y_i) の行不変量による閉形式（torus_dlog なしで k を予測）。
4. q=29..47 census 拡大（PAR-CHAR・ペアリング表の追加検証。
   q=29, 31 の閉形式は本項で既に検証済み）。
