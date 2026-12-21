# K1486 — 偶数 h の translation 軌道構造と member 総数公式

- **kind**: computation
- **status**: computed
- **date**: 2026-11-30
- **aliases**: even h translation orbit structure; member count formula 3+6(φ(h)/2−1); q=4096 census size 9 prediction; orbit powers-exactness
- **depends_on**: K1481, K1482, K1483, K1484, K1485
- **artifacts**: research/experiments/ag2q-mono-hyperoval-even-h-orbit-structure-20261130/
- **scope**: h = 4,6,...,30 偶数 (q=2^h)・translation 2^i (gcd(i,h)=1) の Theorem 2.13 六変換軌道
- **relations**: extends K1485 (軌道分割の h≤10 から h≤30 偶数全数へ・一般公式化); addresses K1485 次候補 (2) (軌道構造 closed form); extended_by K1488 (予想E の h=12 直接検証成立); extended_by K1491 (予想E の h=14 検証成立); extended_by K1493 (BigInt 正確算術で h=5..40 偶奇両方へ拡張・検証節の精度根拠 erratum)

## 主張 (h=4..30 全偶数で検証済み計算事実)

1. orbit(2^i) = orbit(2^{h−i}) (単位 i は逆元類 {i, h−i} に merge)。
2. 逆元類の異なる軌道は disjoint。
3. サイズは orbit(2)=3 ({2, 2^{h−1}, q−2})・他は 6。
4. (verify) 各軌道の 2 べき要素はちょうど {2^a, 2^{h−a}}
   (1−2^a・その逆元・2^a/(2^a−1)・(2^a−1)/2^a は非 2 べき) —
   disjointness の機構。
5. **member 総数公式**: N(h) = 3 + 6(φ(h)/2 − 1)
   (h=4,6→3・8,10,12→9・14,18→15・16,20,24,30→21・22→27・26,28→33)。

## 予想 (区別して明記)

- **予想 E** (h≤10 でセンサスと精確一致): 偶数 h の census は
  translation 軌道の和に等しい。h=12 (q=4096) の予測:
  **census = 9 指数 = {2, 2048, 4094} ∪ orbit(2^5=32)**。
  q=4096 センサス (16MiB M 表問題・carry-less 乗算か表分割) が検証手段。
- h ≥ 12 の census 未計算部分は予想であり、N(h) は translation 軌道の
  member 総数として厳密 (census 総数とは区別)。

## 検証

probe 70 group checks (反復拡張 Euclid)・verify 120 checks (再帰拡張
Euclid・六変換直接適用・2 べき精確性) ALL_OK・2 走 byte 同一。

**erratum (K1493・2026-12-01)**: 旧記載「h ≤ 30 は 2^h < 2^53 で double
正確」は根拠として誤り。問題は 2^h ではなく**要素どうしの積**で、
n ≥ 2^26.5 (h ≥ 27) から `a*b % n` は丸め誤差を持つ。h=28/30 の本項の値は
K1493 の BigInt 正確算術により再検証され**出版値どおり正確** (33・21) な
ため値の訂正は不要。h ≤ 26 は積も 2^53 未満で当初検証から正確。

## 次課題

1. q=4096 (h=12) センサスで予想 E の直接検証 (9 指数予測・16MiB 問題)。
2. 予想 E の全称化 (Glynn Theorem 2.14 依存の整理)。
3. h > 30 は BigInt 実装で軌道構造のみ延長可能 (census は別)。

## 予想E の h=12 検証 (K1488・2026-12-01)

K1488 (research/experiments/ag2q-mono-hyperoval-census-q2048-q4096-20261201/)
が q=4096 センサスを slope-injectivity 補題 (M 表不要) で実施:

**census = 9 指数 {2,32,128,1322,2048,2774,3968,4064,4094} =
closure(2)={2,2048,4094} ∪ closure(32)={32,128,1322,2774,3968,4064}**

予想E の h=12 予測 {2,2048,4094} ∪ orbit(32) と**精確一致**で
**予想E は h=12 で成立** (closure(128)=closure(32) の軌道合体も実測・
N(12)=9)。次課題 1 は解消。h ≥ 14 偶数は引き続き予想。

## 予想E の h=14 検証 (K1491・2026-12-01)

K1491 (research/experiments/ag2q-mono-hyperoval-census-q8192-q16384-20261201/)
が q=16384 センサスを実施:

**census = 15 指数 = closure(2)={2,8192,16382} ∪ closure(2^3)={8,2048,4682,11702,14336,16376} ∪ closure(2^5)={32,512,1058,15326,15872,16352}**

予想E の N(14)=3+6(φ(14)/2−1)=15 と精確一致・orbit(2^3)=orbit(2^11)・
orbit(2^5)=orbit(2^9) の逆元類 merge を実測。**予想E は h=14 でも成立**。
h=12, 14 で成立済み・偶数 h ≥ 16 は引き続き予想。

## BigInt による拡張と奇数 h への一般化 (K1493・2026-12-01)

K1493 (bigint_translation_check.js) が本項の構造主張 1–4 を **BigInt 正確
算術で h=5..40 の全偶奇**に拡張検証し ALL_OK:

- 奇数 h でも同一構造・同一公式 N(h)=3+6(φ(h)/2−1) が成立
  (h=5..39 計算確認・K1491 の h=13→33・h=15→21 センサスと整合)。
- h=28→33・h=30→21 は正確算術で再確認 (検証節 erratum 参照)。
- 軌道構造は h の偶奇に非依存という全称化の強い傍証 (有限検証であり
  全称証明ではない)。census (= translation のみか) は引き続き予想E。

## 全称証明 (K1494・2026-12-01)

K1494 (proof_translation_orbit_theorem.md) により本項の主張 1–5 は
**全 h ≥ 3 (偶奇無関係) の全称定理として証明**された (補題 A/B/C と固定点解析
による初等証明・proof_check.js が h=3..40 で機械確認)。N(h) = 3+6(φ(h)/2−1)
は計算事実から定理へ昇格。census との一致 (予想E) は引き続き予想。
