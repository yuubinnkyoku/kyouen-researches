# 高速レーン 1308z (2026-12-24): S2-MASTER / ANCHOR-PHASE — S2-LAW 証明と PAR-CHAR

K3187 (1330z) の残課題 §10-1（S2-LAW の形式的証明と閉形式）と
§10-3（parallel の特徴づけ）への着手。1330z セッションが q=71 抽出を
実行中だったため、その残課題側（証明）を本セッションが担当した。

## ステップ 1: K レベル実装と FITS 規約の確認

explore_s2.py（K = GF(q²) 算術・模型定数ブリッジ・フィット）で
census 7 素数の (α_q, β_q) フィットが K3187 の FITS と完全一致すること
を確認（実装規約: kdet = x₀y₁ − x₁y₀、t = Tr(Y)/2、A = −kdet(Nu,Nv)、
B = kdet(Nv,n)、C = kdet(Nu,n)、split 座標）。乱数フレーム + generic M
でも S2-LAW が成立（9 素数・0 失敗）→ 正規化非依存性を確認。

## ステップ 2: S2-MASTER の発見と手証明

S2-LAW を「t について解く」形に書き直すと t² − 4·Dg²·s² = N(W)、
つまり **t² − 4·Dg²·(A²+BC) = N(W)** が本体と判明。3 ステップ証明:
(I) Y − Y^q = −4·Dg·A（補題 ALT: x·y^q − x^q·y = −kdet(x,y)·Dg）、
(II) 古典 Tr² − 4N = (x−x^q)²、(III) N(Y) = N(W) + 4·Dg²·BC（核心）。
(III) の最初の導出は項のまとめ方を誤り数値と不一致になったが、
Nv の項でペアにまとめ直すと ALT を 2 回適用するだけの 2 行証明に
収束（SYM2: kdet(x,n)y − kdet(y,n)x = kdet(x,y)n も録）。

## ステップ 3: 記号証明エンジン prove_s2law.py

sympy なしの環境のため純 Python の ℤ 係数多項式エンジン（dict 単項式、
変数 nu0..n1, Tg, eta, s, lam）を実装。K 乗法・conj・kdet・Tr・N を
多項式対で実装し、(I)(II)(III)(IV) と ANCHOR-PHASE (V)(VI)、C=0 ブロック
（C0-C, C0-W, C0-Y, C0-P1, C0-P2）の 11 恒等式をすべて零多項式として
確認。(V) の最初の実装は x2 の第 2成分を 8s ではなく定数 8 と書く
バグで FAIL——数値評価との差分比較（debug_v2.py）で特定・修正し
全 PASS。**ℤ 上の零多項式 ⟹ 任意の可換環で成立**（GF(q⁴) デッキ
レベルの独立検証は不要になった）。

## ステップ 4: 閉形式と χ-事実

- α_q = 1/(4·disc): フレームのみ。χ(α_q) = −1（disc 非平方）。
- β_q = −N(μ²)/(4·disc): χ(β_q) = chN = χ(−1)。補題 χ(N(x)) = χ_K(x)、
  μ² の K 非平方性 (μ²)^{(q²−1)/2} = μ^{q²−1} = −1 から。
  1330z の「χ(β_q) = chN (7/7)」の証明が完成。
- S-SIGN が proved に昇格（S2-MASTER + T-NEG + sqrt 規約）。
- verify_s2law.py で q=5..31 の 12 素数: 閉形式 == フィット、
  FITS 7/7、χ-事実、μ² K 非平方、すべて確認。

## ステップ 5: ANCHOR-PHASE とペアリング表

x± := t ± 2·Dg·s、Y± := Cn + 2(A±s)·Nu に対し x±·Y± = W·Y±^q が
s² = A²+BC を法とする多項式恒等式（census C≠0 行 716/716 で最初に
確認、のち記号証明）。位相形式 u± = φ(Y±) = θ^{cls(Y±)}。
C=0 行は Y± が退化するが、n = λNu の因数分解（W = Nu·Z、
Y = Nu·Z^q、Y^q = Nu^q·Z、t ∓ 2·Dg·A = Y/Y^q）で位相が完全に決まる:
s=−A → (x₊, c₁錨), (x₋, c₀錨); s=+A → 逆。ペアリング表として確定。
u₊u₋ = φ(μ²) から CLASS-SUM cls(Y₁)+cls(Y₂) = cls(μ²)。

## ステップ 6: PHASE-RHO と census 定数の説明

T-NEG + S-SIGN から u₊(ρa) = θ^h·u₋(a)。k(a)+k(ρa) = cls(μ²)+h が
census 7 素数の定数（2, 1, 11, 2, 4, 7, 17）と完全一致——
1330z が観測だけだった「行和の定数性」が定理になった。

## ステップ 7: PAR-CHAR（K3187 §10-3 の閉鎖）

位相関係 + ペアリング表で σ を 4 ケースに場合分け:
両方非 C0+ → swap、片方 C0+ → id、両方 C0+ → swap。
**σ = id ⟺ ペア内ちょうど1つの「C=0 かつ s=+A」行**。
census 51/51（C0+ 行 = q=17 row13, q=23 row6 の 2 行のみ = parallel
ペアそのもの、C0−–C0− ペア（q=13）は crossed、C0+–C0+ は非出現）。
最初の per-row 予測では C0+ 行の相手（C≠0 側）の sig を swap と
予測して 2 行不一致——σ がペア定数であること（flip の対称性）に
気づきペア法則に修正して 51/51。混合ペア C2b は PAR-CHAR + D-FORM で
単一符号法則 χ(A_{C0})·χ(s_{Cn}) = χ(−1)^{[crossed]} に簡約。

## 検証アーキテクチャ

- prove_s2law.py: 11 恒等式、零多項式 PASS（スタンドアロン）。
- verify_s2law.py: 960 乱数 K レベルデッキ（q=5..29、ランダム
  フレーム、25% C=0 強制）で (I)〜(VI) + C0 ブロック;
  模型定数で閉形式・χ-事実（q=5..31）; census ペア則。
- check_full51.py: 51 行 end-to-end（k 法則 + PAR-CHAR 予測、0 不一致）。
- check_pair_law.py: ペアタイプ構造集計。
- 依存: oddq_norm_model.py（0400z キット、git blob sha 確認）、
  anchor_invariants.json（1330z キット、sha256 一致確認）。

## 出版

- キット: research/experiments/oddq-s2phase-1308z-20261224/
  （README, notes, scripts×6, outputs×4, MANIFEST×2）
- K3188（新規）: S2-MASTER + S2-CLOSED + S2-CHI + ANCHOR-PHASE +
  PAIRING-TABLE + CLASS-SUM + PHASE-RHO + PAR-CHAR バンドル
- K3187（更新）: S2-LAW verified → proved、S-SIGN derived → proved、
  残課題 §10-1/§10-3 閉鎖、PAR-MIX → PAR-CHAR 吸収
- claim: research/claims/2026-12-24-1308z-oddq-s2phase.md

## 残課題（次回）

1. κ₁ 単独の値公式（K3187 §10-4）。ANCHOR-PHASE で未決定自由度は
   GF(q)* スケールのみに純化済み。
2. 混合ペア C2b の符号法則 χ(A_{C0})·χ(s_{Cn})（§10-2）。
3. cls(Y_i) の行不変量閉形式（torus_dlog なしの k 予測式）。
4. q=29..47 census 拡大（PAR-CHAR・ペアリング表の追加検証）。
