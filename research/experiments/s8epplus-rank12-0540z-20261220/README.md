# R12-UNIV kit: s=8 ep+ q0 rank = 12 exactly (fast lane s11, 0540z 2026-12-20)

定理 R12-UNIV (K2694): s=8, ep>0 (Re(z⁸)<0, φ ∈ (π/16, π/15]) の全有理 spot で
rank(box_q0) = 12 exactly。box_q0 未満の達成値は 11 値 (spot 不変)、
apex2×cross のみ窓内 1 交差 (rank は一様)、t* = cot φ* は無理数。

主文書: proof.md、補遺: addendum-tstar8p.md (T*-IRR / NO-TIE)。

## ファイル

- proof.md — 主張・値鎖・gap カスケード S1..S4・2 段階認証・機械検証表
- addendum-tstar8p.md — t* の整数多項式化と無理性
- r12cert.js — 本体認証器 (modes: enum / sweep / polyid / certify)
  - 2^256 scaled BigInt 区間演算 + Maclaurin 厳密区間 + π 区間
  - Q(√2, β) 4 次体厳密演算 (左端 φ0 = π/16 退化点の strip 用)
  - strip (C0..C3 テイラー) + interior (共有適応分割木)
  - 13 gap 条件 (A0..A5, S1..S4, A9..A11) + ACH 144 + 区別 12 + h 認証
  - signature dedupe: 26,334 集合 → 6,526 型
- tstar8p.js — P_h(t) = 2t(t−1)q8(t) の記号導出・15 spot 照合・有理根定理
- xcheck8.js — 独立 float 全数チェック (grid 2^17 + 150 spot)
- model.js — 盤面生成 (0330z R89-UNIV kit と同一ファイル)
- outputs/r12-certify.json — certify 証明書 (allOK true、決定性 2 回 byte 一致)
- outputs/r12-enum.json — B=40 150 spot 完全列挙 (全検査 PASS)
- outputs/r12-sweep.json — B=60 350 spot 族達成検査 (fail 0)
- outputs/r12-polyid.json — 49 恒等式 (allOK)
- outputs/r12-tstar8p.json — t* 多項式証明書 (allOK)
- outputs/r12-xcheck.json — 独立 float xcheck 結果
- MANIFEST-sha256.txt — SHA-256

## 再現手順

```sh
node r12cert.js polyid    # 49 恒等式 (即時)
node r12cert.js enum      # 150 spot 全列挙 (~2 分)
node r12cert.js sweep     # 350 spot (~1 分)
node r12cert.js certify   # 84,838 gap + 144 ACH + 区別 + h (~4 秒)
node r12cert.js certify   # 決定性確認 (byte 一致)
node tstar8p.js           # t* 多項式 (即時)
node xcheck8.js           # 独立 float (~15 分)
```

## 主な数値

- 窓: (π/16, π/15]、幅 π/240 ≈ 0.013090。左端 φ0 = π/16 は 8φ0 = π/2 の退化点
  (縮退群: {D,minV}=β, {far,near}=g6, {mv2,apex2}=√2, {cross,crossF,cf2}=1−f2, {X,boxq0})
- epsbar ≈ 2.769e-4 (strip 被覆の最小)、interior root 幅 ≈ 0.012813
- certify: gap 84,838 タスク (6,526 型 × 13) + ACH 144、maxDepth 12、総 node 98,194、fail 0
- 交差: t* ∈ (24/5, 29/6) [PROVED 無理数]、float ≈ 4.831888995
- 達成値総数 45 不変 [COMPUTED]、D = g6−g10 = 2sin2φ·f8 は SHARP-core analog
- 構造恒等式: minV−D = near−far = −2Re(z⁸)(A²−B²−2AB) (EMIRROR 整合)

## s=8 両側の対照

| | ep+ (本 kit, K2694) | ep− (K2693, 0500z) |
|---|---|---|
| 窓 | (π/16, π/15] | (π/17, π/16) |
| below-set | 11 値 (spot 不変) | 17 形式 (15 常時 + 2 条件付き) |
| 交差 | 1 本 (apex2×cross) | 7 本 |
| rank | 12 一様 | 16/17/18 の 3 相位 |
| gap 条件 | 13 (S1..S4 3 項選言) | 58 (LEOR + 領域分割) |
| strip 体 | Q(√2, β), β=√(2−√2) | Q(α), α=2cos(π/8) |
