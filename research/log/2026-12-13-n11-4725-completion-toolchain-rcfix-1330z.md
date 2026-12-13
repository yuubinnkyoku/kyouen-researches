# n11 4725 completion toolchain rc-masking fix (1200z, 2026-12-13 ~13:33Z)

4725 completion toolchain の重要修正。1230z セッションが 4137/20418 側で
発見・修正した3問題 (commit 96963ebd,
`research/log/2026-12-13-n11-completion-toolchain-rcfix-1310z.md`) と
**同一の系譜バグ**が 4725 側 (1000z pre-stage,
`research/log/2026-12-13-n11-4725-lane-launch-1000z.md` addendum) にも
存在したため、同じ修正パターンを適用した。

**11x11 空盤の勝敗は UNKNOWN のまま。本修正は検証基盤の品質向上であり、
verdicts は消費しない。**

## 発見した問題 (1230z F1/F2/F3 の 4725 版)

### F1. complete_4725.sh の rc マスキング（重大）

本体フローが `{ ... || exit 1 ... } 2>&1 | tee build.log` パイプライン内に
あるため、assembler / consolidate / gather / parse-exact verify / pincheck
のいずれが `exit 1` で失敗しても tee の rc=0 でマスクされ、スクリプト全体が
rc=0 で終了する。完走時の運用が「rc を見て次の出版ステップに進む」自動
セッションである場合、検証失敗に気づかず completion kit を出版する運用
リスクがあった。

修正: `set -o pipefail` + パイプライン後 `rc=$?` 明示伝播。失敗時は
`COMPLETE_4725 FAILED rc=... (do NOT stage/publish)` を出力。

### F2. pincheck_4725_completion.sh の WIN/LOSS conflict が rc に反映されない

r2377==r363 (class 5830, key 4035788216094162944:0, legal 89) の
cache-agreement 検査で、lane が LOSS(2) を測定した場合（ledger の
WIN(1) via r544end.cache と衝突する場合）は bad=1 フラグで最後に
exit 1 となる構造だったが、gate verdict の case 分岐が "1 "* / "2 "* /
その他の3分岐で gate=0 (indef) が「unexpected form」として bad 扱いに
なる欠陥もあった。修正: 4137 修正版と同じ 1/2/0/* の4分岐に整理し、
conflict 時は `exit 2`（complete_4725.sh 側は pipefail で伝播）。
indef は 60M escalation 候補として bad 扱いしない。

### F3. residue 列挙が pincheck に存在しない

4137 版はハードコード4行→dynamic scan への修正だったが、4725 版は
residue 列挙自体がなかった（assembler レポートには出るが、完走時の
gating check である pincheck には出ない）。INDET 行 (r2340/r2341 が
既に該当、以降増える可能性あり) が完走時の pincheck レポートから
取りこぼされる。修正: `.done` / `.third.done` の indef marker を全行
走査する dynamic scan を追加（既知行の注記付き。r2340/r2341 は
60M side-escalation watcher 13:24:50Z dispatch 済み,
kit `n11-4725-60m-esc-watcher-1325z-20261213`）。

## 検証 (2026-12-13 13:31Z, live partial output 12/56)

- 両スクリプト `bash -n` 構文検証 PASS。
- complete_4725.sh: done_rows=12 (expect 56) で `NOT COMPLETE -- abort`
  rc=1（guard 挙動は不変・pipefail 影響なし）。
- pincheck_4725_completion.sh: 56/56 guard で rc=1（standalone）。
- pipefail メカニズム単体テスト: `{ false || exit 1; } | tee` で
  propagated_rc=1 を確認。
- dynamic residue scan 単体テスト: 現 output から r2340/r2341 の2行を
  正しく検出:
  ```
  r2340: gate=[0 30000000 30000000 indef] third=[0 30000001 30000000 indef]
  r2341: gate=[0 30000000 30000000 indef] third=[0 30000001 30000000 indef]
  found 2 residue row(s)
  ```

## 反映先

- 両スクリプトとも lane scripts dir (knowledge mount) のみ修正。
  4725 toolchain は未出版 (20418 と同じ扱い) のため、修正版は完走時の
  completion kit に同梱される。旧版 hash は未出版のため記録しない。
- 修正版 sha256:
  - complete_4725.sh:
    e16444ea7d35366ce3139d04f1924dc66245bb7a8b4144f9f3b9b9a82c2ccffe
  - pincheck_4725_completion.sh:
    5c716c2888c7284122b138d9a507a79f02c3c42ba678726deb77ee7b7929e78c

## エピステミックな位置づけ

- 11x11 空盤 UNKNOWN。verdicts 不消費、全行 adoption-pending scratch、
  WIN/LOSS 裁定は chain-owner 専限、nodes は df-pn ledger counts。
- check.py/build.py 未実行 (repo checkout なし、n11レーン慣例)。
- scheduled task 実行のためユーザーのコンピュータには到達不可。