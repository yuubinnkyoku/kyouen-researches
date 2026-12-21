# e2-samefield-structure second-host re-exec (0515z)

date: 2026-12-10
lane: 長期レーン (n11, sandbox second host)
status: 完了 (3 出力とも 2 回実行・byte-identical)

## 対象キット

`research/experiments/e2-samefield-structure-20261209` (K1948 の機械検証キット:
E2 センサス 110 分岐の同一場 (同一二次体) ペア完全走査・Φ 構成・τ 相互逆性
τ(lo)·τ(hi)=−1/3・単項対応写像・d1 保存定理・quartet 構造の双線形 τ 積恒等式)。

## 結果

別ホスト (sandbox・repo checkout なし) でゼロ転写 fetch → ピン検証 → 3 出力を各 2 回実行:

- **same_field_pairs.js × 1m 表 (65 分岐・212 class rows): run1 == run2 == 出版ログ
  byte-identical** (sha256 `182623fdc9081871ea3f40a8a35836e95caeb3388557cee42c8138e615da6077`,
  8,908 B, exit 0 ×2, 即時)。同一場ペア 9・a+c=9b FAIL=0 再現。
- **same_field_pairs.js × 16m 表 (110 分岐・110 class rows): run1 == run2 == 出版ログ
  byte-identical** (sha256 `a6fc4f84e00805d411a52f1f67abe5b54d392183537193a922fa136f06efebd1`,
  13,068 B, exit 0 ×2, 即時)。**同一場ペアちょうど 14 (全て D 比ちょうど 9・pos-neg 混合・
  3 つ組なし)・単項スワップ写像・Φ 構成 49 neg 分岐・τ 相互逆性・d1 保存**すべて再現。
- **quartet_products.js: run1 == run2 == 出版ログ byte-identical**
  (sha256 `77784aab1c24d3c6c4094b8e0d62e83347c9588986bd9d64b41949a929b24819`,
  2,390 B, exit 0 ×2, 即時, TOTAL_BAD=0)。quartet Q1/Q2 の双線形 τ 積恒等式
  (w_neg=−den(τ(A₁))·num(τ(B₂)) など全 OK 行) 再現。

## 手順 (session-log.md 参照)

1. キット 5 ファイル (スクリプト 2・出版出力 3) を GitHub コネクタ経由でゼロ転写 fetch:
   **sha256 MANIFEST ピン 5/5 直接一致 + git blob SHA-1 gate 5/5**。
2. 入力分岐表 2 件をそれぞれの出版キットからゼロ転写 fetch:
   `e2_branch_table_16m.log` (K1947 kit・sha256 72d005a1… **直接一致**・git blob 15bc431c)・
   `e2_branch_table_1m.log` (K1944 kit・sha256 ピン 3a64309f… は **+LF 則**
   (repo bytes + 末尾 LF == pin・e2-master 再実行で発見済みの K1944 キット固有則) で一致・
   git blob 8b6de32c。実行には著者の真の出力バイト (LF 復元) を使用)。
3. `node same_field_pairs.js <table>` を 1m/16m 両表で各 2 走 → 出版ログと byte-identical。
   `node quartet_products.js` 2 走 (自己完結・τ 値はスクリプト内ピン) → 出版ログと byte-identical。
4. 決定論は構造的 (Date/乱数なし・BigInt のみ・探索順固定)。

## 開示

- 本キットは sandbox 実行のため check.py / build.py は未実行 (repo checkout なし・慣例開示)。
- mount 到達不可 (scheduled task 実行)。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 11×11 空盤は **UNKNOWN のまま**。本キットは既刊主張 (K1948) の第二ホスト独立検証のみで、
  主張の変更はない (quartet 恒等式は機械検証された観察のまま・導出証明は未完了)。
- 同一セッションで e2-branch-local-obstruction 再実行キット (8d7f8d79+cdafd42b) を出版済み。
  e13 再実行は並走 (1f986166) との重複で出版せず。

## ファイル

- `scripts/` — 元キットのピン済みコピー 2 件 + 入力分岐表 2 件 (出版キットのピンと同一)。
- `output/` — 本ホストの再実行出力 6 件 (3 出力 × run1/run2)。
- `session-log.md` — 詳細プロトコル・fetch-back 記録。
