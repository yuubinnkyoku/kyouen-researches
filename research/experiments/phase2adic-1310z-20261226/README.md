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

## 限度

- PHASE-2ADIC の 3 障害補題と 2 許容構造は全称・初等証明付き
  （knowledge item 本文）。実測は j ≤ 8・h ≤ 240 の有限照合であり、
  全称主張の根拠は紙の証明。
- 許容セル内部の primitivity・ラダーの一般理論は未解決（K3461 と共通）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
