# 2026-12-08 dimcirc worklist round13: T23_2510 決定 — K_circ(2,5,10) = 23・K1838 ID衝突修復

高速レーン実行 (round12 の直接継続)。主成果 2 件 (セル決定 + repo 整合性修復)。

## 経緯 (発見順)

1. 最新 main・worklist README・state を確認。前ラウンド完了済み
   (T24_277・K_circ(2,7,7)=23)。キュー首位は T28_279 (92 arrangements・
   実測 ~7-14 分/arrangement・1 core では完走複数セッション規模)。
   完走可能ターゲット集中の規則 (round12 確立) に従い、次位候補から
   (2,6,10) T=26 (分母 1,026・b=6 列 m=b+4・修正予想 26) を選定。
2. **(2,6,10) カタログ検証**: box_catalog.js で生成 (n=120・禁止 35,060・
   円 ≥4: 18,228・直線 ≥4: 112) し、catalog_check.py で全
   C(120,4)=8,214,570 サブセットを独立検査 → 双方向差分 0・sets_equal。
   cat_check_2_6_10.json として出版 (dimensional-circle output/)。
3. **(2,6,10) T=26 driver 実測**: v4 を起動したところ、arrangement 1
   (type 332222222222・c0=3,470 スライス設定) のペア検査が
   **約 17-20 分で未完** (2 起動で同一・prog line t=104s 到達後
   進行なし)。1,026 arrangements × ≥15 分 = **2 週間以上**の
   見込みとなり、高速レーンの対象外と判定して停止 (state は
   1 arrangement も完了せず保存なし・損失なし)。
   長期レーン行きとして README に実測を記録。
4. **(2,5,10) ターゲットの誤り発見**: 代替候補 (2,5,10) を調査中、
   README の目標「T=21 (分母 11,525)」が誤りであることを発見。
   B(2,5,9) ⊂ B(2,5,10) と K_circ(2,5,9)=22 [K1786] の埋め込みで
   T ≤ 22 は自明陽性 (22点安全集合がそのまま安全)。
   決定目標は **T=23** (0解なら K=22 で修正予想 m≥b+3 の最初の反例・
   解ありなら K=23)。count_arrangements.js で T=23 の分母を確定:
   kept_after_sw=690・total_patterns=1,380・type {3^3,2^7} 60 +
   {3^4,2^5,1} 630。arrangement_counts.json に T=23 行を追記。
5. **(2,5,10) カタログ検証**: 生成 (n=100・禁止 20,465・円 ≥4: 10,961・
   直線 ≥4: 94) + catalog_check.py 全 C(100,4)=3,921,225 サブセット →
   sets_equal。cat_check_2_5_10.json を出版。
6. **T23_2510 driver 実行・決定**: v4 を起動 (1 core・background・
   15s state・FLUSH_FILE)。arrangement 1 (type 3332222222・c0=1,550) の
   ペア検査約 9 分で **1,344 解**を発見 (02:57:04Z)。解の存在が
   結果であるため決定完了: **K_circ(2,5,10) = 23**
   (上界は予算定理 min(m+3b−2,6b)=23・下界は witness)。
   修正予想 (m≥b+3 等号) の b=5 3点目 (m=8,9,10)。
7. **witness 検証**: witnesses.jsonl の最初・700番目・最新の 3 witness を
   witness_check.py (catalog-free・Fraction) で検査 → いずれも
   23点・8,855 組・0 違反・safe。最初の witness を
   witness_2_5_10_23_decide.json として出版。
8. **K1838 ID衝突の発見と修復**: K item 採番前に list_commits を確認
   したところ、並走の hypercube-sidon レーンが 0377bec3
   (02:53:28Z) に **同番号 K1838** の item
   (K1838-hypercube-sidon-d6-max-count.md・{0,1}^6 最大 Sidon 集合
   全数計数) を出版していた。先着は本レーンの K1838-circ-2-7-7
   (6663bd14・02:27:34Z)。重複 id は tools/knowledge/check.py を
   必ず失敗させるため、repo 慣例 (2026-11-16 K0869 修復の
   「後着側を再採番」) に従い後着を **K1839** に再採番して修復
   (9ec0e893 + 8a9e8281): 旧ファイル削除・K1748 参照 3 箇所更新・
   修復ログ research/log/2026-12-08-k1838-id-collision-repair.md。
   内容は両項目とも無変更 (番号管理のみ)。
9. **出版 (round13)**: cat_check 2 件 + witness (61cd7464) →
   worklist README・arrangement_counts・T23_2510.decide.json
   (f5d22a03) → K1840 item・K1757 事後進展注記・本ログ。
   すべて push 後 fetch-back + blob sha 照合で検証。

## 実測データ (将来の見積り用)

- (2,6,10) T=26: arrangement 1 (type 332222222222・c0=3,470) が
  2 起動とも ~17-20 分で未完。b=6・m=10・T=予算等号 (26) の
  フル予算セルは arrangement あたり非常に重い。
- (2,5,10) T=23: arrangement 1 (type 3332222222・c0=1,550) 約 9 分
  (1,344 解・pair_checks 1,475,356)・arrangement 2 (c0=626) 約 2.4 分
  (358 解)。c0 が小さい arrangement は軽い。census 全 690 は
  ~35-100 時間見込み (任意継続)。
- catalog_check.py の実行時間: (2,5,10) 90 秒未満・(2,6,10) 90 秒未満
  (1 core・Fraction は共面非共線の小部分のみ)。

## 運用記録 (正直 log)

- driver kill 時の `case "$c" in *decide_2bm*2610*)` パターンが
  grep 自身のコマンドラインに一致して自殺した (教訓: パターンは
  `node*decide_2bm_v4.js*2_6_10*` のように実行ファイル名で絞る)。
- census driver は決定後も継続稼働中 (state 15s 保存・決定には不要)。
  witnesses.jsonl は 2,000 行超 (数 MB 規模に達するため repo 未反映・
  witness 1 点のみ出版)。state は session 終了時の snapshot を push。
- K item 採番の教訓 (修復ログにも記載): search_code のインデックス
  遅延 (数分) で直近出版の ID が見えないことがある。push 直前に
  list_commits で items/ の最新コミットも確認すること。

## 解釈境界

- K_circ(2,5,10)=23 は「検証済み witness (下界) + 予算定理 (上界)」の
  組み合わせで、予算定理 [K1755] への依存を明示する。
- census の解数 (arrangement 1 の 1,344 は下界) は未完のため主張しない。
- (2,6,10) の実測は 2 arrangement 未満の観測に基づく格下げ判断であり、
  完走可能性の否定ではない (長期レーンでの継続を妨げない)。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行 (sandbox に repo checkout なし)。
