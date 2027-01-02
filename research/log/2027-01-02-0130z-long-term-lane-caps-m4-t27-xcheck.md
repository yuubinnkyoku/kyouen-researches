# 2027-01-02 0130z long-term lane: caps m4 T27-EXACT third-party xcheck（第3成果物）

長期レーン（毎時並走タスク、0130z セッション）の記録。第1・第2
成果物は log-2027-01-02-0130z-long-term-lane-caps-m4-t2829-xcheck.md
および log-2027-01-02-0130z-long-term-lane-caps-m4-t30-xcheck.md 参照。

## 経緯

1. **T27 kit の取得可能性を再評価**。第2成果物（T30 xcheck）の
   出版後、m4 行で未xcheckのキットは T27 のみ。kit 全体は
   1.16MB だが内訳は scripts/verify_t27exact.py 単独（1,160,994B、
   リテラル表埋め込み型）で、README（25,661B）と output json
   （760B）は取得可能と判明。出版検証器の再実行は不可能だが、
   「出版 README の主張からの独立再計算」で xcheck を構成する
   方針を採った。

2. **(a) MANIFEST 照合**。README.md = 2a616d7d…、output/
   t27_verification.json = 6bd768da… の 2ファイルは sha256
   完全一致。script（1126c023…）は取得不能のため出版値の
   記録のみ（制約として明記）。

3. **(c)(d) 独立検証**（scripts/xcheck_t27.py、エンジンは出版
   済み t2829 xcheck キットから消費）:
   - T-FACTOR t=27（deg 26・lead・a>=27 厳密除算・t=a 境界・
     25/25 below-band mismatch）
   - TT-POS-T27: C27_i の base 29 all-nonneg Taylor、
     **per-coefficient 最小基底集合 {6,13,20,22,24,25,26,27,28,29}
     が厳密一致**（内訳 6,13,20,22,24,25,25,26,27x7,28x6,29x5）、
     例外 (28,27) の P_27(28,26+w) all-positive Taylor
   - G27-POS: bivariate 恒等式、**S27_i/E88_i の Taylor が
     base 88 で厳密全正**（README の "all-positive" を確認。
     T28+ の all-nonneg より強い）、指数 bound
   - **N=61 最小性**: N=60 は base 87 で row 26 にちょうど
     2負要素（README 記載と完全一致）
   - PAIR・bracket・定理リテラル（例外 6 行・a0(27)=88・B27・
     band-2 SIX slices a=82..87・regime-ii 53・slice 数 33/60）
   - 有限コア: TT-POS 零点グリッド、センサス [28,88)×[0,150]
     （出版 G5X と同範囲）、per-a 完全恒等式、M27 drift 全
     61 行、窓（a=80..86 は 501/501、a=87 は 452 開始で
     249/501）、清浄性
   - 覗きピン: k=27 15 + k=28..32 各16（(28,36,2) は K8481
     初計算値として分離チェック）
   - **ALL PASS 25,781 チェック ~62s**。tamper 3/3 fail-closed。

4. **本側転写バグの修正記録**（キット側の問題ではない）:
   k=28 原典覗きは 15 点（16点でない）、band27=1 は a=55..81
   （55 を含む）、窓の a=87 は 249/501（501 でない。「DIRTY」
   は汚染ありの意で、開口 v=452 と厳密一致）の 3点。

## 意義

これにより caps m4 行の全出版キット（T26, T27, T28, T29, T30）
が third-party xcheck 済みとなった。T27 は検証器再実行 (b) 層が
欠ける構成だが、README 全数値主張の独立再計算で定理内容は
検証済み。t=0 列は k <= 30 まで完全解決済み・全キット第三者
検証済みとなった。

## 次回への引き継ぎ

- T31-EXACT（出版され次第）の xcheck。a0(31)=105 は本
  セッションで独立確認済み。T32 で m4 行の覗き在庫が消費完了。
- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費。WIN/LOSS
  adjudication は chain owner 専権。
