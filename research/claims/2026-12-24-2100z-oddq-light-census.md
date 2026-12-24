# Claim: 2026-12-24 2100z — O(q²) 軽量抽出器 (出版 14 素数と完全一致) と dim ker B センサス q ≤ 250: 新影例外 10 個・U1 q≤250・経験則の集中反証 (mod-24 逆方向・P2′・P3・E3K 整除・gap・SECTOR-IND)・UNIFORM-ATOM LAW

## Status: CLOSE (2026-12-24 21:44Z fetch-back 検証済み: 出版 20 ファイルすべて remote main と byte-exact 一致・3 commit 8ca715f2/dfd86b65/5935cf64)

## セッション

2100z fastlane (前セッションからの続き・軽量抽出器の完成と検証を
引き継ぎ)。開始時 HEAD a6a556a45 (n11-9498 ck25・21:09:59Z)。
n11 battery レーンのファイル群には非接触。

## 主張

1. **O(q²) 軽量抽出器 (K3210・method/active)**: 出版抽出
   (O(q⁴) メモリ・q=89 で 601.5s/877MB) を O(q²) で正確に再現。
   出版 14 素数と d・pairs・rows・sec・E (行符号除く)・
   **dim ker B・atoms が完全一致**、|det E|/2^(h−1) が出版 det C
   と 23 素数で完全一致。行符号不変性補題 (proved) により軌道
   選択が構造不変量に影響しないことを初等証明。
2. **dim ker B センサス q ≤ 250 (K3211・computation/computed)**:
   全 52 奇素数。**新影例外 10 個 {107,109,113,131,137,149,
   167,179,227,233}** (影例外集合 16 個・30.8%)。q=233 は初の
   dim 8 (k=4)。q=109 は初の 3∤h 例外。**U1 有限証明書
   (det E ≠ 0) を q ≤ 250 に拡大 (52/52)**。
3. **経験則の集中反証 (K3212・proposition/computed)**:
   - mod-24 逆方向: 109 (≡13)・149 (≡5)・167 (≡23) で反証。
     順方向は 13/13 で生存。
   - P2′ (K3207): 6 件反証 (101,113,131,179,227,233・すべて
     予測の反対)。旧 P2: 7 件反証。**q=149 判別実験は P2′ 側が
     的中** (K3207 の予測どおり)。
   - P3 (dim 反転): 149・167 で反証 (初の f(S)≠f(M) 例外)。
   - E3K 整除 6k|q+1: 109・149・**233 (k=4・12∤234)** で反証。
     K3209 補題 A の dim=8 排除予測も反証。
   - gap ∈ {0,2}: 109 (4)・131 (6) で反証。
   - SECTOR-IND 例外側: 149・167 で反証 (1_M ∉ ker・直接検証)。
4. **UNIFORM-ATOM LAW (K3213・proposition/computed)**: 16 例外
   すべてで kernel は h 列を m 同サイズ原子に完全分割し、縮約
   コードは E_{2k+1} 型 (10 例外)・(E_3)^k 型 (4 例外)・q=89 の
   [15,6,6] 型の 3 型に分類 (重量分布の全列挙で厳密同定)。
   E3K の (E_3)^k 原子構造は q=89 では不成立。

## 検証

- validate_light.py: 出版 14 素数 ALL OK (依存 8 JSON は出版
  MANIFEST-sha256 と sha256 照合・byte-exact)。
- census 2 回実行 byte-identical。
- **verify_census.py V1-V9**: 新例外 10 個 + q=101 の 11 素数で
  ALL PASS (第 2 GF(2) 消去実装・Bv=0 直接検証・行符号 4 マスク
  安定・f(S)/f(M) 再計算・det E の GF(p) 3 素数交叉検証・CR1・
  dim ≤ v2(det C) (proved)・第 2 実装での原子分割一致)。
- own-bug 発見・修復: in_span (leading-bit 仮定の誤った reduction)
  をランク比較に置き換え、1_M ∈ ker を全例外で直接 Bv=0 で
  再検証 (131/137/179/233 の値が訂正された)。訂正後の値を出版。

## エピステミック状態

数値は computed (決定的・有限)。反例は有限確定。順方向 mod-24・
UNIFORM-ATOM LAW・実現則は conjectured。U1 は q ≤ 250 の有限
証明書で全称ではない。[15,6,6] 同定は重量分布一致による。
全称主張なし。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
