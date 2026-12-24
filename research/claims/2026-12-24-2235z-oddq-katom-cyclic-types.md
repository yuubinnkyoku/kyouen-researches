# Claim: 2026-12-24 2235z — 直和型・偶重量型 K_atom は cyclic (生成多項式 x^k+1 / x+1)・補題 proved + 8 例外 computed 検証・K3216/K3220 と合わせ 31 例外すべて cyclic 同値 (K3221)

## Status: CLOSE (2026-12-24 fetch-back 検証済み: 出版 9 ファイルすべて remote main と byte-exact 一致・commit 4c68f026)

## セッション

2215z fastlane の第 2 成果 (q=89 cyclic 同型 + K3219 訂正の出版後に
継続着手)。n11 battery レーンのファイル群には非接触。

## 主張

1. **補題 (proved・全称・K3221)**: (E_n)^k (k 個のサイズ n
   ブロックの偶重量符号直和) は剰余類ブロック relabel
   t = k·p + b で**生成多項式 x^k + 1** の長さ nk cyclic 符号と
   置換同型。シフト t↦t+1 はブロックを集合として置換し、E_n は
   全座標置換不変のためシフト不変。双対は剰余類指示ベクトル
   (h(x) = Σ x^{kp}) で、(x^k+1)h(x) = x^{nk}+1。k 偶は
   repeated-root cyclic。
2. **検証 (computed・8 例外・全語)**: q=269 (E_5)^3 → x³+1
   (3×5 ブロックは weight-2 グラフ成分から自動検出・双対は
   ブロック指示 = rep^3 で K3215 の関係コードと一致)・
   q=491/59 (E_3)^2 → x²+1・q=233/521 (E_9)・167 (E_7)・
   109 (E_5)・11 (E_3) → x+1 (全 C(m,2) weight-2 語を含むことで
   偶重量符号と判定・[m,m−1,2] の一意性)。
3. **統一 (computed・31 例外)**: K3216 (q=373 QR_17^⊥・cyclic)
   と K3220 (q=89 Melas 偶重量・cyclic) と合わせ、**影例外 31 個
   (3 ≤ q ≤ 547) すべての K_atom が明示的な古典的生成多項式を
   持つ cyclic 符号と置換同型**: x+1 (25 個)・x²+1 (5 個)・
   x³+1 (269)・(x+1)(x⁴+x+1)(x⁴+x³+1) (89)・QR_17 双対 (373)。
4. **予測 (conjectured)**: 今後の影例外でも K_atom は cyclic
   同型になるはず (3 機構: 偶重量 / 剰余類直和 / CRT・QR)。

## 検証

- katom_cyclic_types.py: 8 例外 ALL OK (shift 不変・cyclic 符号との
  word-by-word 一致・双対直交性)。ブロック構造は外部情報なしに
  K_atom 自身から自動検出。依存スクリプト (light_cprime.py・
  atom_structure.py・q89_cyclic.py) は出版済み kit scripts/ の
  sha256 固定・無修正。

## エピステミック状態

補題は全称証明 (構成的 relabeling argument)。31 例外への適用は
computed (決定的・有限・全語検証)。「今後の例外も cyclic」は
conjectured。全称主張は補題に限る。11×11 空盤 UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施 (repo checkout なし・
慣例開示)。
