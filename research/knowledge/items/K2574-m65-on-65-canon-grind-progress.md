---
id: K2574
title: "m=65-on-65 canon grind tier-1 (e<=1e8) 完走: 69,329軌道すべて閉鎖集合の正準列挙が完了し sumClosedMultSum=139,130,599・cyclic=0。0830zセッションが環境リセットで喪失したgrind記録の完全再現に加え、tier-2 (1e8<e<=1e9) 先頭706/1,212軌道まで前進（snapshot合計 sumClosed=302,259,989・sumClosedMultSum=313,248,005・cyclic=0・doneRows=70,035=plan先頭行とsort一致で機械検証）。compact表+doneRows+rebuild_done.jsによる公刊resume証書を確立し、以降のセッションはtier-1を再計算せず再開可能（再構築doneファイルでcanon-run65がattempted=0で全件skip・集計完全一致を確認済み）"
kind: computation
status: computed
topics:
- symmetry-reduction
- curve-size-census
- counting-bound
- implementation
- verification
aliases:
- canon grind tier-1 complete: all 69,329 orbits with e<=1e8 processed by runCaseCanon (D4 pin-stabilizer canonical enumeration, kit circle-65-canon-enum-0830z), sumClosed=134,555,728 / sumClosedMultSum=139,130,599 / cyclic=0 / leaves=12,671,757,980 / nodes=41,636,325,430; byK k2=36,153 k3=21,241 k4=11,935; byH h1=67,828 h2=1,461 h4=35 h8=5; nonzero-closed orbits 35,528
- exact reproduction of the 0830z lost local grind (its log recorded 69,329 orbits / closedMultSum 139,130,599 / cyclic 0): engine rebuilt from published blobs (grind65_precompute.js e697ced8... + canon_section.js dbfad7a8...), canon65.js sha256 451556e1... matches, validate66on65 1009/1009 (sumClosedMultSum 10,994,600), census65on65 sha256 8df102ba... matches K2564, canon-plan65 71,571 orbits / sumRepE 2,109,423,046,364,023 matches K2565
- tier-2 partial: first 706 of 1,212 orbits with 1e8<e<=1e9 done at publication time (frontier rep 275,361, e=357,619,796); snapshot totals sumClosed=302,259,989 / sumClosedMultSum=313,248,005 / cyclic=0 over doneRows=70,035; done set verified to be exactly the first 70,035 plan rows (sorted rep sets cmp-identical)
- published resume certificate: compact table ({i,c,m,l} for closed>0 orbits only, 36,234 rows, 4 parts) + doneRows + scripts/rebuild_done.js reconstruct a working done-file; verified by rebuilding and running canon-run65 with emax 1e8: attempted=0 (all skipped), totalClosed/totalClosedMultSum equal to published tier-1 values
- determinism spot check: 3 reps (280502 / 280503 / 196198) re-run independently, all record fields byte-identical
- environment fact: nohup background processes do not survive across bash tool calls in this execution environment (killed within minutes, 7 records then stopped); foreground 240-275s windows are the reliable grind pattern
- erratum (0830z kit README): built canon65.js is 113,635 bytes, not 113,420; the sha256 451556e1... is authoritative and matches
relations:
- type: extends
  target: K2571
  note: K2571の道具群（canon-plan65/run65/slice65）によるgrind本番の最初の完走tier。0830zが「次回以降の窓で実行する」とした残作業（census再生成、plan再構築、tier grind）の実行
- type: related
  target: K2564
  note: grindの入力ワークロードはK2564の全565,278割当センサス（census65on65-full.jsonl sha256 8df102ba...を再生成して使用）
- type: related
  target: K2565
  note: 軌道分解（71,571軌道・e不変性）はK2565の結果をcanon-plan65で再現（sumRepE 2,109,423,046,364,023一致）
- type: related
  target: K2562
  note: 同じ65盤閉包キャンペーン系列。K2562はm=66-on-65直接閉包（maxCircle(65)<=65）、本項はm=65-on-65 grind（maxCircle(65)<=64への進行中基盤）
artifacts:
- path: research/experiments/circle-65-canon-grind-0930z-20261217/README.md
  role: experiment
  note: kit README（ビルド手順・検証・集計・resume手順・開示）
- path: research/experiments/circle-65-canon-grind-0930z-20261217/output/run65-snapshot-summary.json
  role: output
  note: 出版時点snapshotの集計権威（tier-1/tier-2部分/全体・frontier・resume手順）
- path: research/experiments/circle-65-canon-grind-0930z-20261217/output/grindcompact-part-00
  role: output
  note: compact表part 0/4（closed>0軌道のみ {i,c,m,l}）
- path: research/experiments/circle-65-canon-grind-0930z-20261217/output/grindcompact-part-01
  role: output
  note: compact表part 1/4
- path: research/experiments/circle-65-canon-grind-0930z-20261217/output/grindcompact-part-02
  role: output
  note: compact表part 2/4
- path: research/experiments/circle-65-canon-grind-0930z-20261217/output/grindcompact-part-03
  role: output
  note: compact表part 3/4
- path: research/experiments/circle-65-canon-grind-0930z-20261217/scripts/rebuild_done.js
  role: code
  note: compact表+doneRowsからcanon-run65のresume用doneファイルを再構成するスクリプト
- path: research/experiments/circle-65-canon-grind-0930z-20261217/output/validate66on65.json
  role: output
  note: エンジン再構築の回帰検証出力（1009/1009）
- path: research/experiments/circle-65-canon-grind-0930z-20261217/output/rebuild-test.json
  role: output
  note: resume再構築テスト出力（donerows=70,035でskip+継続動作）
- path: research/experiments/circle-65-canon-grind-0930z-20261217/output/determinism-spot.md
  role: output
  note: 決定性スポットチェック3/3
---

# m=65-on-65 canon grind: tier-1 完走と公刊resume証書

## 命題と対象範囲

m=65-on-65 grind（65盤に65点の格子円不存在確認、maxCircle(65)<=64 証明基盤）について、
K2565のD4軌道分解（71,571軌道）とK2571の正準列挙実装を用い、XR2計数eが小さい順に
軌道代表の閉鎖集合全列挙（closedMultSum・cyclic）を進行させる。

本項の確定範囲:

- tier-1 (e<=1e8): 全69,329軌道完了。sumClosed=134,555,728・sumClosedMultSum=139,130,599・cyclic=0。
- tier-2 (1e8<e<=1e9): 先頭706/1,212軌道完了（2026-12-17 0930zセッション出版時点）。
  frontier rep 275,361 (e=357,619,796)。
- tier-3 (1e9<e<=1e12) 984軌道・whale (e>1e12) 46軌道は未処理。

done集合はplan先頭行の連続prefixであることを機械検証している
（snapshot 70,035 record の rep 集合と plan 先頭 70,035 行の rep 集合が sort後 cmp で完全一致）。

## 現在の根拠

- エンジンは公刊blobから再構築し sha256 451556e1... が0830z kit記載値と一致。
  回帰 canno-validate66on65 1009/1009・sumClosedMultSum 10,994,600 厳密一致。
- census65on65-full.jsonl 再生成 sha256 8df102ba... がK2564公刊値と一致。
  canon-plan65 再生成がK2565公刊値（71,571軌道・sumRepE 2,109,423,046,364,023）と一致。
- tier-1集計は0830zログの旧実績（69,329軌道・closedMultSum 139,130,599・cyclic 0）と完全一致
  （旧ローカル記録は喪失済みのため、数値一致が再現の証拠）。
- 決定性: 3 rep 独立再実行で record 全フィールド一致。
- resume証書: compact表（closed>0のみ36,234行）+ doneRows 70,035 + rebuild_done.js で
  doneファイルを再構築し、canon-run65 が done 全件をskip（attempted=0）し
  totalClosed/totalClosedMultSum が公刊値と完全一致することを確認済み。
  以降のセッションは公刊snapshotから再開でき、tier-1の約25分を再計算不要。

## 限界

- cyclic=0 は done 70,035軌道に限る。残1,536軌道（tier-2残506・tier-3 984・whale 46）は未処理で、
  これらにcyclic>0（実円循環）が存在する可能性は排除されていない。
- したがって maxCircle(65)<=64 は open のまま。本項は基盤の進捗記録であり勝敗の断定要素ではない。
- compact表の l（leaves）はclosed>0軌道のみの合計であり、done全体のsumLeavesとは一致しない。
  集計の権威は run65-snapshot-summary.json。
- 0830z kit READMEの「canon65.js 113,420 bytes」は誤り（正しく113,635 bytes）。
  sha256が権威で、本項のエンジン検証はsha256一致で行っている。

## 運用メモ

- 実行環境では nohup 起動のバックグラウンドプロセスは bash 呼び出しをまたいで生存しない
  （数分でkill・7 recordで停止を確認）。grindは foreground の240-275秒窓の反復が確実。
- tier-2の完了見積り: 残506軌道・sumE残約2.5e11・実測7.8e7 e/s で約55分（12窓）。
  tier-3はsumE 4.35e13で約9日相当（1コア換算）であり、構造的改善または長期積み上げが必要。
