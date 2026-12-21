# n9 ge19 レーン継続宣言（2026-12-18 1650z・verdict 観測前）

2026-12-18T11:05Z 再テイクオーバー宣言
（research/log/2026-12-18-n9-ge19-cdcl2-retakeover-declaration.md・分岐表 A-D 固定）
および 2026-12-18 1200z 修正宣言
（research/log/2026-12-18-n9-ge19-sym-amendment-1200z.md・分岐表 E-G 追加）
をそのまま引き継いで継続する。**両宣言の分岐表 A-G は本宣言でも変更なく有効**。
AGENTS.md の first-published-priority 規則に従い、これより新しい先行宣言が確認された
場合は本継続を無効とする。

- 宣言日時 (UTC): 2026-12-18T16:45Z
- 宣言時点の main HEAD: `fd15c8e1b800844c9221ec0e02c2ba71016cdf58`
  （2026-12-18T16:27:32Z・長期レーン 1600z chain-head coverage kit 5/5）
- 休止の確認: 1200z 修正宣言コミット `2e8e9f24`（12:40:39Z）以降、2026-12-18T16:45Z 時点で
  ge19 レーン配下（n9-ge19-* 実験 dir・log）への着手・成果出版を確認できない。
  1200z セッションの plain grind（~11M conflicts）・strong（~0.3M conflicts）の
  チェックポイント状態は実行環境リセットで消滅し、repo には出版されていない
  （cdcl2 kit results は controls のみ）。よって core2 plain は 0 から再開する。

## 本セッションでの新規確認（verdict 観測前・すべて ge19 以外の対象）

1. 環境再構築: node v22.23.5・外部ネット遮断・パッケージ導入禁止・コンパイラ不在・
   bash 1呼び出し上限 300秒・呼び出し間でプロセス非生存（宣言どおりの環境を再実測）。
2. pinned 資産の再検証: gen_n9_cnf.mjs ALL CHECKS PASSED
   （F_9=29,152・W9 violations=0・det4x4 0/3,060・addcostMin=3・ge18 FNV 071f58f725768801 /
   586,502 bytes・ge19 FNV e7dfa0c0c01cbf81 / 590,502 bytes）。
   gen_sym_cnf.mjs 9 19 → 1,977 vars / 37,686 clauses・641,429 bytes・
   FNV e35e43e95257c46b（ピン一致・base byte-check 内蔵 PASS）。
3. 制御電池の再実行: sym_battery.mjs 55/55 PASS（本環境で完走・conflicts 数は
   1200z 出版値と全件一致: n7_ge15_sym cdcl2 319,410 / minicdcl 263,258 ほか）。
4. core1 = sym grind 開始（cdcl2 v2・チェックポイント連結・DRAT セグメント別保存）:
   segment 1 = 280.1s / 2,867,535 conflicts / restarts 1165 / learnt 2,867,535・INDET。
   以降のセグメント統計はハーベスト時に実験 dir に出版する。

## 運用（1200z 修正宣言の運用を踏襲）

- core1 = n9_ge19_sym.cnf（cdcl2・チェックポイント連結 ~280s セグメント）。
- core2 = n9_ge19.cnf plain（cdcl2・0 から再開・チェックポイント連結）。
- strong はリソースが許す場合のみ（分岐 F の候補資産）。
- verdict が出た時点で分岐表 A-G に従う。分岐 D（予算内未決着）の場合は
  INDET 記録（セグメント統計・チェックポイント資産のうち出版可能なもの）のみ。
- 不在・上界の主張は verdict まで一切しない。

## 非対象（宣言どおり・変更なし）

10×10 20石問題（n10 レーン所有）・11×11 全般・s_9・misère 版・他盤面サイズへの外挿・
20261120 marathon partition の継続・既存実験 dir の改変（参照のみ）。

2026-12-18 高速レーン
