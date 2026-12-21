# e2-span111-branch-orbits second-host re-exec (0525z)

date: 2026-12-10
lane: 長期レーン (n11, sandbox second host)
status: 完了 (4 出力とも 2 回実行・PID 正規化後 byte-identical)

## 対象キット

`research/experiments/e2-span111-branch-orbits-20261209` (K1945 の機械検証キット:
span-111 分岐 neg(52,29) (225w²−754r²=6561) の軌道解明・T6/T7 一般補題・
第 4 メンバー予言 (w,r)=(123355809,−67385304)→span 157,478,043・
T9 センサス補題による E2(m≤500,001) 厳密化)。

## 結果

別ホスト (sandbox・repo checkout なし) でゼロ転写 fetch → ピン検証 → 4 スクリプトを各 2 回実行:

- **e2_span111_orbits.js: run1 == run2 == 出版ログ (PID 正規化後 byte-identical)**
  (データ行は完全一致・52,429B+警告 2 行・exit 0 ×2・即時)。
  基本単位 ε=836977699+2032062√169650・4 解空間軌道・204 点行・96 新点
  (最大 span ~3.28×10⁷⁸) すべて再現。
- **e2_span111_verify.js: run1 == run2 == 出版ログ (PID 正規化後 byte-identical)**
  (928B+警告・exit 0 ×2)。V1 幾何共円・V2 分岐 Pell・V3 disc 平方・
  V4 companion 閉包 ALL PASS・V5 センサス補題 420 点 violations=0・
  span≤500000 完全リスト 67 個 (max=3723242)・**E2(m≤500001) 厳密**再現。
- **e2_span111_t6.js: run1 == run2 == 出版ログ (PID 正規化後 byte-identical)**
  (458B+警告・exit 0 ×2)。T6 420 点 OK=420 BAD=0・r フリップ軌道 24 点・
  大型ケース (w,r)=(123355809,−67385304) s 整数 17 桁再現。
- **e2_span111_t7.js: run1 == run2 == 出版ログ (PID 正規化後 byte-identical)**
  (317B+警告・exit 0 ×2)。T7a 420 点・T7b 再構成側 PASS=16・
  r フリップ側 FAIL(as expected)=16 再現。

## PID ノイズの開示 (重要)

出版 4 ログはいずれも末尾に本 sandbox 環境の node 起動警告行
`(node:NNN) [UNDICI-EHPA] Warning: ...` (+trace-warnings 行) を含み、
**著者セッションも同じ sandbox 環境で stderr を 2>&1 で capture していた**ことが
PID (362/596/704/728) から確認できる (provenance 観察)。
本ホストの再実行も同じ警告行を出すが PID は実行ごとに異なるため、
`(node:[0-9]*)` の 1 トークンのみ正規化して比較した (e2-wcensus 再実行の
progress log と同じ扱い)。**データ行 (全 4 出力) は正規化なしで byte-identical**:
run1 == run2 == 出版の差分は警告行の PID 桁のみ。

## 手順 (session-log.md 参照)

1. キット 8 ファイル (スクリプト 4・出版ログ 4) をゼロ転写 fetch:
   **sha256 MANIFEST ピン 8/8 直接一致 + git blob SHA-1 gate 8/8**。
2. 入力 2 件を K1944 キットからゼロ転写 fetch: `e2_branch_table_1m.log`
   (ピン 3a64309f…・**+LF 則**・LF 復元で一致)・`e2_w_census_1m.log`
   (ピン 6e009493…・**+LF 則**・LF 復元で一致)・git blob 2/2。
3. `node scripts/e2_span111_orbits.js` ×2 → `node scripts/e2_span111_verify.js` ×2 →
   `node scripts/e2_span111_t6.js` ×2 → `node scripts/e2_span111_t7.js` ×2
   (verify は本ホストの orbits 出力を既定パスに置いて実行)。
4. 決定論は構造的 (Date/乱数なし・BigInt のみ・CF と軌道歩行は固定順)。

## 開示

- 本キットは sandbox 実行のため check.py / build.py は未実行 (repo checkout なし・慣例開示)。
- mount 到達不可 (scheduled task 実行)。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 11×11 空盤は **UNKNOWN のまま**。本キットは既刊主張 (K1945) の第二ホスト独立検証のみで、
  主張の変更はない (「ちょうど 2 軌道」は非主張のまま)。
- 同一セッションで e2-branch-local-obstruction (8d7f8d79+cdafd42b) と
  e2-samefield-structure (0cb74ade+c7f32ca8) の再実行キットを出版済み。

## ファイル

- `scripts/` — 元キットのピン済みコピー 4 件 + 入力 2 件 (K1944 ピン一致の LF 復元版)。
- `output/` — 本ホストの再実行出力 8 件 (4 出力 × run1/run2・警告行の PID は本ホストのもの)。
- `session-log.md` — 詳細プロトコル・fetch-back 記録。
