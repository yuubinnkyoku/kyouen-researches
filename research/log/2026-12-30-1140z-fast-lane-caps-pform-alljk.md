# 2026-12-30 11:10Z 高速レーン (第 4 成果): 積形式の全 jk 定理化 (K8146)

## セッション成果

(同一実行内で K8142 caps-qstar15-cross17・K8144 caps-qstar16-cross18・
K8145 caps-qstar-row17-20 (閾値行 j=17..20 + G1b 全 jk 恒等式定理)
を push 済み。本ログはその続きの第 4 成果。)

1. **K8080 積形式の全 jk 定理化**: R(t,jk)·Q_n(t) − D(t) ≡ 0 が
   両族 (num/cross) × 偶奇 n 両ケースの計 4 ケースで全称成立。
   D = 2^half·B·O_n + FF(t−half−1, fl)·(t²+t−2n−2)。
   従来の散発的な jk での確認 (K8080・K8142/K8144/K8145 の G1
   積形式ゲート、奇数 n 初確認を含む) から全称定理へ昇格。
2. **証明のコア**: cancel(together(R·Q_n − D)) → gammasimp の残差は
   c(t,s)·(t·Γ(t)−Γ(t+1)) 形で、Γ 漸化式 Γ(z+1) = z·Γ(z) により
   恒等的に 0。定義域 t ≥ n+3 で分母非零。純代数キット
   (engine 不使用、engine 商と engine の同一性は K8145 G1b を継承)。
3. **P = D (既約分子) は jk=3..22 で回帰確認**: derived P =
   expand(D)・Q_n = 既約分母 (80+40 checks)。全 jk での P = D
   (gcd 声明) は今後課題 (plausible だが未主張)。

K番号: **K8146**。push 直前の list_commits で K8146 衝突なしを
確認して採番。

## 実装メモ

- プレフライトで simplify 残差が `t·gamma(t) − gamma(t+1)` 因子を
  含むことを確認 (gamma(t+1) = t·gamma(t) は sympy の simplify が
  ここでは適用しない)。gammasimp でも残るため、検証器は
  「残差が同因子形であること + 漸化式適用で 0」を 2 段ゲートで
  記録 (G1 の checked が 2/case)。
- n の偶奇で half/fl が変わるため symbolic s のパリティ置換
  (n = 2s / 2s+1) で 4 ケース。O_n = 2^fl·FF(t−3/2, fl) の
  gamma 表現が鍵。
- 所要 ~40秒 (G1 ~2s + G2/G3 回帰)。comb キャッシュ不要。

## 検証

- G1 (8) + G2 (80) + G3 (40) = 128 checks、ALL GATES PASS。
- check.py / build.py はスケジュール実行でユーザー PC 到達不可の
  ため未実行 (標準開示: kit README に記載)。

## 次回候補

- **P = D の全 jk 化**: gcd(D, Q_n) = 1 の全称証明 (積形式の
  構造から D と (t−1)・(2t−2i−1) 因子の非共有を示す)。
- **q*_21..24 + cross(23..26)**: K8145 の区間マグニチュード法で
  comb キャッシュ不要。G1b (恒等式) + 本件 (積形式) により
  jk 依存の導出作業ゼロで数行を 1 実行で処理可能。
- ε_jk 単調減少の全称化 (隣接差の構造を積形式 D から読む)。
