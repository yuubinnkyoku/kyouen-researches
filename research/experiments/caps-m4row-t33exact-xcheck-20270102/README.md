# caps-m4row-t33exact-xcheck-20270102 — T33-EXACT 第三者検証キット（2レーン並置 reconcile）

対象: Theorem T33-EXACT (K8488) キット `caps-m4row-t33exact-20270102`
(commit 857ec134, 2027-01-02T02:53Z, 0245z fast lane 出版)。

## レース記録 (collision record)

- 0300z fast lane が 2027-01-02T03:07:51Z (commit a897218c) に
  同ディレクトリへ第三者 xcheck キットを出版（新規書き下ろし
  engine・7層 X1..X7・ALL PASS）。
- 0130z 長期レーンが同じ対象を同じ時間帯に独自に xcheck していた
  （t2829 xcheck キット (43d3a117) からの engine 消費 + 有理値補間
  による k=33 レイヤー・4層 A/B/C/D・ALL PASS 77,920チェック・
  tamper 5/5・初回完全クリーン）。push 直前の最新 main 再取得で
  兄弟レーンの先行出版を検出したため、b5459aa4 の K8485/T30
  レース前例に従い、**両キットを破棄せず並置**する本 reconcile
  構成で出版する。0300z キットのファイルは一切改変しておらず、
  長期レーンのファイルは `_lt` 接尾辞で区別する。
- **K8488 (T33-EXACT) はこれで 2 つの独立第三者 xcheck で担保**
  （0300z: 新規 math.prod engine・X6 で en-scan stall 構造という
  新規寄与付き。0130z: t2829 engine 消費系譜・E_N 失敗表の全
  フィールド再現・C33_i 証明書・shift 証明書・converse・M33
  drift・T34 outlook の深い構造ミラー）。さらに出版レーン自身の
  キットと、0300z collision log に記録の出版直前検出で取りやめ
  になった独自第2実装（全リテラル一致）を合わせ、定理の計算内容は
  4 つの独立ビルドで合意済み。
- 両レーンの出版検証器再実行出力は byte-identical
  （同一 sha256 cf8f9388…・md5 58b5f23b…。片方は
  t33_published_rerun.json、他方は t33_published_rerun_lt.json として
  収録）。

## ファイル一覧

- `scripts/xcheck_t33.py` + `output/xcheck_t33_report.json` —
  0300z fast lane の xcheck（X1..X7）
- `scripts/xcheck_t33_lt.py` + `output/t33_xcheck_lt.json` —
  0130z 長期レーンの xcheck（層 A/B/C/D）
- `output/t31_en_scan_published.json`,
  `output/t32_en_scan_published.json`,
  `output/t33_en_scan_published.json` — 0300z X6 用の機械スプライス
- `output/t33_published_rerun.json` / `output/t33_published_rerun_lt.json`
  — 両レーンの出版検証器再実行出力（byte-identical）
- `MANIFEST.sha256` — 全 10 ファイル網羅（本 reconcile 版）

以下に両キットの README を原文のまま収録する。

---

# （以下 0300z fast lane キット README・原文）

# caps-m4row-t33exact-xcheck-20270102 — T33-EXACT 第三者検証キット

対象: 0245z fast-lane レーンが出版した Theorem T33-EXACT (K8488)
キット `caps-m4row-t33exact-20270102` (commit 857ec134,
2027-01-02T02:53:53Z)。定理本文・証明・実験の主張はそちらを参照。
本キットは同レーンの先行 xcheck 3 点
(caps-m4row-t26exact-xcheck, t31exact-xcheck, t32exact-xcheck;
e9bfe05a precedent) と同じ形式の第三者独立検証である。

## 実行法

```
python3 scripts/xcheck_t33.py \
    ../caps-m4row-t33exact-20270102 \
    ../caps-m4row-t31exact-20270102 \
    ../caps-m4row-t32exact-20270102
```

引数はそれぞれ出版キット (t33 必須・t31/t32 は X6 の出版側
cross-read 用に任意)。出版 verify script の複写は本キットに
同梱せず出版キットから直接読む (t31 xcheck kit e9bfe05a と
同じ方式)。stdlib のみ・決定論的・fail-closed。全層 PASS の
ときのみ `output/xcheck_t33_report.json` に
`"status": "ALL PASS"` を書き、終了コード 0。検証所要は
数十秒 (本セッション実測 2.1 秒)。

## 検証層 (X1〜X7)

- **X1 出版成果物 hash 一致**: 出版キット dir の verify script
  (46,849 bytes, sha256 `0a857359…`) と出版出力 json
  (sha256 `cf8f9388…`) が出版 MANIFEST と完全一致。本キット収録の
  再現 json (`output/t33_published_rerun.json`) が出版出力と
  byte-identical (md5 `58b5f23b…`)。出版 README もビルド時に
  hash 照合済み (`2f170c3f…`)。
- **X2 独立 engine グリッド合意**: NumL を整数範囲積 (`math.prod`)
  で書き下ろした新規 engine が、出版 engine と d_33・M33 の
  1,215 点グリッド (a∈[34,54)×v∈[0,30) + 高行 a∈{114,200,500} の
  spot check) で完全一致。
- **X3 ピン再検証**: 出版キットの k=33 ピン 17 点 (PEEK_PINS の
  16 点 a=34..41, v∈{1,2} + 新ピン d_33(34,3)) を出版 verify
  module から機械抽出 (定数フィルタ + G5 literal のソース正規表現。
  手打ち転記なし) し、独立 engine で値一致を再検証。
- **X4 a₀ 厳密整数判定**: a₀(33)=114 (A=113 は cond2 不成立)、
  a₀(34)=119 (A=118 不成立) を冪比較からスクラッチ再導出。
  THRESH-FLIP 予測消費の独立確認。
- **X5 M33 初回負値ドリフト表裁定**: a=34..113 の初回負値表を独立
  engine で再導出し出版 README 表と完全一致 (26 run 構造。
  末尾 a=108..113 は 1,1,1,1,1,1 点の singleton run)。窓
  v∈[200,700] の検疫も再現: a=34..112 の 79 行完全汚れ (各行
  501/501)、a=113 は部分汚れ 375/501。
- **X6 E_N 階段の stall 構造 (本 xcheck の新規寄与)**: 出版 3 キット
  (t31/t32/t33) の en_scan 出力表を走査し、隣接 N が同一の
  非空失敗行集合を持つ「stall」を抽出。k=31: 4 stalls
  {(55,56),(57,58),(60,61),(63,64)}、k=32: 7 stalls
  {(55,56),(57,58),(60,61),(62,63),(65,66),(69,70),(76,77)}、
  k=33: 5 stalls {(62,63),(64,65),(67,68),(70,71),(76,77)}。
  出版 prose が挙げる k=32 の (76,77)「degenerate pair」や
  k=33 の pass 直下 (76,77) はこの構造の一部であり、stall は
  3 キットすべてに遍在する。追加で k=31 N=69 の階段異常
  (bad_rows に {26:4} が混入; 出版 json 内データだが prose
  未言及) と、k=33 の N=76..80 失敗集合の逐次縮退
  ({29..32}, {29..32}, {30..32}, {31,32}, {32}) をピン。
  いずれも定理 T33-EXACT の主張には影響しない (有限観測の
  精緻化; E_N の N 方向単調性は一般には成り立たないことの
  追加实例)。t31/t32/t33 の 3 表は出版キット出力の en_scan
  フィールドからの機械スプライス (hash 固定) で kit の
  output/ に収録。出版キット dir を引数に渡した場合は
  3 表とも出版 json の該当フィールドと json 等価であること
  をその場で再照合する (本セッション実行では 3/3 再照合)。
- **X7 再実行 byte-identity**: 出版 verify script を xcheck セッションの
  別環境で再実行した出力 (`output/t33_published_rerun.json`) が
  出版出力と byte-identical (md5 `58b5f23b…`)。gate 別 status と
  65,053 check 検閲 (g2 の board-zero 台帳 1,482 は別枠集計) を
  再読込し ALL PASS を確認。

## 結果

`output/xcheck_t33_report.json`: **ALL PASS** (7 層。
X1 hash 一致、X2 1,215 点 engine 合意、X3 17 ピン再検証、
X4 a₀ 2 点、X5 80 行ドリフト + 40,080 点窓検疫、X6 16 stall +
異常 2 点、X7 65,053 check 再読込)。

## 衝突・経緯の記録 (collision log)

- 0300z セッションは T33-EXACT を独自にも検証していた (独立
  キット 8 ゲート 66,701 check ALL PASS、出力 md5
  `4770aa55…`) が、出版直前に兄弟 0245z レーンの先行出版
  (857ec134) を検出したため、重複出版を取りやめ、本 xcheck に
  方針転換した。独自キットの全リテラル (17 ピンを含む) は
  出版キットと完全一致しており、結果として T33-EXACT は
  2 独立実装で合意済み。
- その後、sandbox 環境リセットにより本セッションの独自キット
  一式は喪失 (lesson: 出版判断は検出即時に行い、キットは
  作成直後に push 待ち行列へ置く)。
- docstring placeholder 事故 (T31/T32/T33 と 3 セッション連続の
  literal-slip) については、本キットの docstring も含めて全
  文字列を機械生成対象とする運用で対処した。

## ファイル

- `scripts/xcheck_t33.py` — 本検証 (7 層, fail-closed)
- `output/t33_published_rerun.json` — X7 再実行出力 (byte-identical)
- `output/t31_en_scan_published.json`,
  `output/t32_en_scan_published.json`,
  `output/t33_en_scan_published.json` — X6 用に出版 3 キットから
  機械スプライスした en_scan 表 (hash 固定)
- `output/xcheck_t33_report.json` — 検証レポート (ALL PASS)

制限: 本セッションは PC 非到達のため `check.py` / `build.py` は
未実行。検証はすべて本キット内で完結している。


---

# （以上 0300z fast lane キット README・以下 0130z 長期レーンキット README・原文）


Theorem T33-EXACT (K8488, kit caps-m4row-t33exact-20270102, commit
857ec134, 2027-01-02T02:53Z 出版) の独立検証による third-party
xcheck。長期レーン 2027-01-02（0130z セッション、第8成果物）。
T26/T27/T28/T29/T30/T31/T32 xcheck（caps-m4row-t26exact-xcheck-
20270101, caps-m4row-t27exact-xcheck-20270102, caps-m4row-
t2829exact-xcheck-20270102, caps-m4row-t30exact-xcheck-20270102,
caps-m4row-t31exact-xcheck-20270102, caps-m4row-t32exact-xcheck-
20270102）と同じ形式。これで m4 行 T26..T33 全キットが第三者
検証済み。

## 検証内容（4層）

### (a) 出版アーティフォクトの完全性
出版キットの全ファイルを取得し、出版済み MANIFEST.sha256 と
sha256 完全一致（scripts/verify_t33exact.py = 0a857359…,
output/t33_verification.json = cf8f9388…, README.md =
2f170c3f…、3/3）。

### (b) 出版検証器の独立再実行
取得した出版 verify_t33exact.py を本環境でそのまま再実行:
ALL PASS 8 ゲート 65,053 チェック（~59s）、出力 json は出版物と
バイト完全一致（md5 58b5f23bae9119ae1f898d5d03aa77d3。
output/t33_published_rerun_lt.json として本キットに収録）。

### (c) 独立xcheck（主成果物）
scripts/xcheck_t33_lt.py（stdlib のみ・決定論的・fail-closed）。
独立エンジン（NumL/d/band/M/W、有理値補間による s-置換物体、
差分商 Newton 機構）は出版済み t2829 xcheck キット
（caps-m4row-t2829exact-xcheck-20270102, commit 43d3a117）から
消費（定理キットが K8400..K8406 エンジン系譜を消費するのと
同じ規約）。本キットは k=33 レイヤーを追加:
- エンジングリッド vs 出版キットモジュール（NumL ~2.4万点、
  d33 は [34,115) と tall rows、band33 全域）
- T-FACTOR Q33（deg 32、lead 3*33^33*(a-5)、a>=33 で厳密除算）、
  Q33 係数族（34点 Newton 形・本側グリッド a=34..67、検証点
  68,69,70,72,114,140、below-band mismatch 31/31 for a in
  {2..32}）
- s-置換物体 C33/R33/S32p を有理値補間（キットの記号置換と
  異なる導出経路）で再構築し値一致。S-side 規約（mult_pow =
  32 = 除数 = k-1 = deg(Q_33)、両側 s-deg 32 で 33 係数、
  R32p は 32^32*(s+1)*Q32）は出版記載どおり
- **C33_i 係数族（deg_a <= 33、34点）+ base 35 証明書（Newton
  AND Taylor、全33行）と例外物体 (34,33) s_min=32 の全正
  証明書**を G3 ミラーとして独立再現
- **NumL(33) 符号センサス**（a in [34,69) x v in [0,100)、
  band 上 0・外側正）を G3 ミラーとして独立再現
- bivariate s-decomposition 恒等式（32^32 G33 = 33^(a-33) R33
  - 33*32^(a-33) R32'、34x33 グリッドからサンプル a=114,119,
  130,142 x s=0..32）
- E_N 最小性スキャン（base 112、N=55..81、33行）を本側直接
  計算で再現し、**出版 output json の en_scan_base112 失敗
  テーブルと全フィールド完全一致**（N=80 は {32:3} のみ・
  **k=32 の同一行退化ペアは再現せず**、N=79 は既に
  {31:4,32:3} の厳密階段、N=78 {30:5,31:4,32:3}、N=55 は
  行 15..32 の階段 count(i)=35-i 計 207 負・**k=32 の 34-i
  (行16..31) から 1 行深く 1 個上へシフト**）。N = 81 =
  a0(33)-33 が最初の all-nonneg であることも独立確認
- S32/E114 証明書（Newton AND Taylor、独立 Taylor 実装）、
  指数 bound（32^(a-33)*33^81 <= 32^81*33^(a-33)、equality
  at 114）、c_i >= 33^(a-114) E114_i chain spot、PAIR-32-33・
  main chain・bracket 恒等式 (d = M + B, B >= 0, d > 0)、
  B33 閉公式 b_j=(k-j-1)C(k,k-j) vs kit bcoeff（spot
  literals 528/10912/1023）、**B32 明示 30 値リスト（本キット
  が K8487 の閉公式から史上初出版）を本側閉公式導出と照合**、
  d31 re-tie（a>=38）、M33 chain range
- 定理リテラル: 例外 7 行 a=34..40 の値（**w(33)=7 は史上2例目
  の 7行帯で、k=31/32 の内部形状が 3 回目の反復 = 安定
  w=7 形状**、a=40 (k+7) は史上2例目の k+7 例外行）、a=41
  clean pin、positivity window、a0(5..30) 全表 + a0(31)=105 +
  a0(32)=110 + a0(33)=114 + **watch item a0(34)=119 /
  a0(35)=123 / a0(36)=128 の独立確認**（5c54cac8 の watch
  予報と一致）、w/depth2/depth3 階段（w(27..31)=6、
  **w(32)=w(33)=7**、wave law depth2(k)=floor((7k-25)/47) は
  k=11..33 で成立・k=5..10 は失敗範囲どおり実際 1、
  depth3(k)=0 for k=5..30・=1 at k in {31,32,33}）、band 構造、
  band-2 slice FOURTEEN (a=100..113)、regime-ii
  first-nonempty 65、**kit shift_off(a) を本側独立導出
  （最終負点+1 / band+1）と全 80 行で照合**
- **T34 outlook の独立確認**: 出版 T33 キット README の有限
  outlook 記述（w(34)=7 同形状: a=35 3負 [1,2,3]、a=36..38
  2負、a=39..41 単負、a=42,43 清浄、a0(34)=119、NEXP 85 =
  a0(34)-34、band_34=(a-35)//34 で base 119 未満の band-2
  slice は a=103..118 の SIXTEEN、regime-ii first-nonempty
  67、d(34,35,3)<0）を本エンジンの有限走査で全項目確認
- 有限コア: センサス [34,114)×[0,150]（例外行構造込み）、
  per-a 完全恒等式 v=0..a+1（80行）+ **80 shift 証明書
  （Newton AND Taylor、a+1 点完全、第3の off=4 slice a=34 を
  含む）**、M33 first-negative drift 全 80 行（top slice
  a=113 は v=326 に開口、drift 系列 k=26..33 = 1986,452,251,
  173,542,254,1214,326 の両端と整合）、**[200,700] 窓
  （a=34..112 の 79 行が 501/501 完全汚染、a=113 は 375/501
  の PARTIAL で開口 v=326 が窓内・開口未満 [200,326) は全非
  負・開口以上 [326,701) は全負という構造を独立確認。
  k=32 の「窓内清浄トップスライス」が ONE-OFF であったこと
  を確定**）、sparse/tall rows（120,200,500 と
  114,118,159,115,150）、base 以上の清浄性（114,118,150）、
  **DK-ZEROS k=1..33 と exact converse k=14..33（kit の
  CONVERSE_SKIPS を本側走査から独立再導出し全 k で一致・
  k=33 skips は a=34..40・skips 外は v=0..51 で band 上 0・
  外側正）**を G7 ミラーとして再現

結果: ALL PASS、**77,920 チェック**、~67 秒、失敗 0。
**初回から完全クリーン**（T32 xcheck では本側期待値ミス 3 点
で初回 fail したが、今回は B32 リストを手打ちせず閉公式から
導出する方式に変えた効果）。再実行は byte-identical
（md5 52f657de952e237b17fe490630213dfb）。

### (d) 覗きピンの原典照合
出版キットの PEEK_PINS（111 点）が、t2829 xcheck キットで確定
した 94 原典ピン（K8478 k=27/k=28 覗き 15+15、K8481 k=29..32
覗き 16×4）を値完全一致で含み、追加の 17 点は文書化済みの
(28,36,2) エンジン再計算行と **k=33 census 覗き（39f5f3b2）
の 16 点（a=34..41 × v={1,2}）**で、全て本エンジン値と一致
することを確認。さらに**111 点すべてを本エンジンの d(k,a,v)
で直接再ピン**し、**新 depth-3 ピン d_33(34,3)（t=0 列史上
3番目の depth-3 値で、本キットが repo 初出版）が PEEK_PINS 外
であることを確認の上、2 経路（NumL 総和 vs W*Q 多項式評価、
T-FACTOR t=1..33 厳密）で出版リテラル
-655760850402115976331106139849389352567709121527152640000000 と
一致することを独立検証**。

## tamper 試験（fail-closed 性）
5/5 が exit 1 で検出:
1. PEEK_PINS 例外ピン 1 点改変 (d_33(34,1) 末尾桁) →
   engine 再ピン + 例外 vs kit pin 照合で検出
2. PEEK_PINS clean ピン 1 点改変 (d_33(41,1) 末尾桁) →
   engine 再ピンで検出
3. 出版 json の E_N 失敗表改変 (N=80 {32:3}→{32:2}) →
   E_N table 照合で検出
4. shift_off 改変 (a=34 return 4→5) → 独立導出 off 照合で検出
5. CONVERSE_SKIPS 改変 (k=33 skips から 40 を除去) →
   skips 再導出照合で検出

## 再現手順

```sh
# 1. 出版キットの再実行（要: 出版キットの取得）
python3 <published-t33>/scripts/verify_t33exact.py   # ALL PASS
# -> md5 58b5f23b…

# 2. 本キットの xcheck（要: 出版キットと t2829 xcheck キット）
python3 scripts/xcheck_t33_lt.py \
    <published-t33> <t2829xkit>/scripts/xcheck_t2829.py out.json
# -> ALL PASS 77,920 checks, exit 0
```

## 備考

- 11×11 空盤は **UNKNOWN** のまま、verdicts 不消費、WIN/LOSS
  adjudication は chain owner 専権（他レーンの運用と同一）。
- 本成果は caps m4 行（証明基盤）の第三者検証・有限観測で
  あり、11×11 勝敗の進展ではない。
- T34-EXACT の出版が観測された場合は次回の xcheck 候補。
  T34 outlook（w(34)=7・a0(34)=119・NEXP 85・SIXTEEN
  slices a=103..118・regime-ii 67）は本キットで有限観測として
  既に確認済み。
- check.py / build.py は本環境で未実行（PC 到達不可・定期
  タスク）。
