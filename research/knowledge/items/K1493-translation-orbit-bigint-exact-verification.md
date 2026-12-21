# K1493 — translation 軌道構造の BigInt 厳密検証 (h=5..40・偶奇両方) と double 精度限界の特定

- **kind**: computation (exact arithmetic・全称ではなく h=5..40 の有限完全検証)
- **status**: computed
- **date**: 2026-12-01
- **aliases**: bigint translation orbit verification; N(h) odd h generalization; double precision limit n >= 2^26.5; K1486 h=27..30 re-confirmation
- **depends_on**: K1486, K1491
- **artifacts**: research/experiments/ag2q-mono-hyperoval-census-q8192-q16384-20261201/ (bigint_translation_check.js・out/bigint_translation_check.txt)
- **scope**: q=2^h−1 (h=5..40) 上の translation 指数 2^i (gcd(i,h)=1) の Theorem 2.13 六変換軌道 (BigInt 完全正確算術)
- **relations**: extends K1486 (偶数 h=4..30 double 検証を h=5..40 全偶奇・正確算術へ拡張); corrects K1486 検証節の精度根拠; K1491 h=13..16 帰属の算術は n<=65535 で影響なし

## 背景: double 精度バグの特定

六変換閉包の素朴な JS double 実装 `a*b % n` は **a*b >= 2^53 で丸め誤差**が生じ、
n >= 2^26.5 (h >= 27) から破綻する。実例 (double 版 oddh_translation_check.js):

- h=28 で orbit(2) が「サイズ 5」・orbit(2^5)/orbit(2^13) が「サイズ 8」を報告
  (S3 軌道は数学的に高々 6 なので明確な artifact)・union 39≠33。
- 具体例: n=2^28−1, x=268435453 の (x−1)/x が 2 でなく 4 を返す
  (268435453·268435454 ≈ 7.2e16 > 2^53)。

**影響範囲の監査**: K1486 は「h<=30 は 2^h < 2^53 で double 正確」と記載していたが、
この根拠は誤り (要素どうしの**積**が 2^53 を超える・n >= 2^26.5 から非正確)。
K1486 の h=28・h=30 行は同一精度問題に晒されていた可能性がある。一方
K1488/K1491 の帰属計算 (n <= 65535) は積が 2^53 未満のため影響なし。

## 主張 (BigInt による h=5..40 の厳密有限検証・全偶奇)

正確な BigInt 算術 (Euclid gcd・egcd 逆元) で h=5..40 の**全ての h** について:

1. orbit(2^i) = orbit(2^(h−i)) (逆元類 {i, h−i} への merge)。
2. 逆元類の異なる軌道は pairwise disjoint。
3. サイズは orbit(2)=3 のみ・他は 6 (artifact の 5 や 8 は消える)。
4. union 総数 = 3 + 6(φ(h)/2 − 1) = K1486 の N(h) 公式。

**ALL_OK (h=5..40・36 個の h・偶奇両方・単一走で全 check 合格)**。
特筆すべき一致: h=28 → 33・h=30 → 21 は **K1486 の出版値と精確一致**。
すなわち K1486 の h=28/30 の値は double 精度問題にもかかわらず正しく、
erratum は**値について不要**、検証節の精度根拠のみ修正 (K1486 に追記済み)。

## N(h) 公式の奇数 h への一般化 (計算機確認)

K1486 の N(h) = 3 + 6(φ(h)/2 − 1) は偶数 h に対して定式化されたが、
h=5..39 の**奇数 h でも同一構造・同一公式が成立する**ことを BigInt で確認
(例: h=13→33・h=15→21・h=27→51・h=39→69・K1491 センサスの translation 21
(N(15)) とも整合)。厳密には有限検証であり全称定理ではないが、K1486 の
元々の全称証明スケッチ (偶数性は構造に本質でないと推定) を補強する。

## 検証

- 実装: BigInt (Number 混在なし・積・逆元・gcd すべて正確)。以前の初版
  BigInt スクリプトは自作 gcd を誤実装 (n mod 連鎖) しており全 FAIL だった
  ので廃棄・正しい Euclid 法で全面書き直し。
- 出力: out/bigint_translation_check.txt (h=5..40 全行 ALL_OK・fails=[])。
- double 版 (out/oddh_translation_check.txt) は h=5..27 で BigInt 版と完全一致
  (積が 2^53 未満のレンジ)・h=28 で破綻 — 精度限界 n >= 2^26.5 の実測境界。
- 注意: 本検証は軌道構造のみ。census (= translation のみか) は予想E の別問題。

## 次課題

1. 予想E の全称化に向け、N(h) 公式の奇数 h での**証明** (構造補題: orbit 内
   2 べき精確性・S3 作用の固定点解析は h の偶奇に非依存とみられる)。
2. h=17 (q=131072) センサス (予想: translation 63 = N(17) のみ・長期レーン)。
3. double 版の h>=27 再発防止: 今後 n > 2^26 の整数論計算は BigInt 必須
   (運用規約として log に記録)。

## 全称証明への昇格 (K1494・2026-12-01)

本項の h=5..40 有限検証は **K1494 により全 h ≥ 3 (偶奇無関係) の全称定理に
昇格** (補題 A: −1 ∉ ⟨2⟩・補題 B: 2 べきの和 ≡ 1 の分類・補題 C: 六変換値の
2 べき完全分類 → 固定点解析 → 軌道構造・N(h) 公式)。proof_translation_orbit_theorem.md 参照。
