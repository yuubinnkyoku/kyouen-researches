# Claim: 2026-12-24 2150z — dim ker B センサス 251 ≤ q ≤ 401 拡大: 新影例外 9 個 (q=269 が初の dim 12)・U1 78/78・ANOMALY-EQUIVALENCE・K_atom 分類完成 ((E_5)^3 と QR_17^⊥ の 2 新型・m|h 25/25)

## Status: CLOSE (2026-12-24 21:55Z fetch-back 検証済み: 出版 20 ファイルすべて remote main と byte-exact 一致・3 commit 158e63b1/73993247/c35bc01a)

## セッション

2100z fastlane の直接続き (K3210-K3213 出版完了後・同一実行の
第 2 ハーフ)。開始時 HEAD 88ad78bce5 (21:39:49Z)。n11 battery
レーンのファイル群には非接触。

## 主張

1. **センサス拡大 (K3214・computation/computed)**: 251 ≤ q ≤ 401
   の 26 奇素数。**新影例外 9 個** {251, 257, 269, 281, 347, 353,
   373, 389, 401}・影例外は 25/78 (32.1%)。**q=269 は初の
   dim 12 (k=6)**・q=373 は 3∤h の dim 8。**U1 (det E ≠ 0)
   78/78**。mod-24 順方向 19/19 生存・逆方向違反 +3。P2′ +6・
   P3 +2・E3K 3k|h +3・gap +2 (257/281 は dim=2 で gap=4)。
2. **ANOMALY-EQUIVALENCE (computed 6/6)**: mod-24 逆方向違反集合
   = 1_M ∉ ker 集合 = {109, 149, 167, 269, 373, 389}。
3. **K_atom 分類完成 (K3215・proposition/computed・25/25)**:
   UNIFORM-ATOM LAW 25/25・**m | h 25/25**・ブロック長 n_i | h
   25/25。q=269 = **(E_5)^3 (符号同型確定**・関係コード rep^3・
   3 disjoint 5-block)。q=373 = **QR_17^⊥** (重量分布一致で同定・
   同型未証明)。

## 検証

- census 2 回実行・数値フィールド全一致 (time 欄のみ相違)。
- verify_census.py V1-V9: 新例外 9 個 ALL PASS。
- (E_5)^3: 畳み込み重量分布一致 + 関係コード rep^3 + disjoint
  5-block 分割 (verify_katom_types.py・verify_relation_code.py)。
- QR_17^⊥: QR 符号の独立構成 (剰余集合 + all-ones) で重量分布が
  符号側・双対側の両方で一致。
- 依存: light_cprime.py・census_3_250.json は出版済みキットの
  MANIFEST-sha256 と照合済み (byte-exact)。

## エピステミック状態

数値は computed (決定的・有限)。mod-24 順方向・ANOMALY-
EQUIVALENCE・UNIFORM-ATOM LAW・m|h・ブロック長 h-整除則は
conjectured (全称未証明)。(E_5)^3 は符号同型として computed-
determined。QR_17^⊥ と [15,6,6] は重量分布一致による同定。
U1 は有限証明書で全称ではない。11×11 空盤 UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施 (repo checkout なし・
慣例開示)。
