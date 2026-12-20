# fourthuniv-0200z: 系 FOURTH (q0 rank ≥ 5) の全偶数 s ≥ 8 全称化キット

K2688 (2355z) の系 FOURTH は I1-I4・原子順序の一部・u<v を機械区間認証
(s ∈ [8,30]) に依存し、s > 30 の主張を控えていた。本キットは
I1-I4 の手証明 (崩壊形・解析下界・単調性)、Y 族・X 族の全原子順序の手証明、
u < v の完全崩壊、V_X = X の確定 (Lemma XW) により、
**系 FOURTH-univ (q0 rank ≥ 5、全偶数 s ≥ 8 両分岐) [PROVED]** を確立する。

## ファイル

- `proof.md`: 手証明全文 (§0 記法・§1-§4 I1-I4・§5 Lemma Y1-univ・
  §6 Lemma XW・§7 系 FOURTH-univ chain・§8 認証定数・§9 機械検証・
  §10 整数形・§11 慣例開示)
- `fourthuniv.js`: 検証スクリプト (identity / sweep / certify の 3 モード)
- `outputs/fourth-identity-a.json`: identity 結果 (2783 grid 点 allOK)
- `outputs/fourth-sweep-a.json`: sweep 結果 (12804 spot allOK)
- `outputs/fourth-certify-a.json`: certify 結果 (20 項目 allOK)
- `MANIFEST-sha256.txt`: 各ファイルの SHA-256

## 実行方法

```sh
node fourthuniv.js identity outputs/fourth-identity-a.json
node fourthuniv.js sweep    outputs/fourth-sweep-a.json
node fourthuniv.js certify  outputs/fourth-certify-a.json
```

- identity: s ∈ {8..64} 偶数 × φ 窓 96 分割の float grid で全恒等式
  (I1/I2/I3 崩壊形・uspan 崩壊形・X_v = X)・原子順序・不等式を検証。
- sweep: 有理 spot (B ≤ 60, A ≤ 1200, gcd = 1, 偶数 s ∈ [8,50]) を
  BigInt 整数形で厳密検証。s > 30 (4367 spot) は K2688 未カバーの新領域。
- certify: 手証明で使う有理定数 (π の区間、cos(2/5) > 23/25、√2 < 10/7、
  27/28 和、713219/3268864、(72s+1294)/175、13/25) を BigInt で厳密認証。

決定性: 各モード 2 回実行で出力 byte 一致を確認済み。

## 結果の要約

- I1: Y − F4 = 2M sin(φ−e) P(φ) > 0 (完全崩壊、機械不要)
- I2: Y − minV = 2M[sin(3φ−e)g(φ) − sin(2φ+e)] > 0 (2 行証明)
- I3: box_q0 − Y ≥ 2M·B、B > 1 − 3π/16 − 5π²/256 > 713219/3268864 > 0
- I4: G(e) = [box_q0−Y]/M は e について厳密増加、G(0) > 13/25 > 0
- 原子順序 14+14 比較: すべて初等 (g(X)−g(Y) 恒等式で π/4 跨ぎも処理)
- u < v: vspan − uspan = 2[cos(u−e) − cos(2u−e or e+2u)] > 0 (完全崩壊)
- XW: X_v − w = 2[cos e − cos(e+2u)] > 0 ⟹ V_X = X (K2688 の
  「V_X ≥ X」のギャップを閉じる)

依存: K2680/K2681/K2682/K2685/K2686/K2687/K2688 (proof.md §7.3)。
