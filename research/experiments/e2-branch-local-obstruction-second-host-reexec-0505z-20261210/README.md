# e2-branch-local-obstruction second-host re-exec (0505z)

date: 2026-12-10
lane: 長期レーン (n11, sandbox second host)
status: 完了 (両スクリプト 2 回実行・byte-identical, TOTAL_BAD=0)

## 対象キット

`research/experiments/e2-branch-local-obstruction-20261209` (K1951 の機械検証キット:
E2 分岐の点整除法則 T1・素数局所障害 T2 (p≡3 mod 4・v₃(a)∈{0,2})・(p,q) プルーニング則 T3・
κ=|τ| 両フレーバー証明 (K1948 次回課題③解決)・35 非出現 Φ 像の分類)。

## 結果

別ホスト (sandbox・repo checkout なし) でゼロ転写 fetch → ピン検証 → 各スクリプト 2 回実行:

- **mod3_obstruction.js: run1 == run2 == 出版ログ byte-identical**
  (sha256 `af86cd556fc3285f8ffcd28ca8e1eddbb794a77e6d2c3c02f775571907468025`,
  10,962 B, exit 0 ×2, ~0.6s/走, **TOTAL_BAD=0 / MOD3_OBSTRUCTION_PASS**)。
- **supplement.js: run1 == run2 == 出版ログ byte-identical**
  (sha256 `d537176793f6caeb25a591f341fe05e7bb42575500d4758e89e46afbef3d9134`,
  909 B, exit 0 ×2, ~0.12s/走, **TOTAL_BAD=0 / SUPPLEMENT_PASS**)。
- stdout 本体も --write 出力と byte-identical (両走とも。
  環境依存の UNDICI-EHPA 実験警告行 (PID 入り) が stderr に 1 行出るのみで
  ログ・stdout 本体には影響しない)。
- 主要数値すべて再現: S1 330 チェック (110 分岐・pos 61 / neg 49)・
  S2 mod-3 センサス 78/32/0・3|b 0・v₃(a)=1 0・78/78・32/32・
  S3/S3b/S13 空性 brute-force デモ 29 件すべて 0 解・
  S4 Ψ²=9id 440・S5 g' 分布 17/0/32・ペア 14・27|a 0・
  S6 独立 same-field 走査 14 ペア (全て比 9・pos-neg・(Φ(β),β))・
  S7 L1-EMPTY 0 / OPEN 34 / 退化 1・S8 Φ⁻¹ 一意 49+14・
  S9 軌道歩行 7 分岐 84 メンバーすべて 3|r・S11 整除 220・
  S12 禁制素数 0/110・v₃(a) 32/78・S14 ペア表 14 (D_lo≡1 mod 3 全件)・
  S15 κ²=τ_lo² 28・X1 σ₀²=μλ 110・X2 τ 相互逆性 28・
  X3 49 Φ 像 T2 構造全件適合 (OPEN 34 個も T2 では殺されず)。

## 手順 (session-log.md 参照)

1. キット 5 ファイル (スクリプト 2・出版ログ 2・README) を GitHub コネクタ経由で
   ゼロ転写 fetch し sandbox の file_system.write_file で直接保存 →
   **sha256 MANIFEST ピン 5/5 直接一致 + git blob SHA-1 gate 5/5**
   (ハッシュゲートがバイト完全性を担保するため抽出経路によらず零転写が成立)。
2. branches_110.txt は e13 再実行ステージングで sha256 検証済みの同一バイト
   (e9935149…, git blob 9c024e34) を再利用。
3. `node scripts/mod3_obstruction.js` ×2 → 出版ログと byte-identical。
   `node scripts/supplement.js` ×2 → 出版ログと byte-identical。
4. 決定論は構造的 (Date/乱数なし・MR 底固定・Pollard rho 固定シード・
   探索順固定・BigInt のみ)。

## 開示

- 本キットは sandbox 実行のため check.py / build.py は未実行 (repo checkout なし・慣例開示)。
- mount 到達不可 (scheduled task 実行)。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 11×11 空盤は **UNKNOWN のまま**。本キットは既刊主張 (K1951) の第二ホスト独立検証のみで、
  主張の変更はない。
- 同一セッションで e13 キット (e81466d4) の第二ホスト再実行も実施したが、出版の窓で並走
  セッションの同一内容キット (1f986166, 0440z) を検知したため非重複プロトコルにより
  出版せず (両ホストの結果は完全一致・実験事実として knowledge に記録)。
  また e2-split-flip 再実行キット (f7d4679d + 14445b82) を出版済み。

## ファイル

- `scripts/` — 元キットのピン済みコピー 3 件 (sha256 は元キット MANIFEST と同一)。
- `output/` — 本ホストの再実行出力 4 件 (両スクリプト run1/run2)。
- `session-log.md` — 詳細プロトコル・fetch-back 記録。
