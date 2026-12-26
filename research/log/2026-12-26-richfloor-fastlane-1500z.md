# 2026-12-26 richfloor fastlane (1500Z)

K3469 / research/experiments/richfloor-1500z-20261226/ の発見経緯と
lesson。実行主体: 高速レーン（毎時自律実行）。

## 出発点

K3468（1315z セッション）の未解決: ray 過剰の除数論的特徴付け・
inClass 有界性・richness 相関（失敗候補は witness よりガウス分解が
豊か、相関であって判定条件ではない）。この「richness 相関」を
判定可能な構造定理に昇格させることを目的にした。

## 経緯

1. **FILTER-BOUND の発見**: good pair は roster の 8-要素軌道に
   高々 1 個しか入らない（符号・偶奇の全 8 ケース確認）ことに気づき、
   2·inClass ≤ R(M) が従う。stabilizer 自明性（軌道サイズ 8）の
   確認が本質で、これを最初に見落として「軌道数 ≥ R/2」の向きが
   合わず一瞬止まった。h ≤ 9999 全数で違反 0。
2. **Z3 のガウス因子解析（z3-structure.js）**: Z3 の twist profile
   を h ≤ 999 で列挙したところ、Z3 が t±hi・b±hi を一切含まない
   （4 同値関係の元の punchline は F | k², G | k²）ことが見えた。
   これを全称証明しようとした際に、F | k² ルートの同値関係が
   band 外では偽（h=3, t=21 で反例）なことに気づき、punchline を
   作り直した。最終形は「2 部判定の一部を corner ノルムで割った
   剰余 = 2h²·(小正数)」の 4 本: kt−h², kt+b−kh, kb−h², kb+t−kh。
   すべて 0 < · < ノルムで即座に不可能。b < h²（window から
   b ≤ k²−2k = h²−1）が d2/d4 の上界評価の鍵。
   機械検証は実際のガウス整除と punchline の両側で不一致 0。
3. **Z3-REDISTRIBUTE**: Z3 が corner 因子を含まない ⟹ 因子の
   割当てで Z3 = unit·X·Y（N(X) = t²+h², N(Y) = b²+h²）が構成でき、
   r₁ ≥ 3, r₂ ≥ 3。割当て可能性（x_p = min(a_p, e^(A))）は
   a_p + ā_p = e_p ≥ e^(A) から常に成立。z3redist-verify.js で
   X を陽に構成して 19011 候補全件で X·Y = Z3・ノルム・非同伴を
   精確検証（viol = {}）。
4. **OCTO-CLASS**: g = 1 なら 16 積が pairwise 非同伴で R ≥ 16。
   最初「16 積 = 16 G-軌道」と誤解していたが、conj が積集合を
   安定化するため G-軌道は 8 個しかない。同伴類で数え直すと
   16 同伴類 × 4 unit = 64 = 4R で R ≥ 16 が正しく出る。
   X ≁ X̄ には非平方仮定が必要（X = ±X̄ ⟹ t²+h² = □、
   X = ±iX̄ ⟹ t²+h² = 2□ だが奇なので排除）。
5. **h ≤ 9999 全数 census（richness-floor.js）**: R ≥ 16 everywhere、
   R = 16 ⟹ witness（119/119、すべて g=1・(r₁,r₂)=(4,4)）、
   失敗 ⟹ R ≥ 32、filter full 0 件、r₁,r₂ ≥ 4、t²+h² = □ は
   2 件のみ（いずれも witness）。
6. **EXCESS-BEYOND（excess-beyond.js）**: g = 1 失敗の過剰点 117 個が
   構造積の同伴に 1 個も一致しない（both = 0）。これが
   R = 16 ⟹ witness の構造的説明（系 4.1）を与える。

## 手計算確認

h = 11（F=30, t=18, b=94）と h = 15（F=74, t=58, b=88）で
Z3 = X·Y と 4 punchline の剰余計算（2h²(kt−h²) ≡ It−Oh mod D 等）を
手計算で検証してから機械検証に移った。

- h=11: A1=1813, A3=−1091, y3=76, γ = 1091+1672i。
  D = 445 = 5·89, E = 8957 = 13²·53。
  X = 21+2i（N(X) = 445）, Y = 59+74i（N(Y) = 8957）,
  X·Y = 1091+1672i = γ ✓。X ≁ 18±11i ✓。r₁=4, r₂=6, R=24, g=1。
- h=15: A1=5329, A3=−1871, y3=167, γ = 1871+5010i。
  D = 3589 = 37·97, E = 7969 = 13·613。
  X = 50−33i（N(X) = 3589）, Y = −20+87i（N(Y) = 7969）,
  X·Y = 1871+5010i = γ ✓。X ≁ 58±15i ✓。r₁=r₂=4, R=16（最小例）。

## lesson

- **全称 punchline は band 内でしか同値にならない場合がある**:
  F | k² ⟺ (t−hi) | Z3 は famBand 条件（F² < N 等）に依存し、
  band 外では偽（h=3, t=21）。punchline は「必要条件が不可能」
  の形に作り直す方が頑健で証明も短い。
- **同伴類で数える**: roster の G-軌道（8 元）は conj で 2 つの
  同伴類をまとめる。下界は「pairwise 非同伴要素数 × 4 ≤ 4R」で
  出すのが正しい。
- **b < h² は強い**: window F ≥ 2k から b ≤ k²−2k = h²−1 が
  出る。d2/d4 の不可能性の上界評価で繰り返し効く。
- 大規模 census の平方判定は必ず BigInt（K3468 と同じ教訓、
  今回は richness-floor.js で最初から BigInt で書き 0 件）。

## 未解決（K3469 に記録済み）

shared-split での R ≥ 16、r₁ ≥ 4、失敗 ⟹ R ≥ 32、
EXCESS-BEYOND の全称化、ray 過剰の完全な特徴付け。

## 再現

kit（richfloor-1500z-20261226）の README の再現手順参照。
check.py/build.py は repo checkout なしのため未実施（慣例開示）。

## 追記（同日 1500z 後半）: h ≤ 99999 拡張

出版後、有限法則を h ≤ 99999（312176 候補・897 失敗）まで拡張。

- richness-floor.js を 5 チャンク実行（10003-29999, 30003-49999,
  50003-69999, 70003-89999, 90003-99999）。全チャンク viol = {}。
- 失敗 ic 分布 {4:883, 5:13, 6:1} が K3468 CONIC-99999 と完全一致
  （ic 計算が独立実装 classPointsConic 同士でも一致、相互検証）。
- R = 16 ⟹ witness 784/784（すべて g=1, (r1,r2)=(4,4)）、
  R ∈ {6..14} 不在、失敗 ⟹ R ≥ 32（R=32 は h=5615 のみ、
  残り 896 件は R ≥ 64）、filter full 0、r1,r2 ≥ 4。
- t²+h² = □ が 2 件追加: h=20943 t=1297576
  （1297745² = (5·277·937)², r1=27）、h=27839 t=229680
  （231361² = (13²·37²)², r1=25）。いずれも witness。
  r1 = 3（t²+h² = p², p 素数）は h ≤ 99999 で 0 件のまま。
- EXCESS-BEYOND 5 チャンク: g=1 失敗 463 件・過剰点 467 個、
  both = 0 維持。excess-beyond.js は全候補の classPointsConic を
  回すため 300 秒で落ちる → チャンク分割が必要だった。
- z3free-check / z3redist-verify も 10003-99999（293165 候補）
  で不一致 0・viol = {}。
- 新出力: rf-*.json 5 チャンク、z3free-99999.json、
  z3redist-99999.json、excess-beyond-99999.json（統合）。
  K3469 の有限法則セクション・evidence・title を 99999 版に更新。
