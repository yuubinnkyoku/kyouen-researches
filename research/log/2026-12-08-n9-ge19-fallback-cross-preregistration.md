# 事前登録: n9 ge19 レーンのフォールバック交差判定と SAT 側検証パイプライン（2026-12-08T20:52Z・判定観測前）

[2026-12-08T20:47Z の手法適応宣言](2026-12-08-n9-ge19-method-adaptation-declaration.md) の追加事前登録。
両ソルバ（minicdcl・fastsat）は 20:33:42Z に起動済みで、**本 push 時点でいずれの verdict も
一切観測していない**（log は未完・DRAT は学習節のみ）。観測前であることを条件に、
ハーベスト時の分岐をあらかじめ固定する。

## 分岐（ハーベスト時にこの表に従う）

1. **fastsat UNSAT + minicdcl UNSAT** → 両系一致。K_9=18 を出版（K0029 注記更新・K番号3点確認）。
2. **fastsat が予算内に閉じず、minicdcl のみ plain UNSAT** → 以下のフォールバック交差を実行する:
   - n9-ge19-k9-upper-decision-20261120 の gen_strong_cnf.js（read-only 使用・改変しない）で
     n9_ge19_strong.cnf を再生成し、FNV-1a-64 `83f9407a12eff3ea`（同 lane ピン）を照合後、
     minicdcl で判定する（独立符号化・forbidden quads から論理的に従う冗長付加のみで
     cell 変数上の SAT/UNSAT 不変は同 lane で確定済み）。
   - **strong も UNSAT** → K_9=18 の出版は「同一ソルバ・2独立符号化の一致」である旨を
     明示して出版形式を判断する（plain と strong の2符号化は独立に生成・ピン照合済みであるが
     ソルバ実装は単一。DRAT 証跡両方を保存し、将来の独立ソルバ/チェッカによる再検証を
     出版物に明記する）。
   - **strong が閉じない/UNSAT 以外** → INDET 記録のみ（不在主張・上界主張は一切しない）。
3. **いずれかが SAT** → モデルから 19 石証人を復号し、verify_witness.js
   （本 push で実験dirに公開・V1 復号/V2 det4 全組/V3 CNF 全節評価/V4 census 交差の4独立検査）
   で独立検証する。WITNESS-VERIFIED の場合、単一ソルバの結果でも K_9>=19 として出版する
   （証人の独立検証が判定の根拠であり、ソルバの信頼性に依存しないため・宣言どおり）。
   WITNESS-REJECTED の場合はソルババグとして INDET に切り替え、当該ソルバの fuzz を再実行する。
4. **両者とも予算内に閉じない** → INDET 記録のみ。

## 開示

- verify_witness.js の開発中バグ2件（CNFパースの配列エイリアシング・census係数c3の符号）は
  実データ適用前に発見・修正済み。公開版は n5_ge9（fastsat モデル・WITNESS-VERIFIED）と
  誤K指定（WITNESS-REJECTED）の正負制御をパスした版である。
  F5=826 の forbidden-quad 節数が CNF 内で直接数えられ、census F_5=826 と一致も確認済み。
- minicdcl は resume 非対応。本セッションの環境リセットで死亡した場合は
  同一コマンドで最初から再実行する（決定論的なので衝突数は再現する）。
- push競合1件（20:5xZ・並走セッションの push が間に入り fast-forward エラー）。
  最新 main を再取得して再 push（ファイルはすべて新規パスで内容競合なし）。

2026-12-08 高速レーン（n9-ge19）
