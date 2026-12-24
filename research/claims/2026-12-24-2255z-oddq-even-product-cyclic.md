# Claim: 2026-12-24 2255z — 偶数因子を含む積の cyclic 同値 (gcd=1 なら任意パリティで cyclic) + E_2×E_n 全 n の統一生成多項式 + E_4×E_3/E_4×E_5/E_6×E_5 の repeated-root 生成多項式決定 (K3225)

## Status: CLOSE (2026-12-24 fetch-back 検証済み: 出版 9 ファイルすべて remote main と byte-exact 一致・commit 7f47369d)

## セッション

2215z fastlane の第 6 成果 (成果 5: K3224 直和分類定理の出版後に
継続着手・K3222/K3223 の積系の偶数因子への拡張)。
n11 battery レーンのファイル群には非接触。

## 主張

1. **定理 (proved・全称・K3225)**: gcd(m,n)=1 ならば E_m×E_n は
   パリティによらず cyclic 符号と置換同型 (CRT 対角シフトが
   N-cycle で符号を保存。奇数性は文字和評価による定義集合の記述
   にのみ必要)。N 偶数では x^N+1 = f^{2^v} (v=v_2(N)) の
   repeated-root cyclic となり、偶数位数の 1 の根は GF(2^L) に
   存在しないため定義集合は使えない。
2. **E_2×E_n (全 n・gcd 不問・proved)**: 像 = antipodal
   {(u,u) : u ∈ E_n + span(1_n)} で、生成多項式は n 奇 → x^n+1
   ([2n,n])・n 偶 → (x^n+1)(x+1) ([2n,n−1])。n=2..7 で像の
   予測集合との完全一致・shift 不変・最小次数語 == 予測 g・
   全語の g 倍数性・g | x^{2n}+1 を確認。
3. **偶数因子の積の生成多項式 (computed・完全同定)**:
   E_4×E_3 → g = (x+1)(x²+x+1)³ [12,5]・E_4×E_5 → g = (x+1)Φ₅³
   [20,7]・E_6×E_5 → g = (x+1)Φ₅Φ₁₅² [30,9]。各ケースで CRT
   relabel の shift 不変・deg g = N−dim・全語が g の倍数
   (mod x^N+1)・g | x^N+1・因子重複度が 2^v 上限内を確認。
   観察: E_4 系で奇数側因子が 3 重 = m−1 だが E_6×E_5 では
   Φ₁₅²·Φ₅¹·Φ₃⁰ で単純延長ではない (未帰属・次課題)。
4. **分類の現状整理**: 積は gcd=1 なら常に cyclic + E_2 因子は
   gcd 不問で cyclic・E_3×E_3 (gcd 3) は非 cyclic (K3223)。
   E_4×E_4・E_3×E_6 等の gcd>1 偶数系は未解決。

## 検証

- even_product_cyclic.py: ALL OK。GF(2) 多項式除算は in-script
  実装で既知小例 4 つを unit-test。依存なし (標準ライブラリのみ・
  外部データなし)。

## エピステミック状態

定理 1・2 は全称証明。生成多項式 (E_4×E_3 等) は computed による
有限完全同定 (最小次数語 + 全語倍数性 + g | x^N+1 で cyclic 符号を
一意に確定)。因子重複度のパターンは観察。11×11 空盤 UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施 (repo checkout なし・
慣例開示)。
