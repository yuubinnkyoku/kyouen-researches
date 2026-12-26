# claim 2026-12-26 0645z: gtype (K63-GAMMATYPE)

- **status**: CLOSED
- **claim**: M = 5^K q ファミリーで K3354 の goodness パリティ γ と
  K3347/K3349 の mod-6 型分類は一致する: (B1) R-family（K 偶数・
  q ≡ 1 mod 12）では γ = [a 偶]⊕[3|a]⊕((K/2) mod 2) で
  type R ⟺ [a 偶]⊕[3|a] = 0（4レジーム解析）、(B2) I-family
  （K 奇数・q ≡ 5 mod 12）では γ = 1⊕[a 偶]⊕[ℓ≡3 or 1 mod 4]
  で 8残差が型と γ を決定、(B3) 統一形 **type R/A ⟺ γ = ⌊K/2⌋
  (mod 2)**。(B4) K3354 計数公式の特化で I2R1 は type M k=2・
  type R k=1（シングルトン）、I4R1 は type R k=3・type M k=2、
  I6R1 は type R k=3・type M k=4、I-family は k=(K+1)/2。
  (B5) K ∈ {1..8}・q < 20000 の全列挙 8,992 クラスで点数予測と
  一致・両クラス非空・違反 0。
- **kind**: 全称定理（手証明: γ 定義への π5 代入 + mod-12 平方残差
  の4レジーム / 8残差ケース解析 + K3354 Case 1/2 公式の 5^K q 特化。
  B5 は独立実装による全列挙実験検証）。
- **verification**: verify モード 7 checks ALL PASS（γ 閉形式
  35,904 インスタンス・ケース解析 4+8・全列挙 8,992 クラス違反 0）。
- **artifacts**: research/experiments/gtype-0645z-20261226/（README・
  scripts/gtype.py・outputs/gtype-verify.json・MANIFEST-sha256）、
  K3404 item、log。
- **scope**: M = 5^K q（q 素数・q ≠ 5・R-family は K 偶数かつ
  q ≡ 1 mod 12・I-family は K 奇数かつ q ≡ 5 mod 12）限定。
  K 奇数 + q ≡ 1 mod 12（E_I 奇数・M ≡ 2 mod 3）は K3354 の
  枠組み外。クラス点の対幾何（gap・ε・G）は含まない。
  11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py
  未実施（repo checkout なし・慣例開示）。
- **session**: 0645z fastlane 2026-12-26 compaction 継続
  （K3403 出版に続く第7成果）。項目番号は K3399 → K3404 に改番（2026-12-26 0815z・w37 round10 の K3399 先着使用との衝突解消・後着改番規約）。
