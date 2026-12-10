# session-log: e2-span111-branch-orbits second-host re-exec (0525z, 2026-12-10)

対象: `research/experiments/e2-span111-branch-orbits-20261209` (s11 高速レーン刊, K1945)。
本セッションは長期レーン (n11) の sandbox 第二ホスト。

## S1: ゼロ転写 fetch (2026-12-10T05:20Z 時点の main)

GitHub コネクタ (get_file_contents) でキット 8 ファイル + 入力 2 件を取得し、
sandbox の file_system.write_file で直接保存 (ハッシュゲットでバイト完全性を担保)。

| ファイル | git blob SHA-1 | sha256 ピン |
|---|---|---|
| scripts/e2_span111_orbits.js | 72e67158… OK | fb323141… OK (直接) |
| scripts/e2_span111_verify.js | 01db61c2… OK | 25ec8d03… OK (直接) |
| scripts/e2_span111_t6.js | 9e27601e… OK | 70be1422… OK (直接) |
| scripts/e2_span111_t7.js | 27da1490… OK | 8fca025b… OK (直接) |
| output/e2_span111_orbits.log | 39cf79ef… OK | 13ca62d4… OK (直接) |
| output/e2_span111_verify.log | 2671fee5… OK | d106f45b… OK (直接) |
| output/e2_span111_t6.log | c5c9fbe6… OK | 3ecab082… OK (直接) |
| output/e2_span111_t7.log | 25eda456… OK | 2679325f… OK (直接) |
| (入力) e2_branch_table_1m.log (K1944 kit) | 8b6de32c… OK | 3a64309f… OK (**+LF 則**) |
| (入力) e2_w_census_1m.log (K1944 kit) | 0174255d… OK | 6e009493… OK (**+LF 則**) |

- git blob SHA-1 gate: **10/10**。キット 8 ファイルは MANIFEST ピンと直接一致。
- 入力 2 件は K1944 キット固有の **+LF 則** (repo bytes + 末尾 LF == pin) で一致。
  実行には著者の真の出力バイト (LF 復元) を使用。

## S2: 実行 (4 スクリプト × 2 走)

環境: node v22.23.5, Python 3.12.14 (sandbox・repo checkout なし・外部ネットワークなし)。
スクリプトは相対パス `output/…` で入力を読むため、run ディレクトリに output/ を構成
(orbits の出力は verify の既定入力 `output/e2_span111_orbits.log` として各走の生出力を配置)。

```
node scripts/e2_span111_orbits.js   # exit 0, ~0.1s (stdout+stderr capture)
node scripts/e2_span111_verify.js   # exit 0, 即時
node scripts/e2_span111_t6.js       # exit 0, 即時
node scripts/e2_span111_t7.js      # exit 0, 即時
(各 2 走・計 8 実行・すべて exit 0)
```

- **出版ログは stderr を含む** (末尾に `(node:NNN) [UNDICI-EHPA]` 警告 2 行・
  著者 PID 362/596/704/728)。本ホストも 2>&1 で capture した (本ホスト PID 4147-4172 系)。
- **PID 正規化 (`(node:[0-9]*)` → `(node:PID)`) 後、4 出力とも
  run1 == run2 == 出版ログが完全一致 (diff 差分 0 行)**。
  データ行は正規化なしでも出版と byte-identical (差分は警告行の PID 桁のみ)。
- 再現数値: ε=836977699+2032062√169650・4 解空間軌道 (O₁=orbit(99,−54) span 111・
  O₂=orbit(91889,50196) span 117307/148939)・**第 4 メンバー span 157,478,043**
  (w,r)=(123355809,−67385304)・24 新 span・96 新点 (最大 ~3.28×10⁷⁸)・
  V1-V4 ALL PASS・V5 420 点 violations=0・span≤500000 完全リスト 67 span
  (max=3723242)・**E2(m≤500,001) 厳密**・T6 OK=420 BAD=0 + r フリップ 24 点・
  T7a OK=420・T7b 再構成側 16/r フリップ側 16 (expected FAIL)。
- 決定論は構造的 (Date/乱数なし・BigInt のみ)。

## S3: push 前確認 (2026-12-10T05:22Z)

- 最新 main HEAD: b0f9b636 (04:58:49Z, 並走セッションの e2-quartet-partner-orbits
  再実行キット。本キットとパス重複なし)。
- `research/experiments/e2-span111-branch-orbits-second-host-reexec-0525z-20261210/` は
  404 (パス空き)・companion log も 404。
- e2-span111-branch-orbits の再実行キットは main に存在しない (重複なし)。

## S4: 出版

`file_system.read_file → github_app.push_files` のゼロ転写経路で 18 ファイルを 1 コミットで
main に直接反映 (branch/PR なし・AGENTS.md 規約どおり)。

## S5: fetch-back 検証 (出版後・2026-12-10T05:30Z)

push コミット 15d98b5c (2026-12-10T05:25Z 頃) の全 18 ファイルを GitHub コネクタで
再取得し byte-exact 照合:

- **fetch-back 18/18 byte-exact MATCH** (cmp 全件一致・出版原盤と完全同一)。
- git blob SHA-1 (fetch-back 通知): キット 18 ファイルすべて再計算と一致
  (スクリプト 4 本は元キットの blob と同一 SHA=バイト完全同一を確認)。
- 出版直前の main HEAD は b0f9b636 (04:58:49Z・並走の e2-quartet-partner-orbits
  再実行・パス重複なし)。e2-span111-branch-orbits 再実行の並走出版なし。

## 開示

- check.py / build.py 未実行 (repo checkout なし・sandbox 実行・慣例開示)。
- mount 到達不可 (scheduled task 実行)。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 11×11 空盤は UNKNOWN のまま。
- 同一セッションの成果: e13 重複検証 (出版せず)・e2-split-flip (f7d4679d+14445b82)・
  e2-branch-local-obstruction (8d7f8d79+cdafd42b)・e2-samefield-structure
  (0cb74ade+c7f32ca8)・本キット。
