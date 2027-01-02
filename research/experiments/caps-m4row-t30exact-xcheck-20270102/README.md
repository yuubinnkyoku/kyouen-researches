# caps-m4row-t30exact-xcheck-20270102 (K8485 third-party xcheck)

Theorem T30-EXACT (K8485, kit caps-m4row-t30exact-20270102, commit
cb12cd7c, 2027-01-02T01:46:14Z 出版) の独立検証による third-party
xcheck。長期レーン 2027-01-02（0130z セッション、第2成果物）。
T26/T28/T29 xcheck（caps-m4row-t26exact-xcheck-20270101,
caps-m4row-t2829exact-xcheck-20270102）と同じ形式。

## 検証内容（4層）

### (a) 出版アーティフォクトの完全性
出版キットの全ファイルを取得し、出版済み MANIFEST.sha256 と
sha256 完全一致（scripts/verify_t30exact.py = 93e42308…,
output/t30_verification.json = 7ad5514f…, README.md =
b79016c3…）。

### (b) 出版検証器の独立再実行
取得した出版 verify_t30exact.py を本環境でそのまま再実行:
ALL PASS 8 ゲート（~43s）、出力 json は出版物とバイト完全一致
（md5 5bea502df769e9868fc7496a04d15c59。
output/t30_published_rerun.json として本キットに収録）。

### (c) 独立xcheck（主成果物）
scripts/xcheck_t30.py（stdlib のみ・決定論的・fail-closed）。
独立エンジン（NumL/d/band/M/W、有理値補間による s-置換物体、
差分商 Newton 機構）は出版済み t2829 xcheck キット
（caps-m4row-t2829exact-xcheck-20270102, commit 43d3a117）から
消費（定理キットが K8400..K8406 エンジン系譜を消費するのと
同じ規約）。本キットは k=30 レイヤーを追加:
- エンジングリッド vs 出版キットモジュール（NumL ~2万点、
  d30 は [31,101) と tall rows）
- T-FACTOR Q30（deg 29、lead 3*30^30*(a-5)）、Q30 係数族
  （31点 Newton 形、below-band mismatch 28/28）
- s-置換物体 C30/R30/S29 を有理値補間（キットの記号置換と
  異なる導出経路）で再構築し値一致。S-side 規約
  （mult_pow = t = k-1 = 29、deg(Q_29)=28 ではない）は出版記載
  どおり
- bivariate s-decomposition 恒等式（29^29 G30 = 30^(a-30) R30
  - 30*29^(a-30) R29'）
- E_N 最小性スキャン（base 99、N=55..71、30行）を本側直接
  計算で再現し、出版 output json の失敗テーブルと全フィールド
  完全一致。N = 71 = a0(30)-30 が最初の all-nonneg であることも
  独立確認
- S/E 証明書（Newton AND Taylor、独立 Taylor 実装）、指数
  bound（a >= 101、equality at 101）、PAIR-29-30・main chain・
  bracket 恒等式 (d = M + B, B >= 0)
- 定理リテラル: 例外 6 行 a=31..36 の値（a=31..33 は v in {1,2}
  2負、a=34..36 は v=1 単独負）、a=37 clean pin、positivity
  window、a0(5..30) 全表 + **a0(31)=105 watch item の独立確認**、
  B30 vs 閉公式 b_j=(k-j-1)C(k,k-j)、band 構造、band-2 slice
  TEN (a=91..100)、regime-ii first-nonempty 59
- 有限コア: センサス [31,101)×[0,150]（例外行構造込み）、per-a
  完全恒等式 v=0..a+1（a=37..100）、M30 first-negative drift
  全 70 行（top slice a=100 は v=542、shrink trend の x3.1
  reversal を独立確認）、[200,700] 窓（a=31..99 の 69 行が
  501/501 完全汚染、a=100 は 159/501 で v=542 開始と一致）、
  base 以上の清浄性

結果: ALL PASS、31,183 チェック、~28 秒、失敗 0、**初回完全
クリーン**（output/t30_xcheck.json）。K8485 の「全リテラル機械
スプライス・初回クリーン」の主張を第三者からも支持。

### (d) 覗きピンの原典照合
出版キットの PEEK_PINS（95 点）が、t2829 xcheck キットで確定
した 94 原典ピン（K8478 k=27/k=28 覗き 15+15、K8481 k=29..32
覗き 16×4）を値完全一致で含み、追加の 1 点は文書化済みの
(28,36,2) エンジン再計算行で本エンジン値と一致することを確認。

## tamper 試験（fail-closed 性）
4/4 が exit 1 で検出:
1. 例外値 1 点改変 (d_30(31,1)) → 2 failures
2. E_N minimality (71→70) → 5 failures
3. 窓の a=100 部分汚染数 (159→158) → 1 failure
4. M30 drift top slice (542→541) → 1 failure

## 再現手順

```sh
# 1. 出版キットの再実行（要: 出版キットの取得）
python3 <published-t30>/scripts/verify_t30exact.py   # ALL PASS
# -> md5 5bea502d…

# 2. 本キットの xcheck（要: 出版キットと t2829 xcheck キット）
python3 scripts/xcheck_t30.py \
    <published-t30> <t2829xkit>/scripts/xcheck_t2829.py out.json
# -> ALL PASS 31,183 checks, exit 0
```

## 備考

- 11×11 空盤は UNKNOWN のまま、verdicts 不消費、WIN/LOSS
  adjudication は chain owner 専権（他レーンの運用と同一）。
- 本成果は caps m4 行（証明基盤）の第三者検証であり、11×11
  勝敗の進展ではない。
- check.py / build.py は本環境で未実行（PC 到達不可）。本コミットは
  research/experiments/ と research/log/ への追加のみで、
  knowledge 構造・generated 領域には触れていない。
- T31 outlook（K8485 watch items、本xcheckで a0(31)=105 は独立
  確認済み）: band-2 slices a=94..104 ELEVEN、M31 window probe。
