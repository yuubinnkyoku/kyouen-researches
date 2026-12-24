# oddq-census-ext-251-401 (2150z fastlane, 2026-12-24)

dim ker B センサスの 251 ≤ q ≤ 401 拡大 (26 奇素数) と、
全 25 影例外の K_atom 重量分布による分類。

## 成果 (すべて computed・有限)

1. **新影例外 9 個** {251, 257, 269, 281, 347, 353, 373, 389, 401}。
   q=269 は初の dim 12 (k=6)。影例外は 3 ≤ q ≤ 401 で 25/78 素数。
2. **U1 有限証明書 (det E ≠ 0) を 78/78 に拡大**。
3. **mod-24 順方向 19/19 生存** (q ≡ 11, 17 mod 24 ⟹ dim>0)。
   逆方向違反 +3 (269, 373, 389)。
4. **ANOMALY-EQUIVALENCE**: mod-24 逆方向違反 = 1_M ∉ ker =
   {109, 149, 167, 269, 373, 389} (6/6)。異常例外の K_atom
   ブロック長はすべて 3 と互いに素、正常例外はすべて 3 の倍数
   (25/25・観察)。
5. **K_atom 分類 25/25**: E_3 (13)・(E_3)^2 (4)・E_5 (3)・E_7 (1)・
   E_9 (1)・[15,6,6] (q=89) に加え、**q=269 = (E_5)^3 (符号同型
   確定・双対 rep^3 の 3 disjoint 5-block)**、**q=373 = QR_17^⊥
   (重量分布一致で同定・同型未証明)**。**m | h は 25/25**、
   各ブロック長 n_i | h も 25/25。
6. P2′ 違反 +6 (計 12)・P3 違反 +2 (計 4)・E3K 3k|h 違反 +3
   (計 7)・gap 違反 +2 (257, 281 は dim=2 で gap=4)。

## 検証

- census 2 回実行・数値フィールド全一致 (time 欄のみ相違)。
- verify_census.py V1-V9: 新例外 9 個 ALL PASS (第 2 GF(2) 実装・
  Bv=0 直接検証・det E の GF(p) 3 素数交叉検証ほか)。
- (E_5)^3: 畳み込み重量分布一致 + 関係コード rep^3 + disjoint
  5-block 分割 → 同型確定。
- QR_17^⊥: QR 符号の独立構成で重量分布一致 (双対側も)。

## ファイル

- scripts/census_light.py — センサス本体 (K3210 キットと同一)
- scripts/atom_structure.py — 原子分割 (K3210 キットと同一)
- scripts/verify_census.py — V1-V9 バッテリ (K3210 キットと同一)
- scripts/katom_weights.py — K_atom 重量分布全列挙・古典候補照合
- scripts/verify_katom_types.py — (E_5)^3 畳み込み・QR_17 構成検証
- scripts/verify_relation_code.py — 関係コード (双対) の直接計算
- outputs/census_251_401.json — 本体 (26 素数)
- outputs/census_251_401_rerun.json — 再実行 (決定性確認)
- outputs/census_251_401.log — 実行ログ (要約行込み)
- outputs/census_251_401_verify.json — V1-V9 結果
- outputs/katom_weights.json — 25 例外の K_atom 重量分布
- notes/notes-2150z.md — 詳細な考察と法則の定式化

依存は MANIFEST-dependencies.txt 参照 (light_cprime.py は出版済
K3210 キットの scripts/light_cprime.py と byte-exact)。
