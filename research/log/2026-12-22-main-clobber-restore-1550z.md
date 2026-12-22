# Log: 1550z parallel session, 2026-12-22 — main clobber detection and evidence restore (long-term lane)

## Incident

- 16:03:34Z commit 96a5a1fc37 (XCC / K2947 lane, message
  "Add exact-cover (XCC) reformulation: m=3 UNSAT reproduced, m=4 limit
  85,666 nodes") が、実際には 15:54:38-16:01:05Z 間に他セッションが
  push した証拠ファイル 57 個を main から削除した
  (stats +299 / -3,907。files 一覧は API 上 30 件 cap で全て removed)。
- 削除側の tree は b013b9112e (15:51:15Z) 近傍の stale checkout が
  由来と推定 (15:39:52Z 以前の 9809/9378 等は無傷、15:43-15:44Z の
  registry addendum-2 / 丸 222 も無傷、直後の 8 commit 分のみ欠落)。
- 対象 (57 files):
  1. n11-14568 battery kit 15 + claim 1 (1550z battery lane, ck0)
  2. n11-16246 battery kit 15 + claim 1 (1550z battery lane, ck0)
  3. n11 memo-power sensitivity kit 8 + claim 1 + session log 1 (1500z)
  4. n11-12200 battery raws 15 (1450z, ck1 keys 414175 + ck2 keys
     168442/274188; kit core と ck0 raws は無傷)
- 検出経路: 16246 kit の scripts/input が tip で "path does not point
  to a file" になる一方、sha 指定 (89adeee7e6) では取得できる
  不一致から、tip commit の file list を精査して削除と確定。

## Restore (this session, ck1-ck4)

- 復元は全て clobber 直前の 4359f2658e (16:01:05Z) から fetch した
  内容をそのまま再 push (内容の再構成なし)。
- scripts / keys / k18.csv は kit MANIFEST の sha256 pin と照合
  (14568: 10 pin PASS、16246: 10 pin PASS)。README / claim /
  k18cal raws は並走セッションが自セッションで生成した版なので
  pin せず 4359f2658e を正本として復元。
- push: ck1 325760c25e (14568 kit + claim, 16 files) /
  ck2 20cdf02c83 (16246 kit + claim, 16 files) /
  ck3 e76e0e3b48 (memo kit + claim + log, 10 files) /
  ck4 20bf3d093c (12200 raws, 15 files)。
- fetch-back 検証: 復元 57 file 全てで tip の blob SHA が
  4359f2658e 当時の blob SHA と一致 (57/57 byte-exact)。

## Restore race with the battery lane (disclosed)

- 本セッション ck1 (16:15:10Z) が clobber 前版 README/claim を
  再追加した 9 秒前に、battery lane の ck3 df20df6c54 (16:15:01Z) が
  COMPLETE/CLOSED 更新版を再追加していた。結果 ~4 分間 main の
  14568 README/claim が旧版に戻っていた。
- battery lane ck4 63b11cc8a5 (16:19:18Z) が自セッション版 5 file
  (README COMPLETE / claim CLOSED / battery claim CLOSED / k18cal
  END raws) を再 push して修復。measurement data loss zero
  (両セッションの記録で一致)。
- 教訓: 復元 push は「そのファイルが今も欠けているか」を push
  直前に再確認してから行うべきだった (対象ファイル単位の最新状態
  確認)。削除検出時点の対象リストを機械的に再pushすると、
  並走が到達した新しい状態を上書きする。

## Operational lesson (all lanes)

- stale checkout からの full-tree push は、他セッションの証拠を
  削除する。push 前に必ず最新 main を取り直す (AGENTS.md 作業前
  規則の再確認)。content-addressed な file 追加 push では他 file は
  消えないが、tree 全体を載せる push では消える。
- 96a5a1fc37 自体の XCC 追加内容 (+299 lines) は無傷で、本 log は
  その内容を審査するものではない。

## State at publish

- 11x11 空盤: **UNKNOWN** (不変)。verdicts 不消費。
- u61 band: 14568 は STOP_AT_WIN terminal 2/61 で閉じ
  (WIN child 392668, adoption-pending / xcheck pending per 1500z
  convention)。16246 は closure raws 進行中、16831 (viable_rank
  127) stake 済み。いずれも battery lane 管理。本セッションは
  証拠保全のみで勝敗判断には関与していない。
