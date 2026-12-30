---
id: K8146
title: CAPS 積形式 (K8080) の全 jk 定理化 — R(t,jk)·Q_n(t) − D(t) ≡ 0 が両族 (num/cross) × 偶奇 n 両ケースで全称成立 (シンボリック s・gamma 代数、残差 c(t,s)·(t·Γ(t)−Γ(t+1)) が Γ 漸化式で恒等的に 0)。D = 2^half·B·O + FF(t−half−1, fl)·(t²+t−2n−2)、R = D/Q_n が全 jk で成立し、P = D (既約分子) は jk=3..22 で回帰確認 (K8076 閉形式 Q_n が既約分母と一致)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8080
  note: 定理P 積形式を全 jk 定理に昇格 (従来は散発的な jk での導出・恒等確認のみ)。偶奇 n の 2 パリティケース + 両族の計 4 ケースをシンボリック (t, s) で全称証明
- type: extends
  target: K8145
  note: G1b (全 jk 恒等式定理) と同一の engine 商 R・gamma 代数手法を積形式に適用。K8145 キットの G1 積形式チェック (jk=19..22、奇数 n 初確認) が本件の直接の引き金
- type: extends
  target: K8076
  note: 定理Q の閉形式 Q_n = 2^⌈n/2⌉(t−1)O_n が全 jk 証明の構成要素としてシンボリックに消費され、R = D/Q_n が全 jk で成立。jk=3..22 では Q_n が既約分母と厳密一致 (G2/G3 回帰)
- type: related
  target: K8062
  note: P/Q は定理W* 機械 (Sturm・N・マグニチュード) の入力多項式。全 jk 積形式により P の構造 (monic・deg ⌊jk/2⌋+1・2^half·B·O + FF 部分) が任意 jk で明示的に書ける
artifacts:
- path: research/experiments/caps-pform-alljk-20261230/README.md
  role: proof
  note: 全 jk 積形式定理の完全記述 (偶奇 n パリティ分割・D/Q_n 定義・G1 残差構造・スコープ)
- path: research/experiments/caps-pform-alljk-20261230/scripts/verify_pform_alljk.py
  role: verifier
  note: G1 (4 シンボリックケース) + G2 (jk=3..22 P=D・Q=Q_n 回帰) + G3 (表) fail-closed 検証器
- path: research/experiments/caps-pform-alljk-20261230/output/pform_alljk_verification.json
  role: evidence
  note: 全ゲート詳細 (all_pass: true、残差形式記録)
- path: research/experiments/caps-pform-alljk-20261230/MANIFEST.sha256
  role: manifest
scope: "w=3 の engine 商に関する代数的事実として全称主張: R·Q_n − D ≡ 0 (全 jk、両族、偶奇両ケース、有理関数としての恒等式)。jk=3..22 では P = D (既約分子・monic) と Q_n = 既約分母も回帰確認。P = D の全 jk 版 (gcd 声明)、P の根構造の全 jk 定理、新規閾値、w ≥ 4、d=1/d=0、11×11、ゲーム勝敗、CAPS verdict は主張しない。"
evidence: "G1: 4 ケース (num/cross × n=2s/n=2s+1) で cancel(together(R·Q_n − D)) → gammasimp の残差が c(t,s)·(t·Γ(t)−Γ(t+1)) 形 (8 checks)、Γ 漸化式 Γ(z+1) = zΓ(z) 適用で厳密に 0。定義域 t ≥ jk+1 = n+3 で分母非零。G2: jk=3..22 両族で derived P = expand(D)・derived Q = Q_n (80 checks)。G3: P monic deg ⌊jk/2⌋+1・LC(Q) = 2^(⌈n/2⌉+⌊n/2⌋) (40 checks)。ALL GATES PASS (~40秒)。engine は不使用 (engine 商と engine の同一性は K8145 G1b 定理を継承)。検証器: caps-pform-alljk-20261230"
---

# K8146: 積形式の全 jk 定理化 (K8080 の昇格)

## 定理 (全称・両族・偶奇両ケース)

n = jk−2 ≥ 1、half = ⌈n/2⌉、fl = ⌊n/2⌋
(偶数 n = 2s → half = fl = s、奇数 n = 2s+1 → half = s+1, fl = s)、
O_n(t) = ∏_{i=1}^{fl}(2t−2i−1) とおく。両族
(num: B = (1−2jk)t + (jk+2)、cross: B = (3−2jk)t + (jk+2)) に対して

**R(t, jk)·Q_n(t) − D(t) ≡ 0 (全 (t, s))**、
D(t) = 2^half·B(t)·O_n(t) + FF(t−half−1, fl)·(t²+t−2n−2)。

すなわち **R = D/Q_n が全 jk で成立**: K8076 閉形式分母を払うと
engine 商の分子は K8080 積形式を全 jk で持つ。

## 証明構造 (機械検証)

G1: 4 ケース (num/cross × n=2s/n=2s+1) それぞれで
cancel(together(R·Q_n − D)) → gammasimp の残差は
**c(t,s)·(t·Γ(t) − Γ(t+1))** 形 (c は普遍有理関数)。括弧内は
Γ の基本漸化式 Γ(z+1) = z·Γ(z) により恒等的に 0 → 適用で厳密 0。
定義域 t ≥ jk+1 = n+3 で遭遇分母はすべて非零
(t−2s−1 ≥ 4 / t−2s ≥ 3・t−s ≥ 3・2t−1 > 0)。

G2 (回帰): jk=3..22 両族で derived P (cancel/together の monic 分子)
= expand(D)・derived Q = Q_n。**Q_n が既約分母と厳密一致し
P = D** (従来の散発確認を全帯で回帰)。

G3 (表): P は monic・deg ⌊jk/2⌋+1、LC(Q_n) = 2^(⌈n/2⌉+⌊n/2⌋)。

## 意義

- K8062 機械 (Sturm・N・マグニチュード) への入力 P/Q が任意 jk で
  積形式から直接書ける: 今後の q*_j キットは導出の手作業を
  全く必要としない (K8145 の G1b と合わせて jk 依存作業が消滅)。
- 奇数 n の積形式成立が全称の一部として確定 (K8145 キットの
  jk=19,21 の確認点から昇格)。

主張しないこと: P = D の全 jk 版 (gcd 声明、jk > 22 は未証明)、
P の根構造の全 jk 定理、新規閾値、w ≥ 4、d=1/d=0、11×11
(verdicts 不消費)、ゲーム勝敗。

[証明・検証](../../experiments/caps-pform-alljk-20261230/README.md)
