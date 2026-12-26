# phase2adic: (h mod 4, j mod 4) 16 セルの完全 2-進フェーズダイアグラム（PHASE-2ADIC）

- 日時: 2026-12-26 1310Z（fastlane 1113z セッション・成果 8）
- 前段: K3448（J-FAM-REDUCE）・K3449（J-PARITY-NEC・J-COVERAGE）・
  K3452（J-PARITY-DUAL・HJ-CENSUS の 6 支持セル）・K3461（J-FAM-AUTO・
  FAMA-NEC-2ADIC-DECOMP・MULT-STRUCT）
- 入力: 出版済み kfam-1113z-20261226/scripts/ksmall-lib.js（verifyTB・sha 照合）。

## 主結果（PHASE-2ADIC・全 16 セル・証明済み）

族 j・band h の候補パイプライン（window → parity → A1-odd →
primitivity → ladder）の (h mod 4, j mod 4) 平面:

| セル | 判定 | 障害段階 / 構造 |
|---|---|---|
| (1,3), (3,1) | 許容 | パリティ ⟺ 1 ≤ v₂(F) ≤ v₂(k)−1（2-進内部）・A1-odd 自動 |
| (1,1), (3,3) | 禁止 | パリティ: k ≡ 2 (mod 4)・v₂(k) = 1 で内部が空 |
| (0,1), (2,1), (0,3), (2,3) | 禁止 | A1-odd: N 奇 → t,b 偶 → A1 ≡ 0 (mod 2) が強制 |
| (1,0), (3,0), (1,2), (3,2) | 禁止 | パリティ: t,b の両偶・両奇とも不可能（付値矛盾） |
| (0,0), (0,2), (2,0), (2,2) | 許容 | 生存 ⟺ t,b とも奇 ⟺ v₂(F−k) = v₂(G−k) = v₂(j)（正当付値） |

これは J-PARITY-DUAL（K3452・j ≡ h mod 2）と J-PARITY-NEC の mod 4
精緻化（K3449）を除数レベルで完全に説明し、HJ-CENSUS-200（K3452）の
6 支持セル (0,0),(0,2),(1,3),(2,0),(2,2),(3,1) の全体像を与える。
証明は knowledge item 本文（3 つの障害補題 O1/O2/O3 + 許容構造 S1/S2）。

## 実測（phase-diagram.js・j ∈ {1..8}・h ∈ {4..240}）

- 16 セルすべて理論予測と一致（theoryOK = true・違反 0）。
- 許容 6 セルの witness 総数 90+44+114+71+47+174 = 540 =
  J-COVERAGE + J8-CROSS-240 の総和（141+68+85+116+33+23+29+45）。
- 禁止 10 セル: (h 偶, j 奇) は A1-odd が全候補を排除
  （142/142・104/104・149/149・90/90）。(h 奇, j 偶) と
  (h,j 奇, jh ≡ 1 mod 4) はパリティが全候補を排除（par = 0）。
- 許容奇奇セルでは killedA1 = 0（A1-odd 自動の確認）。

## 再現手順

```sh
node scripts/phase-diagram.js 8 4 240 > outputs/phase-diagram-240.json
# theoryOK: true を確認
```

## ファイル

- `scripts/phase-diagram.js` — 16 セル集計 + 理論予測照合器
- `outputs/phase-diagram-240.json` — 16 セル表（予測・判定付き）
- `MANIFEST-sha256` — 上記 2 ファイル（MANIFEST 自身を除く）の sha256

## 追加（1330Z）: PRIM-CHAR（primitivity フィルタの除数論的特徴付け）

**PRIM-CHAR-1（j=1・h ≡ 3 (mod 4)・証明済み）**: primitivity フィルタは

  gcd(kx, 2h) = 1  ⟺  **gcd(F − 1, h) = 1**

と同値（kx = A1 mod 2h）。証明: 奇素数 p | h に対し A ≡ 1 (mod p) より
A1 = (F−A)(G−A) + h² ≡ (F−1)(G−1) = N − (F+G) + 1 (mod p)。N = AQ で
Q = 2A²−2A+1 ≡ 1 (mod p) なので FG ≡ 1 (mod p)、よって
p | A1 ⟺ F + G ≡ 2 (mod p) ⟺ (F−1)² ≡ 0 (mod p) ⟺ F ≡ 1 (mod p)。
p = 2 は A1 奇で自動。∎（詳細は knowledge item 本文）

**PRIM-CHAR-GENERAL（p | h・p ∤ j・証明済み）**: 一般 j でも同じ論法で
k ≡ R ≡ 1 (mod p)・j² 可逆より p | A1 ⟺ F ≡ 1 (mod p)。

**MULT-STRUCT-2（j=1・h ≡ 3 mod 4）**: Family A の band h の witness は

  (W) 2(h+1) ≤ F < √N かつ (P) 1 ≤ v₂(F) ≤ v₂(h+1)−1 かつ
  (X) gcd(F − 1, h) = 1

を満たす N(h,1) の除数 F と 1:1 対応し、mult(h,1) = #{(W)(P)(X)} −
ladderFails(h)。primitivity まで含めてすべての pre-ladder 条件が
除数の明示的条件になった（K3461 MULT-STRUCT の精緻化）。

**実測**: j=1・h ≡ 3 mod 4・h ≤ 399: parity+A1odd 通過 354 候補に
対し予測と完全一致（agree 354・disagree 0・排除 74 = 74）。
一般 j ∈ 1..8・h ≤ 240: 768 候補中 755 一致・13 不一致はすべて
奇素数 p | gcd(j, h) のケース（定理のスコープ外・別機構）。

追加ファイル: `scripts/prim-char-check.js`・
`outputs/prim-char-j1-399.json`・`outputs/prim-char-j8-240.json`
（MANIFEST は全 6 ファイルに更新）。

## 限度

- PHASE-2ADIC の 3 障害補題と 2 許容構造は全称・初等証明付き
  （knowledge item 本文）。実測は j ≤ 8・h ≤ 240 の有限照合であり、
  全称主張の根拠は紙の証明。
- 許容セル内部の primitivity・ラダーの一般理論は未解決（K3461 と共通）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
