# session-log: e2-branch-local-obstruction second-host re-exec (0505z, 2026-12-10)

対象: `research/experiments/e2-branch-local-obstruction-20261209` (s11 高速レーン 2026-12-09 刊,
K1951)。本セッションは長期レーン (n11) の sandbox 第二ホスト。

## S1: ゼロ転写 fetch (2026-12-10T04:47Z 時点の main)

GitHub コネクタ (get_file_contents) で 5 ファイルを取得し、sandbox の
file_system.write_file で直接保存 (手転写なし。tool-result JSON 経由の代わりに
コネクタ書き込み + ハッシュゲートでバイト完全性を担保する零転写経路)。

| ファイル | git blob SHA-1 (取得通知 vs 再計算) | sha256 (MANIFEST ピン) |
|---|---|---|
| README.md | 70fc8d6c… OK | 535ff6e1… OK |
| scripts/mod3_obstruction.js | 05f02460… OK | 2e9b1d3c… OK |
| scripts/supplement.js | b23d9da5… OK | 72dba843… OK |
| output/mod3_obstruction.log | 1b4b6c24… OK | af86cd55… OK |
| output/supplement.log | 92845344… OK | d5371767… OK |

- git blob SHA-1 gate: **5/5** (python3 で `sha1("blob <size>\x00" + bytes)` を再計算)。
- sha256 は元キット MANIFEST ピンと**全件直接一致** (repo バイトそのまま。
  e2-master 79ba75b5 キットで見つかった「+LF 則」は本キットには不适用)。
- branches_110.txt は e13 再実行ステージングで sha256 検証済みの同一バイト
  (e9935149…, git blob 9c024e34) を再利用 (元キット README の正本同一 bytes 主張とも一致)。

## S2: 実行 (各スクリプト 2 走)

環境: node v22.23.5, Python 3.12.14 (sandbox・repo checkout なし・外部ネットワークなし)。

```
node scripts/mod3_obstruction.js   # exit 0, ~0.6s  (../output/ に --write)
node scripts/mod3_obstruction.js   # exit 0, ~0.6s
node scripts/supplement.js         # exit 0, ~0.12s
node scripts/supplement.js         # exit 0, ~0.12s
```

- mod3_obstruction: run1 == run2 == 出版ログ **byte-identical**
  (sha256 af86cd556fc3285f8ffcd28ca8e1eddbb794a77e6d2c3c02f775571907468025, 10,962 B)。
- supplement: run1 == run2 == 出版ログ **byte-identical**
  (sha256 d537176793f6caeb25a591f341fe05e7bb42575500d4758e89e46afbef3d9134, 909 B)。
- stdout 本体 (環境警告行 UNDICI-EHPA (PID 入り) を除く) も --write 出力と
  byte-identical (両スクリプト・両走とも)。警告行は本 sandbox の node 起動ごとに
  PID が変わるため stderr のみで差分、ログ・stdout 本体に影響なし。
- **TOTAL_BAD=0 / MOD3_OBSTRUCTION_PASS・TOTAL_BAD=0 / SUPPLEMENT_PASS**。
- 再現数値: S1 330 チェック (110 分岐・pos 61 / neg 49)・S2 センサス 78/32/0・
  3|b 0・v₃(a)=1 0・D=0 分岐 78/78 で 3|a かつ min 点 r≡0・D=1 分岐 32/32 で
  3∤a・3∤b・S3 デモ 10 分岐・S3b v₃(a)=1 三つ組 5 個・S13 デモ 14 件、
  すべて brute-force (|w|,|r|≤400) 0 解・S4 Ψ²=9id 440・
  S5 g' 分布 17/0/32 (g'=3 は 0 と予想どおり)・ペア 14・27|a は 0・
  S6 独立 same-field 走査 14 ペア (全て比 9・pos-neg・(Φ(β),β) 型)・
  S7 非出現 Φ 像 L1-EMPTY 0 / OPEN 34 / 退化 1 (neg(1,1)→pos(1,1) 型)・
  S8 Φ⁻¹ 一意候補 49/49 + ペア pos メンバー 14/14・
  S9 D≡0 分岐の軌道歩行 7 分岐 84 メンバーすべて 3|r (CF-cap skip 39・u≥10¹³ skip 32)・
  S11 点整除 220/220・S12 b 禁制素数 0/110・a 禁制素数 0/110・v₃(a) 分布 32/78・
  S14 ペア表 14 (D_lo≡1 mod 3 全件・CF-exceeded 2/2 も T4' で被覆)・
  S15 κ²=τ_lo²+単項像 on-branch 28・X1 σ₀²=μλ 110/110・
  X2 κ²=(p,q) レベル τ_lo²+相互逆性 τ(lo)τ(hi)=−1/3 28・
  X3 49 Φ 像 T2 構造全件適合 (OPEN 34 個すべて T2 必要構造を満たし殺されず)。
- 決定論は構造的 (Date/乱数なし・MR 底固定・Pollard rho 固定シード・探索順固定・
  BigInt のみ) で、ホスト間 byte-identity は期待どおり。

## S3: push 前確認 (2026-12-10T04:55Z)

- 最新 main HEAD: 1a41bc72 (04:48:58Z, 並走セッションの 11426 reclaim claim。
  本キットとパス重複なし)。
- `research/experiments/e2-branch-local-obstruction-second-host-reexec-0505z-20261210/` は
  404 (パス空き)。
- `research/log/2026-12-10-s11-e2-branch-local-obstruction-second-host-reexec.md` は
  404 (パス空き)。
- e2-branch-local-obstruction の再実行キットは main に存在しない (重複なし)。

## S4: 出版

`file_system.read_file → github_app.push_files` のゼロ転写経路で 11 ファイルを 1 コミットで
main に直接反映 (branch/PR なし・AGENTS.md 規約どおり)。

## S5: fetch-back 検証 (出版後・2026-12-10T04:58Z)

push コミット 8d7f8d79 (2026-12-10T04:56Z 頃) の全 11 ファイルを GitHub コネクタで
再取得し byte-exact 照合:

- **fetch-back 11/11 byte-exact MATCH** (cmp 全件一致・出版原盤と完全同一)。
- git blob SHA-1 gate (fetch-back 通知 SHA vs 再計算): **11/11 一致**。
- ピン済みコピー 5 件 (branches_110.txt 9c024e34…・mod3_obstruction.js 05f02460…・
  supplement.js b23d9da5…・run ログ 1b4b6c24…/92845344…) は元キットの git blob と
  同一 SHA=バイト完全同一を git オブジェクトレベルで確認。
- 出版直前の main HEAD は 1a41bc72 (04:48:58Z, 並走の 11426 reclaim claim・
  パス重複なし)。e2-branch-local-obstruction 再実行の並走出版なし。

## 開示

- check.py / build.py 未実行 (repo checkout なし・sandbox 実行・慣例開示)。
- mount 到達不可 (scheduled task 実行)。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 11×11 空盤は UNKNOWN のまま。
- 同一セッションで e13 (e81466d4) の第二ホスト再実行も実施し完全一致したが、
  出版の窓で並走の同一内容キット (1f986166, 0440z) を検知したため非重複プロトコルにより
  出版せず。e2-split-flip 再実行キットは本セッションで出版済み (f7d4679d + 14445b82)。
