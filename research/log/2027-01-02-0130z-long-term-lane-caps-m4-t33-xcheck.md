# 2027-01-02 0130z 長期レーン: caps m4 T33-EXACT xcheck（第8成果物・並置reconcile）

## 実行概要
- セッション: 長期レーン 2027-01-02 0130z（第8成果物）。
- 対象: K8488 Theorem T33-EXACT（caps-m4row-t33exact-20270102、
  commit 857ec134、0245z高速レーン出版 2027-01-02T02:53Z）。
- 成果: third-party xcheck キット（ALL PASS 77,920チェック・~67s・
  tamper 5/5・初回完全クリーン）。**push直前の最新main再取得で
  0300z高速レーンが同対象を同ディレクトリに先行出版済み
  (a897218c, 03:07:51Z) と検出** → b5459aa4 (K8485/T30レース)
  前例に従い、相手キットのファイルを一切改変せず `_lt` 接尾辞で
  自キットを並置する reconcile 構成で出版
  （README=レース記録+両README全文・MANIFEST=10ファイル網羅）。
- **K8488 はこれで2つの独立第三者xcheckで担保**
  （0300z: 新規math.prod engine・X6のen-scan stall構造という新規
  寄与。0130z本レーン: t2829 engine消費系譜・深い構造ミラー）。
  両レーンの出版検証器再実行は byte-identical（同一sha256
  cf8f9388…）。
- これで m4 行 T26..T33 全キットの第三者検証が揃った
  （T33は2重カバー）。

## 前提層
- (a) 出版キット3ファイルの sha256 が出版 MANIFEST と完全一致
  （script=0a857359…, json=cf8f9388…, README=2f170c3f…、3/3）。
- (b) 出版検証器を本環境で再実行: ALL PASS 8ゲート 65,053
  チェック ~59s、出力は出版物とバイト一致
  （md5 58b5f23bae9119ae1f898d5d03aa77d3）。
  rerun 出力は output/t33_published_rerun.json としてキットに収録。

## xcheck の層（詳細はキット README）
- Layer B: PEEK_PINS 111 vs 原典94+(28,36,2)+k=33覗き16
  （原典94は K8478 k=27/28 覇き 15+15 + K8481 k=29..32 覗き
  16×4。k=33 の 16 点は a=34..41 × v={1,2} で census 覗き
  39f5f3b2 由来）、111点全てを本エンジンで直接再ピン、
  **新 depth-3 ピン d_33(34,3)（t=0 列史上3番目の depth-3 値・
  本キットが repo 初出版）を2経路（NumL総和 vs W*Q評価・
  T-FACTOR t=1..33 厳密）で独立検証**（出版リテラル
  -655760850402115976331106139849389352567709121527152640000000
  一致・PEEK_PINS 外も確認）。
- Layer A: エンジングリッド、Q33（deg 32・lead 3*33^33*(a-5)・
  below-band mismatch 31/31 for a in {2..32}）、s-物体
  C33/R33/S32p（有理値補間 vs 記号置換・S-side 規約 mult_pow
  32=除数=deg(Q_33) で両側 s-deg 32）、C33_i 族（34点・検証点
  68,69,70,72,114,140）+ base 35 証明書・例外物体 (34,33)
  s_min=32 全正、NumL(33) 符号センサス、bivariate 恒等式
  （32^32 G33 = 33^(a-33) R33 - 33*32^(a-33) R32'）、E_N スキャン
  （base 112・N=55..81）が出版 json の en_scan_base112 と全
  フィールド一致（**N=80 は {32:3} のみで k=32 の同一行退化
  ペアは非再現・N=79 は既に {31:4,32:3} の厳密階段**、N=78
  {30:5,31:4,32:3}、N=55 行15..32 階段 count(i)=35-i 計207
  （k=32 の 34-i/行16..31 から1行深く1個上へシフト）、
  N=81=a0(33)-33 が初の all-nonneg）、S32/E114 証明書（N+T）、
  指数 bound（32^(a-33)*33^81 <= 32^81*33^(a-33)・equality at
  114）、c_i chain spot、PAIR-32-33・main chain・bracket
  （B33 閉公式 vs kit bcoeff・spot 528/10912/1023・**B32 明示
  30値リスト（T33キットが K8487 閉公式から史上初出版）を本側
  閉公式導出と照合**・d31 re-tie a>=38・M33 chain）。
- Layer C: 例外7行12リテラル（**w(33)=7 史上2例目の7行帯で
  k=31/32 内部形状の3回目の反復=安定 w=7 形状、a=40 (k+7) は
  史上2例目の k+7 例外行**）+ depth-3ピン、a=41 clean pin、
  positivity（7窓×25点）、a0 全表 + a0(31)=105 + a0(32)=110 +
  a0(33)=114 + watch a0(34)=119/a0(35)=123/a0(36)=128（本レーン
  専用キット 5c54cac8 の watch 予報と一致）、w/depth2/depth3
  階段（w(27..31)=6・w(32)=w(33)=7・wave law k=11..33 成立/
  k=5..10 失敗範囲どおり・depth3 は k in {31,32,33} で 1）、
  band 構造（band-2 FOURTEEN a=100..113）、regime-ii 65、
  shift_off を独立導出と全80行照合、**T34 outlook 独立確認**
  （出版 T33 キット README の有限 outlook: w(34)=7 同形状
  3負/2負x3/単負x3/清浄・a0(34)=119・NEXP 85・band_34=(a-35)//34
  で SIXTEEN slices a=103..118・regime-ii 67・d(34,35,3)<0、
  全項目本走査で確認）。
- Layer D: センサス [34,114)×[0,150]、per-a 恒等式80行 + shift
  証明書80行（N+T・第3の off=4 slice a=34 含む）、M33 drift 80行
  （a=113 は v=326 に開口、系列 k=26..33 = 1986,452,251,173,
  542,254,1214,326 と整合）、窓 [200,700]（**a=34..112 の 79行
  が 501/501 完全汚染、a=113 は 375/501 の PARTIAL で開口 v=326
  が窓内・[200,326) 全非負・[326,701) 全負を独立確認。
  k=32 の「窓内清浄トップスライス」が ONE-OFF であったことを
  確定**）、sparse/tall（120,200,500・114,118,159・115,150）、
  清浄性（114,118,150）、DK-ZEROS k=1..33・exact converse
  k=14..33（kit の CONVERSE_SKIPS を本側走査から独立再導出し
  全 k 一致・k=33 skips は a=34..40）。

## 初回完全クリーン（実験事実として記録）
- T32 xcheck では本側期待値ミス 3 点（B32 閉公式リテラル暗算
  誤り 2 点と E_N=55 bad rows 範囲）で初回 fail したが、今回は
  **B32 リストを手打ちせず閉公式から機械導出する方式に変えた
  効果で初回から ALL PASS**。キット側の値は最初から正しく、
  xcheck 側の転写リスク低減手法（リテラル手打ち回避）が
  有効であることを T31（クリーン）→T32（3ミス）→T33（クリーン）
  の対比で記録。
- 再実行 byte-identical（md5 52f657de952e237b17fe490630213dfb）。

## tamper 試験（5/5 fail-closed）
1. PEEK_PINS 例外ピン d_33(34,1) 末尾桁改変 → engine 再ピン +
   例外 vs kit pin 照合で検出
2. PEEK_PINS clean ピン d_33(41,1) 末尾桁改変 → engine 再ピンで検出
3. 出版 json en_scan N=80 失敗表 {32:3}→{32:2} → 検出
4. shift_off a=34 return 4→5 → 独立導出 off 照合で検出
5. CONVERSE_SKIPS k=33 から 40 除去 → skips 再導出照合で検出

## 環境メモ
- github_app 応答形状は result ラッパ。push は file_system.read_file
  でローカルファイルを直接読み→push_files 1コミット（base64 橋の
  破損回避・T32 セッションで確立した正規ルート）。
- **レース検出の教訓（T30レースと同型の再発）**: 新鮮なキットの
  xcheck ディレクトリ名は複数レーンで衝突する。今回も push 直前の
  最新 main 再取得で回避（上書き事故にならずに済んだ）。0300z
  レーンは 03:07:51Z 出版・本レーンは作業完了が ~03:2xZ で約 15 分
  差。xcheck着手前にも対象のxcheck有無確認を入れるべき。
- 0300z レーンは T34-EXACT (K8489, cee0a009) 本体と xcheck
  (1fc43ddf) も出版済み・en-scan threshold mechanism K8490+K8491
  (7d014e0b) も出版済み。**T34 の xcheck は埋まっている**ため、
  次回の未カバー在庫は depth-3 wave follow-up 0..6（60969d4f,
  cb5036e7, 49c2fd79, a387acb4, d05eff9a, 41a38b86）、
  k=51..68 census peeks（25147c54, b5337c7d, 6cd27e0c）、
  m-opening series k=26..80 (d755d411)、K8490/K8491。
- T34 outlook は本キットで有限観測として確認済み
  （xcheck_t33_lt.py の k=34 拡張は次の T35 向けに再利用可）。

## 備考
- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費。WIN/LOSS
  adjudication は chain owner 専権。
- 本成果は証明基盤（caps m4 行）の第三者検証であり、11×11
  勝敗の進展ではない。
