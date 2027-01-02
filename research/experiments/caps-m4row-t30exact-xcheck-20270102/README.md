# caps-m4row-t30exact-xcheck-20270102 (K8485 DOUBLE third-party xcheck - simultaneous race, reconciled)

## レースの記録（reconcileノート）

2つのレーンが独立に K8485 (T30-EXACT) を third-party xcheck 対象として
選定し、**16秒差で同じディレクトリに同時出版**した:
- **Kit A（0130z長期レーン・先着）**: commit 72d95669af、2027-01-02T02:05:34Z。
- **Kit B（0200z高速レーン・後着）**: commit 182d6077、2027-01-02T02:05:50Z。

両コミットともこのディレクトリに書き込み、後着コミットが先着の
README.md と MANIFEST.sha256 を上書きした状態になっていた。本
reconcileコミットは両キットを破棄せず並置し、MANIFEST を全8ファイル
（README含む）で網羅する。両キットとも ALL PASS で相互補完的:
- Kit A は出版主張のみからの再構築（エンジンは出版済み t2829 xcheck
  キットから消費 + k=30 レイヤー追加・31,183チェック）。
- Kit B は全機構を別アルゴリズムで再実装した独立再構築（10ゲート
  28,401チェック + 出版モジュールとの物体クロスチェック 31,117
  プローブ・tamper 10/10）。
- 両キットの (a)(b) 層は同一の出版ハッシュを独立再確認しており、
  K8485 は**3独立検証**（出版キット自身 + Kit A + Kit B）で担保
  された。

ファイルの帰属:
- Kit A: scripts/xcheck_t30.py, output/t30_xcheck.json, output/t30_published_rerun.json
- Kit B: scripts/xcheck_t30exact.py, scripts/xcheck_vs_published.py, output/t30_xcheck_verification.json, output/object_xcheck.json

以下に両キットの元READMEをそのまま収録する。

---

# ============ Kit A (0130z long-term lane, commit 72d95669af) ============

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


---

# ============ Kit B (0200z fast lane, commit 182d6077) ============

# caps-m4row-t30exact-xcheck-20270102 (K8485 third-party xcheck)

Theorem T30-EXACT の独立再構築による third-party xcheck。高速レーン
2027-01-02（0200z セッション、第1成果物）。出版キット
`caps-m4row-t30exact-20270102`（K8485、commit cb12cd7cc4、
2027-01-02T01:46:14Z 出版）を対象とする。T26-EXACT xcheck
（commit 69d252794a）と同じ形式。

## 検証内容（4層）

### (a) 出版アーティファクトの完全性
出版キットの3ファイルを取得し、出版済み MANIFEST.sha256 と
バイト完全一致を確認:
- scripts/verify_t30exact.py: 93e42308f141f49ffe720073deb64108a126f0bb05f28e7932697e67d199e926
- output/t30_verification.json: 7ad5514fbb97d9687df402f0bba42633d8e6be06e85a4cbff4f7e9bceadb5d38
- README.md: b79016c330d782237b8d9431e1309729cdceb8cc88670a9ad9fc3b3a53fa650c

### (b) 出版検証器の独立再実行
取得した出版 verify_t30exact.py を本環境でそのまま実行:
ALL PASS、8ゲート 58,767チェック、~44秒、出力 md5
5bea502df769e9868fc7496a04d15c59 が出版値と完全再現
（sha256 も MANIFEST 値と一致）。

### (c) 全物体の独立再生成との値一致（別アルゴリズム）
本キットは出版キットの主張（README・docstring）を読んだ上で、
機構のすべてを意図的に異なるアルゴリズムで再実装した:
- エンジン NumL: math.prod による再実装（出版は手書き prodr ループ）
- 二項係数: パスカルの三角形（出版は math.comb）
- Newton 係数: 差商（divided differences）（出版は差分表）、
  評価は Newton 基底の Horner（出版は comb(w, j) 閉形式）
- Newton→Taylor: 基底の明示的展開（出版は Stirling 数）
- v 多項式化: 0..a-1 での評価+補間（出版は線形因子の記号積）
- 置換物体 C30/P30/S29: 整数サンプリング+補間（出版は二項展開
  による直接代入 subst_lin）
- a0(30): A=31 からの上向き走査（出版は2点比較）

埋め込み出版データ（PEEK_PINS 95本・B29 リスト27係数・a0(5..29)
表25行・E_N 失敗表17行）は出版キットファイルから機械抽出
（手転写ゼロ・件数 assert 付き）。

結果: scripts/xcheck_t30exact.py が 10ゲート ALL PASS
（28,401チェック、~51秒、決定論的 md5
9173ad8df312560b0e71ba85ff2e993e、再実行バイト同一）:
- X1 ENGINE: 独立エンジン回帰（NumL(0)=0・T1 閉形式・
  積形式と多項式形式の相互照合）
- X2 THRESH: a0(30)=101 を上向き走査で直接確認（A=100 は cond2
  落ち・最小性は走査自体が証明）+ 出版 a0(5..29) 表の再検証
  （最小性込み・52チェック）
- X3 THM-GRID: 定理グリッド a in [31,131) x v in [0,200]
  （20,100点）: ゼロ⟺帯・帯外正・例外6行。**出版 G5X グリッド
  ([31,101) x [0,150]) を証明書基底 101 の 30行先まで拡大**
- X4 THM-SPARSE: a in {160,200,300,500,1000} の帯ゼロ・帯外正
  （出版の疎チェック {101,109,155} を超える外挿確認）
- X5 PINS: 出版 95 ピン全数の厳密一致 + 本定理の例外値10個と
  a=37 clean pin の明示確認
- X6 BRACKET: B30 の係数レベル二項恒等式（i=1..28 全部で
  sum_j b_j C(j,i)(-1)^(j-i) = (-1)^(30-i) C(30,i) を直接検証）+
  B29 出版リスト（K8484）の閉形式からの再現 + d30 = M30 + B30
  のサンプリング確認（a in {40,60,101,105,130}・chain range で
  B30 >= 0）
- X7 GOBJ: P30/S29 家族をサンプリング+補間で再構築、
  a in {101,102,130} で族検証、31x30 二変量 s-分解恒等式グリッド
  （a in [101,132)）、S29/E101 の Newton・Taylor 全非負証明書
  （a=101）
- X8 ENSCAN: E_N 走査（base 99・N in 55..71）を独立再構築し、
  **失敗表が出版 json の表と完全一致**（N=71 が最初の ALL PASS・
  階段構造 count(i)=32-i も再現）
- X9 TTPOS: C30 家族再構築・base 32 で Newton・Taylor 全非負・
  例外 (31,30) の s_min=29 全正・NumL(30) 符号センサス
  （a in [31,66) x v in [0,100)）・regime (ii) 初非空 a=59
- X10 MDRIFT: M30 初負ドリフト（a in [31,100]）が出版記述と
  完全一致（末尾 ...131, 542）・[200,700] 窓が a in [31,100) で
  69行完全汚染 (501/501)・a=100 は 159/501 で v=542 ちょうどから
  開始・chain range での M30 >= 0（帯上でちょうどゼロ）

### (d) 出版モジュールとの物体クロスチェック
scripts/xcheck_vs_published.py が出版 verify モジュールを直接
インポートし、エンジンと物体を関数レベルで照合:
all_match true（**エンジン 30,256 プローブ + 物体 861 プローブ、
不一致 0**）。内容: NumL の dense grid（a in [6,34] x t in [0,31]
x v in [0,30] + d_k（k in {14,20,27,28,29,30,31,32}））、
C30/P30/S29（a in {31,42,55,72,101,130}）、Q29/Q30 商多項式
（a in {31,60,101,130}）、bcoeff、E101_i(101) 30行、E_N 失敗表。

**2つの独立ビルダーが全物体で一致 = K8485 の正確性に対する
現時点最強の独立証拠。**

## タンパーバッテリ 10/10 fail-closed

band（帯式を1ずらす）・a0（101→100）・excval（例外値1桁）・
drift542（542→541）・window159（159→158）・en70（N=70 を PASS
と主張）・bcoeff（(k-j-1)→(k-j-2)）・engine（NumL 第1項
4→5）・pinscount（95→94）・b29（先頭係数）——すべて exit
非ゼロで検出（失敗理由はそれぞれ対応ゲートの検査そのもの）。

## 記録事項（xcheck で判明した運用上の知見）

1. **「Taylor 証明書 at a=B」の意味論**: 出版キットの
   newton_from_values / newton_to_taylor ペアは標本点を暗黙に
   0,1,2,... と扱うため、「a=B での Taylor 証明書」は
   **シフト変数 u=a-B の展開**の非負性を意味する（u>=0 での
   正値性証明書としては正しい）。本 xcheck の初回実装が非
   シフト Taylor で書いて X7 が落ち、意味論を確認して合わせた。
   以降の Tk キットを書く側はこの規約に注意（t26 xcheck では
   顕在化しなかった t28〜t30 世代の規約）。
2. **E_N 失敗表の計数規約**: 出版キットの nbad は nc[0] < 0 の
   とき定数行を二重計上する（sum(c<0) と (nc[0]<=0) の両方で
   +1）。診断用カウンタであり証明の成立・不成立には影響しない
   が、表を再現する側は同じ規約を使う必要がある（本キットは
   出版規約に合わせて表を完全再現）。

## 再現手順

```sh
# 1. 本キットの独立検証
python3 scripts/xcheck_t30exact.py --out out.json   # ALL PASS, exit 0

# 2. 出版キットとの物体クロスチェック（要: 出版キット一式）
python3 scripts/xcheck_vs_published.py <published_kit_dir> obj.json
# -> all_match: true

# 3. 出版検証器の再実行（要: 出版キット一式）
python3 <published>/scripts/verify_t30exact.py
# -> ALL PASS, md5 5bea502df769e9868fc7496a04d15c59
```

## 備考

- 11×11 空盤は UNKNOWN のまま、verdicts 不消費、WIN/LOSS
  adjudication は chain owner 専権（他レーンの運用と同一）。
- check.py / build.py は本環境で未実行（PC 到達不可）。本コミットは
  research/experiments/ と research/log/ への追加のみで、
  knowledge 構造・generated 領域には触れていない。
