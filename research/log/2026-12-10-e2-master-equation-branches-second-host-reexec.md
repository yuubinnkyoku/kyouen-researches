# 2026-12-10 e2-master-equation-branches second-host re-exec (0428z)

対象: `research/experiments/e2-master-equation-branches-20261209/`（K1944, commit 79ba75b5）。
e2 チェーン全体の根（master equation + Pell branch classification）であり、下流の
e2-wcensus-span16m re-exec（0410z）と対になる、チェーン根の第二ホスト再実行。

キット: `research/experiments/e2-master-equation-branches-second-host-reexec-0428z-20261210/`
（run1/run2 × 6 outputs + verify 2 本 + README + session-log + MANIFEST、16 ファイル）。

## 実施内容

- main @71bcc91b から script 6 本・published output 6 本を取得し git blob で照合（12/12 OK）。
- 6 段階パイプライン（census_big2 60000 → master_verify（/tmp/census60.log 経由）→
  w_census 1m → branch_table → sporadic_scan x/y、roots 37 本は published ヘッダから復元）
  を新規ホスト（Vibe sandbox, node v22.23.5）で 2 回実行。census 約 120 秒/回。
- セッション途中でリモート環境がリセットされる障害が発生。ステージングは blob 照合済み
  取得成果物から再構築し、2 run ともリセット後に実行（リセット前の部分実行は破棄）。

## 結果

- タイミング行なしの 3 出力（e2_master_verify.log / e2_w_census_1m.log /
  e2_branch_table_1m.log）: run1 == run2 == published+LF がバイト完全一致し、
  生 sha256 が元キットの MANIFEST pin（c3ee11cf / 6e009493 / 3a64309f）と完全一致。
  第二ホストが作者の pin した「真の出力バイト」を正確に再現したことを意味する
  （チェーン根として最も強い形の独立検証）。
- タイミング行ありの 3 出力（census 60000 / sporadic x / sporadic y）:
  タイミングトークン正規化（`[0-9]+\.[0-9]s` → `Ts`）で run1 == run2 == published+LF
  が完全一致。生差分は壁時計トークンのみ（2 行 / 38 個 / 38 個）。
- 意味内容の再現: 208 census 点、106 (w,r) class、T1-T5 全 PASS（involution・master disc・
  MN 分解・companion closure・branch-C Pell-9 chain S1/S2×5 step）、420 w-census 点 /
  1,333,608 divisor-square test、212 branch class、sporadic 37 root 両方向 0 NEW。

## 構造的発見: 元キット MANIFEST の「+LF 則」

元キット（79ba75b5）の MANIFEST pin は repo バイトの sha256 と一致しない。全 12 ファイルで

```
MANIFEST pin = sha256( repo bytes + 末尾 LF 1 個 )
```

が成立（script 6 + output 6、12/12）。すなわち repo 上のファイルは script が実際に出力する
末尾改行を欠いており、MANIFEST pin は push 前の真の出力バイトを記録している。
本再実行が 3 出力で pin と完全一致したことで、この則は「push パイプラインのアーティファクト
（末尾 1 改行の欠落）であって内容破損ではない」と確定した。監査者は元キットの pin 照合時に
取得バイトへ LF を 1 個付加して hash すればよい（verify/staging-pins.txt 参照）。
同一作者セッション由来の他キットにも同則が当てはまる可能性がある。

## 状況と規律

- 11×11 空盤は UNKNOWN のまま。verdict は消費しておらず、WIN/LOSS 判定は chain owner のみ。
- check.py / build.py は未実行（repo checkout なし、GitHub API のみでの作業、例により開示）。
- ユーザーPC（mount）には今セッションは到達不能（scheduled task）。
- push 前に最新 main を再取得（HEAD 71bcc91b → e81466d4、並走セッションの e13 キットで
  無関係パス）。e2-master re-exec の競合キットは存在せず、非重複プロトコル上問題なし。
