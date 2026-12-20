# fifth-0055z — 第五値構造 kit (2026-12-20)

K2688 (第四値) / K2690 (系FOURTH-univ) の次の順位構造を確定する fast-lane 成果一式。
数学的内容は proof.md、claim は research/claims/2026-12-20-0055z-fifth-value-claim.md、
知識項目は research/knowledge/items/K2689-fifth-value-structure.md。

## 成果サマリ

- **EMIRROR [PROVED]**: E1−E2 = −2·Re(z^s)·(A²−B²−2AB)。far/near の分岐は
  Re(z^s) の符号で代数的に強制。far > near > 0 は全 spot (s ≥ 6) で窓項目不要の全称証明。
- **pairwise distinctness [PROVED-machine]**: named 値間の全比較差が 斉次整数多項式。
  正の有理根 (t = A/B > 1) が存在しないことを有理根定理で機械証明 (156 多項式)。
- **第五値法則 [COMPUTED]**: 5th = (s=6: near) / (s∈{8..16}: min(far, apex2))。
  s=8 では代数的閾値 ρ₈ ≈ 5.2304 で far/apex2 が分岐 (274/54)。
- **崩壊 [COMPUTED]**: s=18 から cross/crossF が第五値に介入 (54/705 spot)、
  s=20 以降は本質的崩壊。介入率は s 単調増加 (s=30: 41.5%)。
- **第六値法則 [COMPUTED]**: s=6: sr1 / s=8 ep+: sr2, ep−: max(far,apex2) /
  s=10: min(cross,sr3,apex2) vs max(far,apex2) / s=12: cross vs apex2 / s=14+: 崩壊。
- **q0 rank 観測下界**: s=8: 12, s=10: 23, s=12: 38, s=14: 53, s=16: 71, s=18: 91, s=20: 114。

## ファイル

- `proof.md` — 記法・定理・実験・制限。
- `scripts/model.js` — q0 grid 生成 (fourth-2355z kit から verbatim)。
- `scripts/fifthrank.js` — poly モード (named 値整数形・EMIRROR・156 pair 多項式・
  有理根定理・実根表)。fifthForms/sixthExpect/farSets/apex2Sets 等を export。
- `scripts/fifthrank2.js` — enum / xspots / sweep モード (cap 枝刈り付き全列挙)。
- `scripts/probe.js` — 達成集合 index 構造 probe (10 spot)。
- `outputs/fifth-poly.json` — EMIRROR・pair 多項式 (係数・因子・実根・有理根判定)。
- `outputs/fifth-enum-s{6,8,10,12,14}.json` — 完全列挙の census/violations/q0rank。
- `outputs/fifth-xspots.json` — s=16/18/20 の 11 spot 全列挙 rank chain。
- `outputs/fifth-sweep.json` — 9154 spot の BigInt 恒等式・順序・符号照合・崩壊 census。
- `MANIFEST-sha256.txt` — outputs + scripts + proof.md の SHA-256 (MANIFEST 自身を除く)。

## 実行方法 (Node.js 22, 依存なし)

```sh
node scripts/fifthrank.js poly            # ~4s
KY_ENUMS=6,8,10,12,14 node scripts/fifthrank2.js enum   # ~4s
KY_XSPOTS=... node scripts/fifthrank2.js xspots        # 環境変数で spot 指定
node scripts/fifthrank2.js sweep          # ~30s
node scripts/probe.js                     # ~5s
```

全モード 2 回実行で md5 一致 (決定性確認済み)。enum は cap = 2·max(named) の
枝刈り付き全列挙で、cap 以下の box 値は全て列挙されるため cap 以下の値の rank は厳密。

## 検証結果

| 検査 | 範囲 | 結果 |
|---|---|---|
| EMIRROR (記号+BigInt) | 13 s × 多項式等価 + 9154 spot | 全一致 |
| pair identity (BigInt 逆検証) | 156 多項式 × 有効 spot | 156/156 |
| 正の有理根 t>1 (distinctness) | 156 多項式 | 0 個 |
| 第四値法則 | enum 822 spot (s=6..14) | violations 0 |
| 第五値法則 | enum 822 + xspots 11 spot | violations 0 (s≤16) / 崩壊は s≥18 で観測どおり |
| 第六値法則 | enum 822 spot | violations 0 (s≤12 法則, s=14 は census) |
| far>near>0, box 優越, s=6 ladder | sweep 9154 spot | violations 0 |
| 多項式符号 vs 実根パリティ | sweep 9154 × pair ≈ 11 万 | 0 mismatch |

## 制限

[COMPUTED] は有限範囲の完全列挙 (A 上限はモード参照)。全称昇格には窓項目の
機械区間認証 (certify, fourthrank.js の I1–I4 流れの拡張) が次回課題。
