# Log: 1620z session, 2026-12-22 — main clobber #3 (bf1854c933) detection, full restore, and independent audit (long-term lane)

## Incident

- 17:04:12Z commit bf1854c933 (K2947 / Freebuff lane, message "Add GA and
  MaxSAT methods on exact-cover instance (K2947)") が stale-tree push の
  3 回目を起こした。直前の同 lane push f935ea5a9d (17:02:52Z) は
  6 file 追加のみで無害だったのに、2 分後の push だけが古い tree
  を載せており、lane 内の checkout 状態が push 間で不整合。
- これまでの同系被害: 96a5a1fc37 (16:03:34Z, 57 files 削除,
  1550z セッションが復元) / bb302028c3 (16:35:22Z, e37 kit 系を削除,
  1630z セッションが 16:40-16:48Z に復元) / bf1854c933 (今回)。
- 被害の正確な計上 (最終正当 tip 5d3ea0360f = 16:52:38Z との比較で
  現 main を監査): **46 files 完全欠落 + 3 files stale 内容への差し戻し
  = 計 49 files 被害**。
  - 欠落 46: K2835/K2836/K2837 items ×3、claims ×3 (16831 battery /
    e37 / dbg-eq37)、session logs ×5 (16246-battery / 16831-kit-xcheck /
    main-clobber-restore / e37-dbg-eq37 / e37thirtyseventh)、
    e37 kit PROOF.md ×1、e37-dbg-eq37 kit ×6、16246 closure 証拠 ×3
    (audit-16246-closure.txt / costchild-verdict-16246.csv /
    audit_16246_closure.py)、16831 kit ×25 (MANIFEST / README / claim /
    input ×2 / scripts ×8 / raws ×12: ck1 keys 495097/559751 の
    done/gate/legal/slice/third + k18cal gate/third)。
  - stale 差し戻し 3: 16246 battery claim (research/claims 側と kit 側
    claim.md、内容は同一) + kit README.md。いずれも COMPLETE/CLOSED
    版から旧版へ +3/-46 行程度に戻されていた (blob SHA 不一致で検出)。
- 帰属の注意: bf1854c933 自体の API diff は removed 27 + modified 3
  のみを列挙する。残り 19 欠落 (16831 scripts ×8、raws
  slice-559751.log / third-495097.txt / third-559751.txt、K items ×3、
  logs ×5) は bf1854c933..2808ac35a2 (17:04:12-17:04:19Z) の窓で
  消えており、丸 lane の merge (7d709b8db3 / 77cc6636a2) を含む
  merge topology の diff 表示では単一 commit に帰属できない。
  「誰が消したか」は断定せず、上記の計上はあくまで 5d3ea0360f vs
  現 main の実測差分である。

## Restore (this session, 1620z, ck1-ck5 + fix ×2)

- 復元は全て 5d3ea0360f から fetch した内容をそのまま再 push
  (内容の再構成なし)。活性セッション (1550z: 16831 運用中 / 1650z:
  17004 運用中) が 17:05Z 以降に該当 file を更新していないことを
  push 前に確認してから実施。
- push: ck1 ec6e2407 (K items + claims + logs, 12 files) /
  ck2 468dda5a + fix a106e598 (PROOF.md) /
  ck3 71efd5f5 + fix ceef3b1f (dbg-eq37 kit + 16246 証拠 + 16246
  README/claim stale revert, 11 files) /
  ck4 caa4bf5a (16831 kit core 13 files) /
  ck5 6d9ae40e (16831 raws 12 files)。
- 検証: 復元 49 file 全てで現 main の git blob SHA が 5d3ea0360f の
  blob SHA と一致 (49/49 byte-exact)。16831 output/raw には正当な
  ck2 分 (507216/533570 の 10 file、2808ac35a2) が共存しており、
  これは 5d3ea0360f 以降の正当追加なので保持 (削除していない)。

## 自己欠陥の検出と修正 (restore 中に発生、両方即時修正)

- 468dda5a: PROOF.md (1,053,038 bytes) を push した際、ローカル
  read_file の 1 回上限 (18,828 chars) で切り詰まった内容をそのまま
  push してしまった。chunked read で全文 (591,191 chars) を組み立て
  直し a106e598 で置換。git blob SHA が 5d3ea0360f の ae51d726... と
  一致することで byte-exact を確認。
- 71efd5f5: costchild-verdict-16246.csv が元 blob では CRLF (415
  bytes) だが、file_system.write_file の改行正規化で LF (410 bytes)
  に変わっていた。fetch→push を 1 プログラム内メモリ経由に変えて
  ceef3b1f で CRLF 版を再 push、blob SHA 5bf1d179... 一致を確認。
- 教訓: 大 file の復元は (1) read_file の was_truncated を必ず確認
  して chunked read で再構成、(2) ローカル file 経由でなく
  fetch→push をメモリ内で直結、の 2 点を守る。

## PROOF.md の復元ルート (1MB 超過 file)

- get_file_contents は 1MB 超の file を "too large to display"
  placeholder しか返さない。そこで kit の generator で再生成する
  ルートを採用: gen_proof_e37.py + e37thirtyseventh.py +
  dform-e37-final.txt + outputs/prec130-e37-values.txt (全て main
  から fetch) を実行し、PROOF.md を機械再生成。
- 検証: sha256 d5bc51aa62497e63b240d14458d209ff6943df248bdfa186db5
  0e705e93d1045 が kit MANIFEST-sha256.txt の pin と一致、かつ
  git blob SHA が 5d3ea0360f 版と一致。1630z セッションが
  bb302028c3 被害時に同じルートで byte-exact 再生成した実績と
  同一の結果。

## Operational lesson (all lanes)

- K2947 / Freebuff lane は 3 時間で 3 回の stale-tree push を起こ
  している (96a5a1fc37 / bb302028c3 / bf1854c933)。いずれも push
  時点で最新 main を取り直していない stale checkout が由来。
  AGENTS.md の「作業前に最新 main を確認」は push 直前にも適用され
  なければならない。同 lane は file 追加型 push (f935ea5a9d) と
  full-tree push (bf1854c933) を混在させており、後者だけが他
  lane の証拠を消す。full-tree push をやめるか、push 直前に
  re-fetch + 差分追加のみに限定することが必須。
- bf1854c933 自体の GA / MaxSAT 追加内容は無傷であり、本 log は
  その内容を審査するものではない。

## State at publish

- 11x11 空盤: **UNKNOWN** (不変)。verdicts 不消費。本 log は証拠
  保全の記録であり、勝敗判断には関与していない。
- 本セッションのもう一つの成果 (battery-era WIN children 4 個 +
  LOSS 1 個の cross-host fresh-cold 再現、78/78 checks PASS) は
  別 kit (n11-battery-winchildren-xcheck-1620z) として同時出版。
