# 2027-01-02 0130z long-term lane: caps m4 T30-EXACT third-party xcheck（第2成果物）

長期レーン（毎時並走タスク、0130z セッション）の記録。第1成果物
（T28/T29 xcheck）は log-2027-01-02-0130z-long-term-lane-caps-m4-
t2829-xcheck.md 参照。

## 経緯

1. **T30-EXACT の出版を確認**。0145z 高速レーンが 01:46:14Z に
   K8485（commit cb12cd7c）を出版。第1成果物の出版直後の最新main
   再取得で把握したため、同セッションで T30 の xcheck に着手した。

2. **(a)(b) 検証**。全ファイル MANIFEST sha256 完全一致
   （93e42308…/7ad5514f…/b79016c3…）。出版検証器を再実行:
   ALL PASS 8 ゲート ~43s、md5 5bea502df769e9868fc7496a04d15c59
   が出版値と完全再現。

3. **(c) 独立xcheck**（scripts/xcheck_t30.py）。エンジンは第1
   成果物として出版した t2829 xcheck キット（commit 43d3a117）
   から消費し、k=30 レイヤーを追加:
   - E_N scan base 99・N=55..71・30行を本側直接計算で再現、
     出版失敗テーブルと全フィールド一致。N=71=a0(30)-30 の
     最小性を独立確認。
   - S/E 証明書・指数bound・PAIR・bracket・Q30 係数族
     （mismatch 28/28）・s-物体 C30/R30/S29・bivariate 恒等式。
   - 定理リテラル: 例外 6 行（a=31..36）、a=37 clean、a0(5..30)
     全表 + **a0(31)=105 watch item を独立確認**（K8485 の
     in-session exact check と一致）、B30 vs 閉公式、band-2
     TEN slices、regime-ii 59。
   - 有限コア: センサス [31,101)×[0,150]、drift 全 70 行
     （top slice 542・x3.1 reversal 独立確認）、窓 69 行完全
     汚染 + a=100 の 159/501、清浄性。
   - **ALL PASS 31,183 チェック ~28s、初回完全クリーン**。K8485
     の「機械スプライス・ゼロ手転写」主張を第三者から支持。
   - tamper 4/4 fail-closed（例外値、E_N minimality、窓 159、
     drift 542）。

4. **(d) 覗きピン**。PEEK_PINS 95 点 = 94 原典 + (28,36,2)
   エンジン行、すべて本エンジン値と一致。

## 次回への引き継ぎ

- T31-EXACT の xcheck が次回候補（a0(31)=105・band-2 ELEVEN
  slices・M31 window probe は K8485 watch items。本xcheckの
  a0(31) 独立確認済み）。T32 で k=29..32 覗きの消費が完結し
  m4 行の t=0 列が k<=32 まで閉じる見通し。
- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費。WIN/LOSS
  adjudication は chain owner 専権。
