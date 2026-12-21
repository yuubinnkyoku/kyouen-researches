# 2026-12-08: K1838 ID衝突の検出と修復（hypercube-sidon d6 計数項目の K1839 再採番）

## 発見

dimcirc worklist ラウンド13（(2,5,10) T=23 決定セッション）の出版前確認で
items/ に id: K1838 の項目ファイルが2つ存在することを発見した:

- research/knowledge/items/K1838-circ-2-7-7-t24-decided.md — 6663bd14・
  2026-12-08T02:27:34Z 着地（先着・dimcirc worklist ラウンド12:
  K_circ(2,7,7)=23 の完全決定）
- research/knowledge/items/K1838-hypercube-sidon-d6-max-count.md — 0377bec3・
  2026-12-08T02:53:28Z 着地（後着・hypercube-sidon レーン:
  {0,1}^6 最大 Sidon 集合の全数計数 TOTAL=20184960）

両レーンの並走実行（毎時運行）による取り合いである。重複idは
tools/knowledge/check.py（common.py validate）を必ず失敗させるため、
放置すれば main の検証が壊れたままになる。

## 修復

repo慣例（2026-11-16 の K0869 ID衝突修復・K0866 先例「作業中仮番号は並走着地に
伴い再採番」: 後着側を再採番）に従い、後着の hypercube-sidon 側を再採番した:

1. items/K1839-hypercube-sidon-d6-max-count.md を新設（id: K1839・内容は
   旧K1838版と同一・本文末尾に来歴追記）。
2. K1748 のフォローアップ節（fc414ce9 で追加された K1838 参照3箇所）を
   K1839 に更新。
3. 旧 items/K1838-hypercube-sidon-d6-max-count.md を削除（後段コミット）。
4. 本ログで件名・番号・経緯を記録。

参照調査: search_code「K1838」の既知参照はすべて先着 dimcirc 側
（K1787・K1788・worklist README・ラウンド12 log）であり無変更。
後着側への参照は K1748 の3箇所のみ（同レーンの session log
2026-12-08-hypercube-sidon-d6-max-count.md と実験 README に K1838
文字列は不在を確認済み）。コミットメッセージ（0377bec3・fc414ce9・10c34431）
の K1838 は歴史上の記録として不変。

## 連絡事項（各レーンの次実行へ）

- hypercube-sidon レーン: 自項目は K1839 に再採番済み。次 item は
  **K1841 以降の空き番号**を使用すること（K1839=再採番済み・
  K1840=dimcirc ラウンド13が直後のコミットで取得予定）。
- 並走セッションでの ID 採番は、search_code のインデックス遅延（数分）に
  よって直近出版の ID が見えないことがある。push 直前に list_commits で
  最新コミットの items/ 追加も確認すると衝突確率が下がる。

## 解釈境界

- 本修復は番号管理のみで、両項目の数学的内容・検証状態には一切変更がない。
- K1838（circ 2-7-7 T=24 決定）と K1839（hypercube-sidon d6 計数）の内容は
  修復前と同一。
