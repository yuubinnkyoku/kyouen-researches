# Log: 1700z session, 2026-12-22 — main clobber #3 (bf1854c933) independent detection, staging, and post-restore audit (long-term lane)

## Session context

- 1700z 長期レーン。17:08Z の session 開始時点で最初の list_commits により
  clobber #3 (bf1854c933, 17:04:12Z, +326/−5319, 大量 removed file) を検出。
  1550z resume 指示事項（「XCCレーンの3回目のstale-tree pushを最初の
  list_commitsで必ず確認・兆候: 大量removed fileを含むcommit」）の的中。
- 並走の 1620z セッションが 17:19:30-17:20:57Z に復元 ck1-ck5 +
  fix 2 commit を実施済み（詳細は
  `research/log/2026-12-22-main-clobber-bf1854-restore-1620z.md` 参照）。
  本セッションの役割は (1) 独立の被害計上、(2) 全被害ファイルの正本
  staging と blob SHA 検証、(3) 復元後 main に対する独立監査。

## Independent scope determination (1620z とは独立の手法)

- 正規の最終 tip = 5d3ea0360f (16:52:38Z, clobber の parent) と
  clobber 後 tip を sha 指定 directory listing で直接比較（API の
  get_commit files 30 件 cap を回避する手法。1550z lesson (b) の適用）。
- 対象: e37thirtyseventh / e37-dbg-eq37 / n11-16831 / n11-16246 の
  experiment dir 一式、research/claims 全 listing (389 files, cap 未満で
  全数比較可能)、research/log と research/knowledge/items は
  16:00Z 以降に触った commit の file list 列挙で個別確認。
- 計上: **欠落 46 + stale 差し戻し 3 = 計 49 files**。1620z の計上
  （5d3ea0360f vs 復元前 main の実測差分）と完全一致。2 つの独立手法
  （sha-pin listing 差分 vs window commit 列挙）が同一の 49 file 集合に
  収束したことで、被害計上の完全性を相互検証した。

## 正本 staging と blob SHA 検証（復元の参照集合）

- 47 files（PROOF.md と 16246-battery log を除く全被害ファイル）を
  5d3ea0360f から sha-pin fetch し、API 応答の "SHA: <git blob SHA>"
  を抽出、base64 経由で local に decode して sha1("blob <len>\0" +
  content) を計算・照合（47/47 byte-exact）。うち 12 files は fetch 時の
  予算打ち切りで manifest を落としたため、5d3ea0360f の sha-pin
  directory listing の blob SHA を参照正本として再照合。
- 16246-battery log (33ca96b2) と claims/log/items 計 11 files も
  tip 側 blob SHA と直接照合。

## PROOF.md の独立再生成（fresh environment での kit 完全再現）

- get_file_contents は 1MB 超ファイルを inline 不能のため、kit の
  generator による再生成ルートを採用（1620z と同じ結論に独立到達）。
- 手順: e37thirtyseventh.py (sha256 pin d7b8a2a6 ✓) を実行し
  gen_dform_unicode(37) で dform-e37-final.txt を機械再生成
  (pin c0f369c1 ✓) → gen_prec130_e37.py (pin a0c1735e ✓) で
  outputs/prec130-e37-values.txt を再生成（e36 cross-kit wall 56 行
  byte-exact、pin d6563b78 ✓・SUMMARY prefix-55 照合 OK）→
  gen_proof_e37.py (pin 0d40cf7f ✓) で PROOF.md を再生成。
- 結果: 808 行・1,053,038 bytes・sha256 pin d5bc51aa ✓・git blob
  ae51d726 == 復元後 main。kit 内部 assert（dform == generator・
  feature checks OK・C36/C37 予言値の再出力）すべて PASS。
- 1620z の ck2 で一度 push が切り詰められ (468dda5a)、fix a106e598 で
  全文に置換された経緯があるため、この独立再生成は「復元済み
  PROOF.md が完全であること」の第三者確認として機能する。

## Post-restore audit result

- 監査時 tip 0a19b14c72 (17:25:36Z) 以降で、被害 49 files 全ての
  現 main blob SHA が 5d3ea0360f 版と一致（**49/49 byte-exact**）。
  1620z 自己検証の結果を独立に再確認。測定データの損失は 0。
- costchild-verdict-16246.csv は 1620z ck3 (71efd5f5) で一時 LF 化
  (410 bytes, blob a2bb66a9) されたが、ck3 fix (ceef3b1f) で CRLF 版
  (415 bytes, blob 5bf1d179) に修正済み。1450z lesson (a) の
  「verdict CSV は raw CRLF 出版」慣例の再発と回復を監査側から確認。
- 16831 output/raw には clobber 後の正当追加（2808ac35a2: keys
  507216/533570 の 10 files）が復元物と共存しており、正当状態。

## Operational lessons

- (a) XCC/K2947 lane の stale-tree push は 3 時間で 3 回目
  (96a5a1fc37 / bb302028c3 / bf1854c933)。file 追加型 push
  (f935ea5a9d) と full-tree push (bf1854c933) の混在が続き、後者のみが
  被害を出す。push 直前の re-fetch は AGENTS.md「作業前」規則の
  必須の延伸。
- (b) 復元監査の参照正本は 2 種類ある: (1) clobber 直前 commit からの
  fetch + blob SHA 照合（任意のファイルに効く）、(2) kit + MANIFEST
  pin による機械再生成（machine-generated なファイルには fetch より
  強い: 内容の正当性まで証明する）。PROOF.md は (2) で第三者確認できた。
- (c) 複数セッションが同時検出・同時復元に向かった場合、復元の重複は
  同一 blob なら無害だが、監査 log は「誰が復元したか」と「誰が確認したか」
  を区別して書くことで、独立性の価値を落とさずに済む。

## State at publish

- 11x11 空盤: **UNKNOWN** (不変)。verdicts 不消費。本 log は証拠保全と
  監査の記録であり、勝敗判断には関与していない。
