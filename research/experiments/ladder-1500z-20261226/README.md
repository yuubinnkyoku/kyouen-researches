# ladder: LADDER-CLASS — 幾何ラダーの完全な構造還元（Family A・j=1）

- 日時: 2026-12-26 1500Z（fastlane 1113z セッション・成果 12）
- 前段: K3432/K3433（verifyTB・mscan）・K3461（J-FAM-AUTO・MULT-STRUCT）・
  K3463（PRIM-CHAR・MULT-STRUCT-2・ladderFails 16/280 の謎）・
  K3464（PRIM-CHAR-2・primitivity の閉形式）
- 入力: 出版済み kfam-1113z-20261226/scripts/ksmall-lib.js
  （verifyTB・whyTB・repRoster・goodPairsFromRoster・sha 照合・無変更）。
  族方程式・フィルタの定義は出版済み jfam.js/mult-survey.js と同一。

## 主結果

Family A（j = 1・h ≡ 3 mod 4）の pre-ladder 候補（window → parity →
A1-odd → primitivity → kdiv → mn 通過・記号は K3463 と共通:
A = h+1, k = A, N = AQ, Q = 2A²−2A+1, F·G = N, t = F−A, b = G−A,
A1 = tb+h², kx = A1 mod 2h, m = tb/k, n = 2kh², s = √disc ≥ 0,
num± = A1 − h(t+b) ± s, y3± = num±/4h, A3 = A1 − 2h(y2+y3)) に対し:

1. **M-LT-N（証明済み）**: m < n、すなわち s = n − m。
   証明: window で F ≥ 2A・G > F ≥ 2A（F, G 偶）なので
   tb = AQ − A(F+G) + A² ≤ AQ − A(4A+2) + A² < 2Ah² = n。
2. **Y3-AUTO（証明済み）**: num+ ≡ 0 (mod 4h)（sgn+1 の y3 は常に整数）。
   証明: num+ = (t−h)(b−h) + s = h·W,
   W = m − (t+b) + 3h + 2h²。m = Q − (F+G) + A ≡ 1 − (F+G) (mod 4)
   （Q ≡ 1・A ≡ 0 (mod 4)）・t+b = F+G−2A ≡ F+G (mod 4) より
   m − (t+b) ≡ 1 − 2(F+G) ≡ 1 (mod 4)（F+G 偶）。h ≡ 3 (mod 4) で
   3h + 2h² ≡ 3 (mod 4)。よって W ≡ 1 + 3 = 0 (mod 4)。
3. **Y3-MINUS-NEVER（証明済み）**: num− ≡ 2tb (mod h) ≢ 0 (mod h)
   （sgn−1 の y3 は決して整数にならない）。証明: A ≡ 1 (mod h) で
   num− = tb + tb/A − h(t+b) + h²(1−2A) ≡ 2tb (mod h)。primitivity
   （K3464 定理 A: gcd(tb, odd(h)) = 1）より h ∤ tb・h 奇より
   h ∤ 2tb。∎ **primitivity の閉形式がここで効く。**
4. **THIRD-REP（証明済み・恒等式）**: y2 + y3 = n/(2h) = kh・
   A3 = 2hy3 − s・M = A3² + (2hy3)²。証明: y2 + y3 = (A1 + 2hy2 + s)/4h
   = (U + s)/4h = 2n/4h = kh（U = A1 + 2hy2 = (t+h)(b+h)）。
   3 番目の表現が常に整数で存在する。
5. **ORDER-AUTO（証明済み）**: A3 < A2（自明: A3 = tb − 2h³ − h² <
   tb − h² = A2）・y3 ≠ y2（y2 + y3 = kh = h(h+1) > h・A3 = −A2 は
   tb = h²A で primitivity 矛盾）・y3 > y1（F + G ≤ 2A + Q/2 より
   tb ≥ AQ/2 − A² > h³ ⟹ |A3| < A1）。
6. **LADDER-CLASS（主定理・有限全数検証）**:
   **verdict（witness）⟺ inClass = 3**。inClass = M の good ペア
   （o 奇・2h | Im・y ≥ 1）で o ≡ ±kx (mod 2h) の個数。
   (A1,y1)・(A2,y2) は常に good・in-class（A2 = A1 − 2h² ≡ A1
   (mod 2h)）で、(A3,y3) も in-class（A3 ≡ A1 (mod 2h)）なので
   inClass ≥ 3 が構造的に保証され、inClass = 3 なら want-set は
   自動的に一致する。失敗はすべて**クラス過剰**（inClass > 3）。

## 機械検証（ladder-census.js・h ≡ 3 mod 4・h ≤ 9999・2500 帯）

- **19011 pre-ladder 候補**（witness 18785・FAIL 226）。
- L1（num+ ≡ 0 mod 4h）違反 0・L2（num− ≢ 0）違反 0・
  L3（verdict ⟺ inClass=3）違反 0（19011/19011）・
  L4（失敗段階 ⊆ {classSize, y3-int}）違反 0。
- 226 失敗の whyTB 段階は**全例 sgn+1 = classSize・sgn−1 = y3-int**
  （classSize+y3-int）。y3-order・A3<A2・y3<half・inertOdd・tooMany・
  wantSet・D-identity は**一度も候補を殺していない**。
- 失敗の inClass 分布: **4: 218・5: 7・6: 1**（inClass ≥ 7 は不在）。
  witness の inClass は全例 3。
- 決定性: 同一入力で byte-exact 再現（cmp 確認）。
- h ≤ 4999（7794 候補・131 失敗・inClass 4:125・5:5・6:1）でも同様。

## 意義

- K3463 MULT-STRUCT-2 の「ladderFails」（幾何ラダーの謎・16/280）
  は**クラス過剰の数え上げに完全還元**された:
  mult(h,1) = #{F : (W)(P)(X)} − #{F : inClass(F) ≠ 3}。
  y3-int は自動（Y3-AUTO）で、幾何条件は消えた。
- Family A パイプラインの判定は以下で完結:
  window → parity（2-進内部）→ A1-odd → primitivity（gcd(tb, odd(h))
  = 1）→ **inClass = 3**（ガウス整数の類のサイズ）。
- 残る謎: inClass > 3（クラス過剰）の除数論的特徴付け。
  失敗の大半は inClass = 4（過剰 1 個）で、M = (t²+h²)(b²+h²) の
  ガウス因子の「余分な」組み合わせがクラスに落ちる現象。
  多重度の非有界性（K3452 未解決 2）への鍵。

## 再現手順

```sh
node scripts/ladder-census.js 9999 > outputs/ladder-census-9999.json
# summary 行 + 失敗 226 行（1 例 1 行）・違反は stderr に出力
```

## ファイル

- `scripts/ladder-census.js` — 全候補検証器（L1/L2/L3/L4 + 失敗リスト）
- `outputs/ladder-census-9999.json` — summary + 226 失敗の全リスト
- `MANIFEST-sha256` — 上記 + README の sha256（MANIFEST 自身を除く）

## スコープと注意

- Y3-AUTO・Y3-MINUS-NEVER・M-LT-N・THIRD-REP・ORDER-AUTO は
  **全称・初等証明付き**（上記・knowledge item 本文）。
- LADDER-CLASS（verdict ⟺ inClass = 3）のうち「inClass = 3 ⟹
  witness」の D-identity 段階と y3<half 段階の自動性は
  **有限全数検証**（h ≤ 9999・19011 候補・違反 0）が根拠で
  紙の証明は今後課題（ただしこれらの段階が候補を殺した実例は
  h ≤ 9999 で 1 つもない）。inClass ≥ 3 の構造的保証と want-set
  一致は証明済み。
- クラス過剰の除数論的特徴付けは未解決（次課題）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
