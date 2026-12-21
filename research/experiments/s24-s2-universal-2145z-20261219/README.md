# s24-s2-universal-2145z: s=2 の全称定理化 (K2671 帰着) と B ≤ 600 バッテリー (fast lane s11, 2026-12-19 21:45Z)

K2683 (s24-structure-2135z、並走セッション) が [COMPUTED] として
残した s ∈ {2,4} の 3 分類のうち s=2 行を、K2671 (定理 k2map)
の certificate への帰着で全称 [PROVED] に昇格した。
あわせて K2683 の 3 分類・全恒等式を B ≤ 600
(114,680 spot、約 100 倍規模) で再確認した。詳細は proof.md。

## 結果

- **[PROVED] 定理 S2-univ**: すべての s=2 family spot
  (t ∈ (1, cot(π/5))、実数全域) で
  1. D = 2Mcosφ(sin3φ−cos3φ) = 2A·N^(k−2)(A+B)(2AB−(A−B)²)
     (K2671 k2map piece。s=2 ドメインは certificate 領域 A
     第 1 部分区間 (1, t* ≈ 1.40788) に包含、
     cot(π/5) ≈ 1.37638 < t* は整数比較で厳密確認)。
  2. D 達成集合はちょうど 2 つ = q0 族 {q0+, Pa@1, Pc@1, Pb@2, Pd@2}
     + y 鏡像 (K2671 winners_D {0,2,4,6,8}/{1,3,5,7,9} の
     model ラベル対応を座標符号で証明)。
  3. box(T±) = M(1+sin4φ−cos4φ) = D(T) (T± = y 鏡像対 rung 1・2 +
     single rung 0、手証明)。
  4. D(T) − D = 2A(A−B)·N^(k−1) > 0 → SHARP-core は s=2 全域で失敗。
- **[COMPUTED] B ≤ 600 バッテリー**: 114,680 spot
  (s=2: 41,211 / s=4: 73,469 = ep>0 36,979 + ep<0 36,490)。
  全恒等式成立・ep 分離例外なし・勝者族一定 (K2683 の 3 分類を
  約 100 倍規模で再確認)。ep>0 ⟺ (A−B)² > 2B² の整数判定。
- **[COMPUTED] 交差検証**: K2681 s24probe 190 行と D = D(T) 判定
  190/190 一致 (第三の独立実装)。
- K2683 残課題「s=2 の K2671 k2map による全称定理化」を完了。
  s=4 minimality は残課題のまま (§6)。

## ファイル

| ファイル | 内容 |
|---|---|
| proof.md | 定理 S2-univ の証明 (K2671 帰着・index 対応・box(T±) 手証明)・s=4 再確認・機械検証・残課題 |
| scripts/model.js | 2040z kit verbatim (sha256 0819e248…、byte-exact 回収・照合済み) |
| scripts/s24_classify.js | census / s2ident / s4form / verify / xcheck 5 モード (BigInt 厳密) |
| outputs/verify-B600.json | メイン証明書: 114,680 spot の全恒等式バッテリー |
| outputs/verify-B120.json | 決定性確認用 (B ≤ 120、2 回実行 byte 一致) |
| outputs/xcheck-probe.json | K2681 s24probe 190 行との交差検証 (190/190) |
| outputs/census-s2-B120-digest.json | s=2 census 1,649 spot digest (full 出力の sha256 付き) |
| outputs/census-s4-B120-digest.json | s=4 census 2,950 spot digest (同上) |
| outputs/s2ident-B30.json | s=2 恒等式の詳細行データ (B ≤ 30) |
| outputs/s4form-B60.json | s=4 閉形式・beater 検査 (B ≤ 60) |
| inputs/s24-probe-rows.json | K2681 s24probe から抽出した 190 行 (xcheck 入力) |
| MANIFEST-sha256.txt | 上表以外の sha256 |

## 再現

```
node scripts/s24_classify.js verify 600 600   # outputs/verify-B600.json (約 25 秒)
node scripts/s24_classify.js verify 120 120  # outputs/verify-B120.json
node scripts/s24_classify.js census 2 120    # s=2 census (stdout)
node scripts/s24_classify.js census 4 120    # s=4 census (stdout)
node scripts/s24_classify.js s2ident 30      # s=2 恒等式詳細
node scripts/s24_classify.js s4form 60      # s=4 閉形式検査
node scripts/s24_classify.js xcheck inputs/s24-probe-rows.json  # 190/190
```

- Node.js 18+ (BigInt)。依存なし。決定性: verify B120 を 2 回実行し
  byte 一致を確認済み。census モードは全行で WD_core と C(n,5)
  全列挙の D を照合 (不一致で throw)。
- ドメイン: gcd(A,B) = 1、s=2 は B ≤ 600 で t ∈ (1, cot(π/5))、
  s=4 は t ∈ (cot(π/9), cot(π/7)]。
- census full 出力 (census-s2-B120.json 610KB / census-s4-B120.json
  1.2MB) は digest の full_sha256 により決定的再生成可能なので
  出版対象から除外 (2040z kit の digest 慣例に従う)。

## 判定ラベル

[PROVED] 手証明または K2671 の機械検証付き全称証明への厳密な帰着、
[COMPUTED] 有限全数検証 (列挙は完全)、[OBSERVED] 数値記録。
check.py / build.py は未実施 (repo checkout なし、慣例開示)。

## 開示

- 本セッションの初期出力には勝者ラベルの規約バグ
  (絶対座標符号 → model index 規約) と xcheck モードの行分解
  バグがあった。再検証で発見・修正し、修正後の出力で K2683 の
  q0 族・T 族との一致を確認済み (proof.md §4)。D 値・恒等式は
  最初から正しく、出版済み結果との数値の不一致は存在しない。
- model.js は 2040z kit の公開ファイルを byte-exact に回収
  (sha256 0819e248… 照合、4294 bytes)。一時的に用いた転写版
  (コード本体は byte 一致、ヘッダコメントのみ相違) とは
  出力 sha が完全一致することも確認済み。
