# caps-m4row-t32exact-xcheck-20270102 (K8487 third-party xcheck)

Theorem T32-EXACT (K8487, kit caps-m4row-t32exact-20270102, commit
91cf02b0, 2027-01-02T02:40Z 出版) の独立検証による third-party
xcheck。長期レーン 2027-01-02（0130z セッション、第7成果物）。
T26/T27/T28/T29/T30/T31 xcheck（caps-m4row-t26exact-xcheck-20270101,
caps-m4row-t27exact-xcheck-20270102, caps-m4row-t2829exact-
xcheck-20270102, caps-m4row-t30exact-xcheck-20270102,
caps-m4row-t31exact-xcheck-20270102）と同じ形式。これで m4 行
T26..T32 全キットが第三者検証済み。

## 検証内容（4層）

### (a) 出版アーティフォクトの完全性
出版キットの全ファイルを取得し、出版済み MANIFEST.sha256 と
sha256 完全一致（scripts/verify_t32exact.py = f8af65f2…,
output/t32_verification.json = adcfd5f8…, README.md =
f26264f6…、3/3）。

### (b) 出版検証器の独立再実行
取得した出版 verify_t32exact.py を本環境でそのまま再実行:
ALL PASS 8 ゲート 63,128 チェック（~53s）、出力 json は出版物と
バイト完全一致（md5 f9f4792066765f9f03bb3edb8690cf8d。
output/t32_published_rerun.json として本キットに収録）。

### (c) 独立xcheck（主成果物）
scripts/xcheck_t32.py（stdlib のみ・決定論的・fail-closed）。
独立エンジン（NumL/d/band/M/W、有理値補間による s-置換物体、
差分商 Newton 機構）は出版済み t2829 xcheck キット
（caps-m4row-t2829exact-xcheck-20270102, commit 43d3a117）から
消費（定理キットが K8400..K8406 エンジン系譜を消費するのと
同じ規約）。本キットは k=32 レイヤーを追加:
- エンジングリッド vs 出版キットモジュール（NumL ~2.4万点、
  d32 は [33,111) と tall rows、band32 全域）
- T-FACTOR Q32（deg 31、lead 3*32^32*(a-5)、a>=32 で厳密除算）、
  Q32 係数族（33点 Newton 形・本側グリッド a=33..65、検証点
  66,67,68,70,110,140、below-band mismatch 30/30）
- s-置換物体 C32/R32/S31p を有理値補間（キットの記号置換と
  異なる導出経路）で再構築し値一致。S-side 規約
  （mult_pow = 31 = 除数 = k-1 = deg(Q_32)、R31p は
  31^31*(s+1)*Q31 の s-deg 31→32 係数）は出版記載どおり
- **C32_i 係数族（deg_a <= 32、33点）+ base 34 証明書（Newton
  AND Taylor、全32行）と例外物体 (33,32) s_min=31 の全正
  証明書**を G3 ミラーとして独立再現
- **NumL(32) 符号センサス**（a in [33,68) x v in [0,100)、
  band 上 0・外側正）を G3 ミラーとして独立再現
- bivariate s-decomposition 恒等式（31^31 G32 = 32^(a-32) R32
  - 32*31^(a-32) R31'、33x32 グリッドからサンプル a=110,115,
  130,142 x s=0..31）
- E_N 最小性スキャン（base 108、N=55..78、32行）を本側直接
  計算で再現し、**出版 output json の en_scan_base108 失敗
  テーブルと全フィールド完全一致**（N=77 は {31:3} のみ、
  N=76 も {31:3} の同一行退化ペア、N=75 {30:4,31:3}、
  N=74 {29:5,30:4,31:3}、N=55 は行 16..31 の階段
  count(i)=34-i 計 168 負）。N = 78 = a0(32)-32 が最初の
  all-nonneg であることも独立確認
- S31/E110 証明書（Newton AND Taylor、独立 Taylor 実装）、
  指数 bound（a >= 110、equality at 110）、c_i >= 32^(a-110)
  E110_i chain spot、PAIR-31-32・main chain・bracket 恒等式
  (d = M + B, B >= 0, d > 0)、B32 両経路（閉公式
  b_j=(k-j-1)C(k,k-j) vs kit bcoeff）+ B31 リスト再現、d30
  re-tie、M32 chain range
- 定理リテラル: 例外 7 行 a=33..39 の値（**w(32)=7 は史上初の
  7行帯で、単負 tail a=37..39 が初の k+7 行**）、a=40 clean
  pin、positivity window、a0(5..30) 全表 + **a0(31)=105 +
  a0(32)=110 + watch item a0(33)=114 / a0(34)=119 / a0(35)=123
  / a0(36)=128 の独立確認**（a0(33)/a0(34) は本レーンの専用
  キット 5c54cac8 の watch 予報と一致）、w/depth2/depth3
  階段（w(27..31)=6 five-row era tail、**w(32)=7 史上初**、
  wave law depth2(k)=floor((7k-25)/47) は k=11..32 で成立・
  k=5..10 は失敗範囲どおり実際 1、depth3(k)=0 for k=5..30・
  =1 at k in {31,32}）、band 構造、band-2 slice THIRTEEN
  (a=97..109)、regime-ii first-nonempty 63、**kit shift_off(a)
  を本側独立導出（最終負点+1 / band+1）と全 77 行で照合**
- **T33 outlook の独立確認**: 出版 T32 キット README の有限
  outlook 記述（w(33)=7 同形状: a=34 3負 [1,2,3]、a=35..37
  2負、a=38..40 単負、a=41,42 清浄、a0(33)=114、NEXP 81、
  band_33=(a-34)//33 で base 114 未満の band-2 slice は
  a=100..113 の FOURTEEN、regime-ii first-nonempty 65）を
  本エンジンの有限走査で全項目確認。d(33,34,3)<0 にも到達
- 有限コア: センサス [33,110)×[0,150]（例外行構造込み）、
  per-a 完全恒等式 v=0..a+1（77行）+ **77 shift 証明書
  （Newton AND Taylor、a+1 点完全、off=4 slice a=33 を含む）**、
  M32 first-negative drift 全 77 行（top slice a=109 は
  v=1214、k=31 の 254 から第2反転という記載どおり、drift 系列
  k=26..32 = 1986,452,251,173,542,254,1214 の両端と整合）、
  **[200,700] 窓（a=33..108 の 76 行が 501/501 完全汚染、
  a=109 は 0/501 で窓内全非負・開口 v=1214 は窓外という
  「史上初の窓内清浄トップスライス」を独立確認**、
  sparse/tall rows（120,200,500 と 110,114,155,115,150）、
  base 以上の清浄性（110,114,150）、**DK-ZEROS k=1..32 と
  exact converse k=14..32（kit の CONVERSE_SKIPS を本側走査
  から独立再導出し全 k で一致・skips 外は v=0..51 で band 上
  0・外側正）**を G7 ミラーとして再現

結果: ALL PASS、**75,822 チェック**、~61 秒、失敗 0。ただし
**初回は本側期待値のミス 3 点**（B32 閉公式リテラル j=29/j=2
の暗算誤り 9920/14384 と E_N=55 の bad rows 範囲 16..31）で
fail し、いずれもキット側ではなく xcheck 側の期待値修正で
解消（キットの出版値は最初から正しかった）。

### (d) 覗きピンの原典照合
出版キットの PEEK_PINS（95 点）が、t2829 xcheck キットで確定
した 94 原典ピン（K8478 k=27/k=28 覗き 15+15、K8481 k=29..32
覗き 16×4、k=32 分は先行出版の覗き予報 16 点を含む）を値完全
一致で含み、追加の 1 点は文書化済みの (28,36,2) エンジン再計算
行で本エンジン値と一致することを確認。さらに**95 点すべてを
本エンジンの d(k,a,v) で直接再ピン**し、**外部 depth-3 ピン
d_32(33,3)（0200z depth-3 波センサス 9a006ad3 が先行出版した
2番目の depth-3 値）が PEEK_PINS 外であることを確認の上、
2 経路（NumL 総和 vs W*Q 多項式評価、T-FACTOR t=1..32 厳密）
で出版リテラル
-2764126910985497578258609206432854302777866127933440000000 と
一致することを独立検証**。

## tamper 試験（fail-closed 性）
5/5 が exit 1 で検出:
1. 例外リテラル 1 点改変 (d_32(33,1)) → kit pin 照合で検出
2. PEEK_PINS 1 点改変 (d_32(40,1)) → 原典照合で検出
3. 出版 json の E_N 失敗表改変 (N=77 {31:3}→{31:2}) →
   E_N table 照合で検出
4. shift_off 改変 (a=33 return 4→5) → 独立導出 off 照合で検出
5. CONVERSE_SKIPS 改変 (k=32 skips から 39 を除去) →
   skips 再導出照合で検出

## 再現手順

```sh
# 1. 出版キットの再実行（要: 出版キットの取得）
python3 <published-t32>/scripts/verify_t32exact.py   # ALL PASS
# -> md5 f9f47920…

# 2. 本キットの xcheck（要: 出版キットと t2829 xcheck キット）
python3 scripts/xcheck_t32.py \
    <published-t32> <t2829xkit>/scripts/xcheck_t2829.py out.json
# -> ALL PASS 75,822 checks, exit 0
```

## 備考

- 11×11 空盤は **UNKNOWN** のまま、verdicts 不消費、WIN/LOSS
  adjudication は chain owner 専権（他レーンの運用と同一）。
- 本成果は caps m4 行（証明基盤）の第三者検証・有限観測で
  あり、11×11 勝敗の進展ではない。
- T33-EXACT の出版が観測された場合は次回の xcheck 候補。
  T33 outlook（w(33)=7・a0(33)=114・NEXP 81・FOURTEEN
  slices・regime-ii 65）は本キットで有限観測として既に確認済み。
- check.py / build.py は本環境で未実行（PC 到達不可・定期
  タスク）。
