# 2026-12-16 2145z 高速レーン: minq 構造理論・完全表 q0=1..64・K2543 xcheck

## 概要

2035z セッションのレジュームから、① K2543 kit の第三者 xcheck、
② minq 構造理論（補題）による探索の完全拡張、の両方を完了した。
**q0=1..64 の minq 完全表（全 62 値が大域最小として証明済み）**を
確定し、K2543 の過小主張 1 件（大域最小性）を erratum として訂正、
LIFT 等号則の全称予想を反例 m=15 で否定した。

## 成果

1. **xcheck kit** `circle-center-denominator-xcheck-2145z-20261216`
   （30 ファイル）: X0（23 ファイル sha256/git blob 一致）・X1
   （5 スクリプト 3 回 byte-identical）・X2（変異 6/6 検出・うち
   X2-E/X2-F は内部チェック素通りでバイト比較のみ検出）・XR-1
   （独立実装で minq 表 64/64）・XR-2（大域最小 34/34）・XR-3..6・
   XR-C（第三の方法: メンバーシップスキャンによる m 復元でセンサス
   n=3..19 を再列挙・m≥5 円 136,707 個が要素単位で完全一致・約55秒）・
   XR-W（witness 235 行）・XR-FA・XR-EX/EX'（出版 EX q0=1..64 +
   新構成 EX' q0=2..64）・2010z erratum in-place 修正の確認
   （28 行目 {4:16,6:20}・MANIFEST sha256 f9b80fdd… 一致）。
   **出版計数・表値に誤りは 1 件もなかった**。
2. **拡張 kit** `minq-structure-extension-2145z-20261216`（6 ファイル）:
   構造補題 INERT・TWO・REDUCE・EX'・LIFT'・FIRSTHIT（手証明）。
   制限族昇順走査（BOUND=10⁸・候補 2,489,263・3 回 byte-identical・
   sha256 8f454578…）で 28 新値を発見、q0=63 が M=45,351,085 で
   最後に確定し全 62 q0 解決。独立再検証 xr_ext_verify.py（ペア gcd
   フィルタ不使用・4,331,716 回全類計数・2 回 byte-identical）で
   28/28 の最初のヒットがちょうど V であることを確認。
3. **K2543 erratum（過小主張）**: 「q0≥5 は大域最小性を主張しない」
   は誤り（保守方向）。kit 自身の OB' + r₂≥20 完全候補列挙 + 昇順
   first-hit により出版 34 値はすべて大域最小。本文 in-place 修正 +
   追記セクションで開示。frontmatter kind: theorem → proposition
   （VOCABULARY 準拠へ schema 違反の訂正）。
4. **K2544 新項目**: minq 構造補題と完全表（kind: proposition・
   status: proved）。LIFT 等号則 minq(2m)=2·minq(m) は 16 対中 15
   （**反例 m=15**: minq(30)=811801 < 1143818）で全称予想否定。
   EX' 改良上界 minq(q0) ≤ (1+q0²)⁴（q0≥2・出版 EX を真に改善）。

## 構造観察（K2544 に収録）

- 奇数 q0 は 32/32 で奇数 M（TWO 実証）。偶数 q0 は v₂∈{0,1}で、
  q0=60 は奇数 witness 13,926,757。
- 62 witness はすべて 1mod4 素因数のみ（INERT 実証）。素因数支持
  5(49)・13(43)・17(36)・29(24)・37(18)・41(17)…
- witness の m は q0≥3 で {5,6} のみ。
- 新値の n_full は 41..213 ですべて >22（n≤22 盤の分母集合不変）。

## 運用メモ

- 1e8 拡張の初回（背景 nohup 実行・因子 tuple を材料化する版）は
  cgroup 上限 ~1GB で OOM kill。候補を素の int のみ格納 + trial
  division で因子を再計算する版に書き換え（ピーク ~200MB）で解決。
  さらに環境リセットで背景プロセスが消える問題に対し、MLO/MHI
  チャンク + 90 秒ごとの state チェックポイント方式に変更。最終的
  には 1 コール (~290 秒) で 0..45,351,085 の全走査が完了
  （unresolved 縮小に伴い合同フィルタの棄却率が上がるため）。
- get_file_contents の result は {result: [...]} ラップ。ディレクトリ
  列挙は 1000 件キャップ（K2544 の存在確認には使えない。
  list_commits + get_commit でファイルリストを確認する）。
- run_typescript sandbox 内に tools.file_system.write_file があり、
  GitHub 取得テキストへの編集を転写なしでファイル化できる
  （K2543 更新で使用・マッチ回数 assert つき）。

## 未解決事項の引き継ぎ

1. K2544 次課題: q0=65..128 拡張・LIFT 等号条件の理論化・素因数
   支持の理論化・m∈{5,6} の説明。
2. K2543 次課題 1/3/4（n≥23 パック拡張・分母 3/6 円の幾何学的
   特徴づけ・n=20..22 フルセンサス）は未着手。
3. 盤フィット則の一般初出則は依然予想（n_full 側データは
   q0≤64 で全揃いになった）。

## 11×11

UNKNOWN 不変・verdicts 不消費。
