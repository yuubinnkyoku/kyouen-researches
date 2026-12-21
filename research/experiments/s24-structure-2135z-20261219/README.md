# s24-structure-2135z: s ∈ {2,4} の D 構造の完全決定 (fast lane s11, 2026-12-19 21:35Z)

K2681 s24probe の「s ∈ {2,4} で D ≠ D(T) が多発」観察を構造的に
完全決定した。1156 spot の C(n,5) 全列挙 (BigInt 厳密) で
3 分類 (s=4 ep<0 / s=4 ep>0 / s=2) を確定し、非自明な 2 つの
勝者閉形式を得た。詳細は proof.md。

## 結果

- **[COMPUTED] 定理 S24 (3 分類, 1156/1156)**:
  - s=4, ep<0 (369): D = D(T)、勝者 T 族 4、第 2 値 = minV (8 集合)。
    s >= 6 の family 法則がそのまま成立。
  - s=4, ep>0 (374): D = 2M sin2φ = 4AB(A²+B²)^(k−1)、勝者 q0 族 2、
    第 2 値 = D(T) 値 (12 集合)、minV は達成されない (D < minV < D(T))。
  - s=2 (413, すべて ep<0): D = 2Mcosφ(sin3φ−cos3φ)
    = 2A(A²+B²)^(k−2)(A+B)(2AB−(A−B)²)、勝者 q0 族 2、
    第 2 値 = D(T) 値 (22 集合)、minV = 2M < D (達成されない)。
- **[PROVED] 閉形式導出** (proof.md §3): q0 族は反対角線対称
  ((x,y) → (−x,y) で不動・対)、u-span = v-span (正方形 box)。
  s=4 ep>0: u-span = f̃₁+g̃₁ = 2sin2φ (恒等式
  g̃₁−(s₃−c₃) = −2cos4φ·f̃₁、f̃₁−(s₃+c₃) = −2cos4φ·g̃₁)。
  s=2: u-span = (s₄−c₄)+f̃₁ = 2cosφ(sin3φ−cos3φ)。
- **[COMPUTED] 交差検証**: K2681 s24probe (190 spot、独立実装) と
  D = D(T) 判定 190/190 一致。
- **[PROVED] addendum (§3.4)**: s=4 ep<0 での q0 族 box = cot2φ·D(T)
  > D(T) (等号はちょうど ep = 0)。ep 符号分離の完全な機構
  (ep = 0 で T と同値、ep > 0 で勝ち、ep < 0 で cot2φ 倍で負け)。
  s=2 の gap 恒等式 D(T)−D = M(1−sin2φ+cos2φ) = 2A(A−B)·N^(k−1)
  (積和公式で 3 行証明・413/413 BigInt 検証)。
- SHARP-core (K2681) と第 2 値法則 (K2682) の s >= 6 境界が
  ともに最適であることを示す初の構造的実例。

## ファイル

| ファイル | 内容 |
|---|---|
| proof.md | 結果・q0 族の定義と対称性・閉形式導出・ep 分離・機械検証・残課題 |
| scripts/model.js | 1930z kit verbatim (sha256 0819e248…) |
| scripts/s24_structure.js | census / spot 2 モード (BigInt 厳密全列挙) |
| outputs/s24-census.json | 1156 spot 全データ (D・勝者・第 2 値・閉形式一致) |
| outputs/spot-4-3.json | t=4/3 (s=2) の詳細 (22 第 2 値達成集合を含む) |
| outputs/spot-7-3.json | t=7/3 (s=4 ep>0) の詳細 (12 第 2 値達成集合を含む) |
| outputs/q0ep-check.json | addendum: q0 族 box 743 spot + s=2 gap 恒等式 413 spot の BigInt 検証 |
| MANIFEST-sha256.txt | この表のファイル以外の sha256 |

## 再現

```
node scripts/s24_structure.js census    # outputs/s24-census.json (約 3 秒)
node scripts/s24_structure.js spot 4 3 # t=4/3 の詳細
node scripts/s24_structure.js spot 7 3 # t=7/3 の詳細
node scripts/s24_structure.js q0ep     # outputs/q0ep-check.json (addendum)
```

- Node.js 18+ (BigInt)。依存なし。決定性: census 2 回実行
  バイト一致確認済み (md5 a3befcbb…) [OBSERVED]。
- ドメイン: B <= 60、A <= 500、gcd = 1、s ∈ {2,4} (1156 spot)。

## 判定ラベル

[PROVED] 手証明 (閉形式導出)、[COMPUTED] 有限全数検証
(1156 spot、列挙は完全)、[OBSERVED] 数値記録。check.py / build.py
は未実施 (repo checkout なし、慣例開示)。
