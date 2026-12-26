# richfloor: RICHNESS-FLOOR — ガウスroster軌道注入 2·inClass ≤ R・Z3因子構造・R=16⟹witness・h≤9999 census

- 日時: 2026-12-26 1500Z（fastlane セッション・K3469）
- 前段: K3466（LADDER-CLASS・Y3-AUTO）・K3467（WINDOW-EQV・CLASS-SIGN-SQ）・
  K3468（CLASS-CONIC・FULL-ONLY・CONIC-99999 census・richness 相関）
- 入力: 出版済み conicclass-1315z-20261226/scripts/ の
  conic-class.js・lib-extra.js・ksmall-lib.js
  （3 ファイルとも sha256 を出版 MANIFEST と byte 照合・無変更。
  famBand 候補生成・classPointsConic は同 kit の転用）。

## 主結果（証明は K3469 本文）

1. **FILTER-BOUND（全称・証明済み）**: good pair (o,y) は
   M = (t²+h²)(b²+h²) のガウス roster の 8-要素軌道
   {±γ, ±iγ, ±ᵹ, ±iᵹ}（ṹ = conj γ）に高々 1 個しか入らない。
   よって **2·inClass ≤ R(M)**, R(M) := ∏_{p≡1(4), p^e∥M}(e+1)。
   系: Y3-AUTO（inClass ≥ 3）と併せて全候補で R ≥ 6、
   失敗（ic ≥ 4）⟹ R ≥ 8、R = 6 ⟹ witness。
2. **Z3-FACTOR-FREE（全称・証明済み）**: Z3 = |A3|+2hy3·i
   （A3 = A1−2kh² < 0, y3 = kh−y2）は 4 つの corner 因子
   t±hi, b±hi のいずれにも整除されない。2 部構成のガウス整除判定の
   各部を corner ノルムで割った余りが 2h²·(小正数) になり、
   4 つの小正数 kt−h², kt+b−kh, kb−h², kb+t−kh がすべて
   0 < · < ノルム を満たすため整除が不可能。
   実際の整除（精確ガウス除法）と 4 punchline の両側を
   19011 候補全件で照合（不一致 0・整除 0 件・punchline 成立 0 件）。
3. **Z3-REDISTRIBUTE（全称・証明済み）**: Z3 = unit·X·Y と分解でき、
   N(X) = t²+h², N(Y) = b²+h², X ≁ t±hi, Y ≁ b±hi
   （shared split 素数の指数割当ては常に可能: x_p = min(a_p, e_A) で
   a_p+ā_p = e_A+e_B ≥ e_A より常に feasible）。
   系: **r1 ≥ 3, r2 ≥ 3**（roster(t²+h²) は非 corner 要素 X を含む）。
   全 19011 候補で構成的機械検証（X を陽に構成し Z3 = X·Y・
   ノルム・非同伴を精確ガウス計算で検証、違反 0）。
4. **OCTO-CLASS（条件付き・証明済み）**: gcd(t²+h², b²+h²) = 1 かつ
   t²+h², b²+h² が平方数でないなら、16 積
   {t+hi, t−hi, X, X̄} × {b−hi, b+hi, Y, Ȳ} は pairwise 非同伴
   ⟹ **R ≥ 16**。衝突は shared-prime twist のみ。
5. **R=16⟹witness（有限・h≤9999）**: R ∈ {6,8,10,12,14} は不在、
   R = 16 は 119 候補全件 witness（119/119）。
   構造的説明: g=1 では R = 16 ⟹ roster が 16 積でちょうど埋まり
   （OCTO-CLASS）、過剰点は構造積になり得ない（EXCESS-BEYOND）。
6. **EXCESS-BEYOND（有限法則・h≤9999）**: g=1 失敗 115 候補の
   過剰点 117 個はすべて構造的 8 積（A 側 4 代表 × B 側 4 代表）の
   どの組み合わせにも一致しない（both = 0。inA-only 11, inB-only 3,
   neither 103）。
7. **h≤9999 全数 census**: 19011 候補・226 失敗。
   R ≥ 16 everywhere（最小 h=15）、失敗 ⟹ R ≥ 32（最小 h=5615,
   R=32 は全失敗中 1 件のみ）、filter full（2ic = R）0 件、
   r1 ≥ 4, r2 ≥ 4 everywhere（r1 = 3 ⟺ t²+h² = p² は不在、
   t²+h² = □ は 2 件のみ = h=2783 t=7056, h=7279 t=31080、
   いずれも witness）、gInert = 0（coprimality で自動）、
   shared-split 5825 件（30.6%）の最小 R = 20。

## 再現手順

```sh
node scripts/richness-floor.js 3 999 outputs/rf-999.json
node scripts/richness-floor.js 3 9999 outputs/rf-9999.json
node scripts/z3free-check.js 3 9999 outputs/z3free-9999.json
node scripts/z3redist-verify.js 3 9999 outputs/z3redist-9999.json
node scripts/excess-beyond.js 3 9999 outputs/excess-beyond-9999.json
node scripts/z3-structure.js 999 outputs/z3-999.json   # 探索用（Z3 twist profile サンプル）
```

## ファイル

- `scripts/richness-floor.js` — RICHNESS-FLOOR 本体（R/r1/r2/g 計算・
  定理違反 assert・R 分布・filter-full・失敗全件記録）
- `scripts/z3free-check.js` — Z3-FACTOR-FREE を
  実際の整除（精確ガウス除法）と手証明 4 punchline の両側から全件照合
- `scripts/z3redist-verify.js` — Z3-REDISTRIBUTE の構成検証
  （X を陽に構成し X·Y = Z3・ノルム・非同伴を検証）
- `scripts/excess-beyond.js` — EXCESS-BEYOND（g=1 失敗の過剰点を
  構造的 8 積で分類）
- `scripts/z3-structure.js` — Z3 の twist profile 探索（発見経緯用）
- `scripts/conic-class.js` / `scripts/lib-extra.js` /
  `scripts/ksmall-lib.js` — 出版版そのまま（sha256 照合済）
- `outputs/rf-999.json` — h ≤ 999 全数（992 候補・50 失敗）
- `outputs/rf-9999.json` — h ≤ 9999 全数（19011 候補・226 失敗・
  smallR ≤ 32 全件・失敗全件・R ヒストグラム・gcd 分布）
- `outputs/z3free-9999.json` — 4 同値関係の全件照合結果
- `outputs/z3redist-9999.json` — 構成検証結果（違反 0）
- `outputs/excess-beyond-9999.json` — 過剰点分類結果
- `outputs/z3-999.json` — h ≤ 999 の Z3 twist profile（探索データ）
- `MANIFEST-sha256` — 全ファイルの sha256（MANIFEST 自身を除く）

## スコープと注意

- FILTER-BOUND / Z3-FACTOR-FREE / Z3-REDISTRIBUTE / OCTO-CLASS は
  **全称・初等証明付き**（K3469 本文）。機械検証は証明の転写ミスに
  対する独立検証であり、有限計算を全称の根拠にはしていない。
- R = 16 ⟹ witness・失敗 ⟹ R ≥ 32・r1 ≥ 4・EXCESS-BEYOND は
  h ≤ 9999 全数による**有限法則**（全称ではない）。
  失敗 ⟹ R ≥ 32 の証明済み下界は R ≥ 8（FILTER-BOUND + ic ≥ 4）。
- 未解決: (1) shared-split（g > 1）での R ≥ 16（観測最小 20）、
  (2) r1 ≥ 4（r1 = 3 ⟺ t²+h² = p² の排除）、
  (3) 失敗 ⟹ R ≥ 32 の全称化、
  (4) EXCESS-BEYOND の全称定理化（5 つの非標準構造積が
  conic 上の line に乗らないことの証明）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
